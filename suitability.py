"""Synthetic, read-only recommendation alternatives; never trading authorization."""
from dataclasses import dataclass, replace
from datetime import date, datetime, timedelta
from decimal import Decimal as D
from fractions import Fraction as F
from typing import Literal
from config import Validated, ConfigError, Candidate, content_hash, canonical_json, utc_instant
from data_records import digest, IST, UPSTOX_EQUITY_SOURCE
from data_validator import daily_as_of, universe_as_of
from strategy import StrategyResult, latest_period, entry_price_issues, EMACrossoverStrategy, IndexPlan
from regime_detector import RegimeResult, IndexRegimeResult
from execution_records import Command, Account, Capabilities, PricePoint
from config_contracts import ExecutionEvent, Evidence
from execution_engine import _signal, _identity, _point, _dependency, exact, require
from accounting_adapter import AccountingDependencies, CostEvidence
from fee_model import quote, FeeSchedule

@dataclass(frozen=True, slots=True)
class Request(Validated):
    signal: StrategyResult
    regime: RegimeResult
    price: PricePoint
    expires_at: datetime

@dataclass(frozen=True, slots=True)
class IndexRequest(Validated):
    signal: StrategyResult
    regime: IndexRegimeResult | None
    price: PricePoint
    expires_at: datetime
    plan_sha256: str


def _verify_index(snapshot, config, request, at, plan, series):
    """Rebuild the decision from independent inputs, then check the report vintage."""
    require(type(plan) is IndexPlan and digest(plan) == request.plan_sha256,
            'index plan missing or mismatched')
    cutoff = utc_instant(at)
    require(utc_instant(plan.decisions[-1]) <= cutoff, 'future index decision')
    expected = EMACrossoverStrategy().replay_index(snapshot, config, plan, series)[-1]
    signal, regime = expected
    require(digest(expected) == digest((request.signal, request.regime)),
            'index strategy replay mismatch')
    require(regime is not None and regime.entry_eligible and not regime.immediate_veto
            and regime.config_sha256 == content_hash(plan.index_config)
            and signal.regime_sha256 == digest(regime), 'index regime unavailable or blocked')
    # At an opening, today's candle is incomplete. Compare the completed prefix
    # without adding a new regime decision or advancing confirmation.
    levels = series.completed_index_at(cutoff)
    require(tuple(map(digest, levels)) == regime.source_lineage, 'index history changed since decision')
    # Metadata can take effect before today's first completed candle.
    report_day = cutoff.astimezone(IST).date()
    meta = series.metadata
    require(not any(a.instrument_id == plan.binding.instrument_id and utc_instant(a.known_at) <= cutoff
                    and plan.index_start < a.effective_date <= report_day for a in meta.actions),
            'index action requires review')
    require(not any(i.instrument_id == plan.binding.instrument_id and utc_instant(i.available_at) <= cutoff
                    and (i.start <= report_day < i.end or
                         any(i.start <= b.trading_date < i.end for b in levels))
                    for i in meta.identities),
            'index listing conflict')


@dataclass(frozen=True, slots=True)
class FeeItem(Validated):
    name: str
    amount: D

@dataclass(frozen=True, slots=True)
class Row(Validated):
    proposal_id: str
    at: datetime
    expires_at: datetime
    status: Literal['BUY-CANDIDATE', 'WATCH', 'SKIP']
    reasons: tuple[str, ...]
    request: Request | IndexRequest
    quantity: int
    cash_use: D | None
    fees: tuple[FeeItem, ...]
    planned_risk: D | None
    aggregate_risk: D | None
    median_turnover: D | None
    account_sha256: str
    dependencies_sha256: str
    origin: Literal['SYNTHETIC'] = 'SYNTHETIC'
    target: None = None
    operational_authorized: Literal[False] = False

@dataclass(frozen=True, slots=True)
class Report(Validated):
    at: datetime
    week: tuple[date, date]
    ranked: tuple[Row, ...]
    other: tuple[Row, ...]
    message: str
    operational_authorized: Literal[False] = False


def command(request, config, at, quantity):
    s=request.signal
    e=ExecutionEvent('report-check','MANUAL_SUBMISSION','report-check','report-check','not-submitted',
        config.config_version,content_hash(config),'SIMULATED',at,at,at,
        (Evidence('SYNTHETIC report calculation',digest(s),at),),quantity,None,None)
    return Command('report-check',at,0,s.instrument_id,'report-check','EVENT','BUY',event=e,signal=s)


def evaluate(snapshot, config, account, adapter, capabilities, request, at, *, index_plan=None, index_series=None):
    """Only the concrete Prompt 7 adapter is supported. No fact enters execution."""
    s=request.signal; reasons=[]; q=0; cash=risk=aggregate=score=None; items=(); dep='UNVERIFIED'
    expiry=request.expires_at
    try:
        indexed = type(request) is IndexRequest
        if indexed:
            _verify_index(snapshot, config, request, at, index_plan, index_series)
        else:
            require(type(request) is Request and s.strategy_version == 'EMA_CROSS_1.0'
                    and index_plan is None and index_series is None, 'index replay evidence required')
        require(type(adapter) is AccountingDependencies,'computed accounting adapter required')
        require(type(adapter.costs) is CostEvidence and type(adapter.schedule) is FeeSchedule,'cost/fee evidence missing')
        require(adapter.config==config,'adapter configuration mismatch')
        require(type(account) is Account and type(capabilities) is Capabilities,'synthetic contracts required')
        expiry=min(expiry,capabilities.valid_until,adapter.costs.valid_until,adapter.schedule.approval_until,
                   adapter.schedule.effective_end)
        require(at<expiry,'proposal expired')
        require(capabilities.available_at<=at<capabilities.valid_until,'capabilities unavailable')
        future_sessions=snapshot.calendar.sessions(at.astimezone(IST).date(),snapshot.calendar.end,at)
        closes=[x.segments[-1].closes for x in future_sessions if x.segments[-1].closes>at]
        require(bool(closes),'evidence expiry calendar unavailable')
        expiry=min(expiry,closes[0])
        c=command(request,config,at,1)
        levels=_signal(snapshot,config,c,at)
        _identity(snapshot,s.instrument_id,at)
        membership = universe_as_of(snapshot, at.astimezone(IST).date(), at)
        require(s.instrument_id in membership.members, 'instrument excluded from dated universe')
        require(config.data.universe_version in (None, membership.version), 'universe version mismatch')
        require(s.candidate==config.strategy.candidate,'candidate mismatch')
        r=request.regime
        require(digest(r)==s.regime_sha256 and r.config_sha256==content_hash(index_plan.index_config if indexed else config) and
                r.as_of==s.as_of and r.available_at<=at and r.entry_eligible and not r.immediate_veto,
                'regime unavailable or blocked')
        week=latest_period(snapshot.calendar,at,'WEEKLY')
        require((s.opportunity.week_start,s.opportunity.week_end)==week,'opportunity not from last completed week')
        if s.candidate==Candidate.B:
            m=s.monthly; month=latest_period(snapshot.calendar,s.as_of,'MONTHLY')
            require(m is not None and m.passes and m.available_at<=s.as_of and
                    (m.month_start,m.month_end)==month,'completed monthly evidence missing/stale')
        p=request.price
        _point(snapshot,config,c,capabilities,observation=p)
        require(p.instrument_id==s.instrument_id and p.at==at and p.available_at<=at,'current price unavailable')
        require(not entry_price_issues(levels,p.price,at.astimezone(IST).date()),'price outside entry band or operator delay')
        bars,quality=daily_as_of(snapshot,s.instrument_id,s.initialization_start,s.session+timedelta(days=1),at)
        require(quality.status=='VALID','ranking data rejected')
        require(all((b.price_basis,b.volume_basis,b.corporate_action_treatment)==('RAW','RAW_SHARES','UNADJUSTED') for b in bars),'raw tradable series required')
        require(indexed or (bars[-1].provider, bars[-1].provider_version) != UPSTOX_EQUITY_SOURCE,
                'adapter equities require index replay')
        require((p.provider,p.provider_version)==(bars[-1].provider,bars[-1].provider_version),'price source mismatch')
        n=config.strategy.ranking_sessions
        require(len(bars)>=n,'insufficient ranking history')
        values=sorted(F(b.close)*F(b.volume) for b in bars[-n:])
        score=exact((values[(n-1)//2]+values[n//2])/2)
        # Scan through the authoritative computed adapter, including fees, NAV and pending orders.
        for quantity in range(int(F(account.settled_cash)/F(levels.ceiling)),0,-1):
            c=command(request,config,at,quantity)
            try: gate=_dependency(adapter,account,c,config,True)
            except ConfigError as error:
                reasons=[str(error)]; continue
            require(F(p.price)+F(gate.adverse_slippage)<=F(levels.ceiling),'adverse price exceeds ceiling')
            fees=quote(adapter.schedule,'BUY',exact(F(levels.ceiling)*quantity),at,at,
                       scopes={x.scope:exact(F(levels.ceiling)*quantity) for x in adapter.schedule.rules})
            require(fees.total==gate.fee,'fee binding mismatch')
            q=quantity; items=tuple(FeeItem(n,v) for n,v in fees.items); cash=exact(F(levels.ceiling)*q+F(fees.total))
            risk=exact(q*(F(levels.ceiling)-F(levels.stop)+F(adapter.costs.remaining_exit_cost_per_share)+F(adapter.costs.adverse_per_share))+F(fees.total))
            pending=sum((o.quantity*(F(o.levels.ceiling)-F(o.levels.stop)+F(adapter.costs.remaining_exit_cost_per_share)+F(adapter.costs.adverse_per_share))+F(o.fee)
                         for o in account.orders if o.role=='BUY' and o.state=='PENDING'),F(0))
            aggregate=exact(F(risk)+pending+sum((F(x.r_position) for x in gate.positions),F(0)))
            dep=digest((gate.evidence,adapter.schedule,adapter.costs,capabilities,membership)); reasons=[]; break
        if not q: reasons=reasons or ['no affordable shares']
    except ConfigError as error: reasons=[str(error)]
    status='BUY-CANDIDATE' if q and not reasons else ('WATCH' if s.opportunity and s.opportunity.state=='ACTIVE' else 'SKIP')
    if reasons: q=0;cash=risk=aggregate=None;items=()
    row=Row('UNBOUND',at,expiry,status,tuple(reasons),request,q,cash,items,risk,aggregate,score,digest(account),dep)
    return replace(row,proposal_id=digest(row))


def weekly_report(snapshot,config,account,adapter,capabilities,requests,at,*,index_plans=None,index_series=None):
    visible=[r for r in requests if r.signal.available_at<=at and r.signal.as_of<=at]
    require(len({r.signal.instrument_id for r in visible})==len(visible),'duplicate/conflicting report instruments')
    rows=[evaluate(snapshot,config,account,adapter,capabilities,r,at,
                   index_plan=index_plans.get(r.signal.instrument_id) if index_plans is not None else None,
                   index_series=index_series) for r in visible]
    ranked=tuple(sorted((r for r in rows if r.status=='BUY-CANDIDATE'),key=lambda r:(-F(r.median_turnover),r.request.signal.instrument_id)))
    other=tuple(sorted((r for r in rows if r.status!='BUY-CANDIDATE'),key=lambda r:r.request.signal.instrument_id))
    return Report(at,latest_period(snapshot.calendar,at,'WEEKLY'),ranked,other,
                  'SYNTHETIC alternatives; human review required; NOT live authorization' if ranked else 'NO TRADE')


def revalidation_issues(proposal,current):
    """Refresh with evaluate at the actual cutoff; changed evidence requires a new review."""
    return tuple(reason for bad,reason in (
        (current.status!='BUY-CANDIDATE','current gates blocked'),
        (current.at>=proposal.expires_at,'approval expired'),
        (current.account_sha256!=proposal.account_sha256,'account changed'),
        (current.dependencies_sha256!=proposal.dependencies_sha256,'dependency evidence changed'),
        (current.quantity!=proposal.quantity or current.cash_use!=proposal.cash_use,'quantity/cash changed'),
        (current.request.signal!=proposal.request.signal,'strategy evidence changed'),
        (getattr(current.request,'plan_sha256',None)!=getattr(proposal.request,'plan_sha256',None),
         'index plan changed'),
        (current.request.price.price!=proposal.request.price.price,'price changed')) if bad)


def render_report(report):
    """Canonical JSON includes every nested evidence field; suitable for offline review."""
    return canonical_json(report)
