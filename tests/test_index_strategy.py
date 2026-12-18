"""Generated price levels and equity fixtures only, through the public interfaces."""
from dataclasses import replace
from datetime import UTC, date, timedelta
from decimal import Decimal as D
import unittest
from unittest.mock import patch

from accounting_adapter import AccountingDependencies
from config import Candidate, ConfigError, load_manifest, readiness_issues
from data_fetcher import fetch_daily
from data_records import CorporateAction, Identity, digest, UPSTOX_EQUITY_SOURCE, UPSTOX_INDEX_SOURCE, Snapshot
from regime_detector import BenchmarkBinding
from strategy import EMACrossoverStrategy, IndexPlan, ExitResolution
from suitability import IndexRequest, Request, weekly_report, render_report
from upstox_adapter import Request as Query, FixtureSeries, Release
from test_index_benchmark import response
import test_strategy as sf
import test_suitability as su

US = timedelta(microseconds=1)


class BridgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        su.SuitabilityTests.setUpClass()
        cls.base = su.SuitabilityTests()
        cls.f = cls.base.f
        cls.at = cls.base.at
        cls.helper = sf.StrategyTests()
        cls.days = cls.helper.bb
        cls.times = cls.helper.decisions[:3]
        cls.cal = cls.f.snapshot.calendar
        equity = Query('NSE_EQ|SYNTHETIC_STOCK', 'STOCK', cls.cal.start, cls.cal.end,
                       'RAW_UNADJUSTED_SHARES', 'SYNTHETIC')
        stock_releases = tuple(Release(equity, b.available_at, 0, 'stock', 200,
                                       response(b.trading_date, b.close, volume=10))
                               for b in cls.helper.bars)
        cls.stock = fetch_daily(FixtureSeries(equity, replace(cls.f.snapshot,bars=()),
                                stock_releases, cls.days[-1].available_at), cls.f.cfg)
        cls.price = replace(cls.base.request.price, provider=UPSTOX_EQUITY_SOURCE[0],
                            provider_version=UPSTOX_EQUITY_SOURCE[1])
        cls.query = Query('NSE_INDEX|Nifty 50', 'NIFTY_50', cls.cal.start, cls.cal.end,
                          'NIFTY_50_PRICE_INDEX', 'SYNTHETIC')
        cls.binding = BenchmarkBinding('NIFTY_50', *UPSTOX_INDEX_SOURCE, 'synthetic', cls.cal.available_at)
        cls.releases = tuple(Release(cls.query, b.available_at, 0, 'generated', 200,
                                     response(b.trading_date, 100+i)) for i,b in enumerate(cls.days))
        cls.series = FixtureSeries(cls.query, Snapshot(cls.cal, (), ()), cls.releases, cls.days[-1].available_at)

    def setup_inputs(self, candidate=Candidate.A, series=None, stock=None, times=None, pinned=False):
        stock = stock or self.stock
        series = series or self.series
        cfg = replace(self.f.cfg, strategy=replace(self.f.cfg.strategy, candidate=candidate),
                      data=replace(self.f.cfg.data, provider=UPSTOX_EQUITY_SOURCE[0],
                                   provider_version=UPSTOX_EQUITY_SOURCE[1], calendar_version=self.cal.version,
                                   snapshot_sha256=digest(stock) if pinned else None))
        icfg = replace(cfg, data=replace(cfg.data, provider_version=UPSTOX_INDEX_SOURCE[1],
                                         snapshot_sha256=digest(series) if pinned else None))
        plan = IndexPlan('STOCK', self.cal.start, digest(stock), self.binding, self.cal.start,
                         digest(series), icfg, times or self.times, self.helper.tick)
        return cfg, plan

    def run_path(self, cfg, plan, series, stock=None):
        return EMACrossoverStrategy().replay_index(stock or self.stock, cfg, plan, series)

    def request(self, pair, plan, at=None):
        return IndexRequest(*pair, replace(self.price, at=at or self.at, available_at=at or self.at),
                            self.at+timedelta(hours=1), digest(plan))

    def report(self, cfg, plan, series, req, at=None, account=None):
        a = self.base.adapter
        adapter = AccountingDependencies(cfg, self.f.funding, 'acct', a.schedule, (), a.costs)
        return weekly_report(self.stock, cfg, account or self.base.account, adapter, self.f.cap,
                             (req,), at or self.at, index_plans={'STOCK': plan}, index_series=series)

    def test_a_and_b_through_weekly_report(self):
        for candidate in (Candidate.A, Candidate.B):
            cfg, plan = self.setup_inputs(candidate, pinned=True)
            first, selected, current = self.run_path(cfg, plan, self.series)
            self.assertIsNone(first[0].opportunity)
            self.assertTrue(selected[0].signal_eligible, selected[0].reasons)
            self.assertEqual(current[0].opportunity, selected[0].opportunity)
            self.assertEqual(current[0].opportunity.levels.earliest_session, self.at.date())
            self.assertEqual(current[0].monthly is None, candidate == Candidate.A)
            report = self.report(cfg, plan, self.series, self.request(current, plan))
            self.assertEqual(len(report.ranked), 1, [x.reasons for x in report.other])
            row = report.ranked[0]
            self.assertGreater(row.quantity, 0)
            self.assertFalse(row.operational_authorized)
            self.assertIn('NONTRADABLE_PRICE_INDEX',render_report(report))

    def test_month_end_daily_ema(self):
        cfg, plan = self.setup_inputs(Candidate.B)
        result = self.run_path(cfg, plan, self.series)
        m = result[-1][0].monthly
        self.assertEqual((m.month_start,m.month_end,m.final_session),
                         (date(2020,10,1),date(2020,11,1),date(2020,10,30)))
        # 100..299 seeded at 199.5, one point per session thereafter.
        self.assertEqual(m.close,317)
        self.assertLess(abs(m.daily_ema200-D('217.5')), D('1e-45'))
        self.assertEqual(m.available_at,self.days[217].available_at)
        self.assertNotEqual(m.daily_ema200,result[-1][1].indicators.ema)
        self.assertEqual(m, result[0][0].monthly)

    def test_disagreement_blocks_only_b(self):
        # Fixed oscillating history then a rising November after a below-average close.
        releases = tuple(replace(r,body=response(self.days[i].trading_date,
                         202 if i<177 and i%2 else 200+max(0,i-217)))
                         for i,r in enumerate(self.releases))
        series = replace(self.series,releases=releases)
        for candidate in (Candidate.A,Candidate.B):
            cfg,plan=self.setup_inputs(candidate,series)
            signal, regime=self.run_path(cfg,plan,series)[-1]
            self.assertTrue(regime.entry_eligible, regime)
            self.assertEqual(signal.signal_eligible,candidate==Candidate.A,signal.reasons)
            if candidate==Candidate.B:
                self.assertFalse(signal.monthly.passes)
                self.assertIn('monthly_filter_failed',signal.reasons)

    def test_delayed_week_end_no_earlier_selection(self):
        delayed = self.times[1]+US
        snap = replace(self.stock, bars=tuple(replace(b, available_at=delayed)
                       if b.trading_date == self.times[1].date() else b for b in self.stock.bars))
        cfg, plan = self.setup_inputs(stock=snap, times=(*self.times[:2], delayed))
        before, missing, visible = self.run_path(cfg, plan, self.series, snap)
        self.assertIsNone(before[0].opportunity)
        self.assertEqual(missing[0].data_status, 'REJECTED')
        self.assertIsNone(missing[0].opportunity)
        self.assertEqual(visible[0].opportunity.selected_at, delayed)

    def test_missing_month_end_and_delayed_publication(self):
        releases = list(self.releases)
        releases[217] = replace(releases[217],available_at=self.times[2])
        series = replace(self.series,releases=tuple(releases))
        cfg,plan = self.setup_inputs(Candidate.B,series,times=(self.times[2]-US,self.times[2]))
        missing, visible = self.run_path(cfg,plan,series)
        self.assertIsNone(missing[0].monthly)
        self.assertFalse(missing[0].signal_eligible)
        self.assertEqual(visible[0].monthly.available_at,self.times[2])
        self.assertFalse(visible[0].signal_eligible)  # no second-session confirmation

    def test_first_spike_veto(self):
        i = self.helper.cross+5
        releases = list(self.releases)
        releases[i] = replace(releases[i],body=response(self.days[i].trading_date,100+i,high=900))
        series = replace(self.series,releases=tuple(releases))
        cfg,plan = self.setup_inputs(series=series)
        pair = self.run_path(cfg,plan,series)[-1]
        self.assertEqual(pair[1].confirmation.confirmed,'TRENDING_UP')
        self.assertTrue(pair[1].immediate_veto)
        self.assertFalse(pair[0].signal_eligible)
        self.assertEqual(self.report(cfg,plan,series,self.request(pair,plan)).message,'NO TRADE')

        forged = replace(pair[1],immediate_veto=False,entry_eligible=True,candidate='TRENDING_UP')
        signal = replace(pair[0],signal_eligible=True,reasons=(),regime_sha256=digest(forged))
        report = self.report(cfg,plan,series,self.request((signal,forged),plan))
        self.assertIn('index strategy replay mismatch',report.other[0].reasons)

    def test_future_append_preserves_decision_and_revision_resets(self):
        at = self.times[2]+timedelta(seconds=1)
        fix = replace(self.releases[217],revision=1,available_at=at,
                      body=response(self.days[217].trading_date,D('317.001')))
        series = replace(self.series,releases=(fix,)+self.releases)
        cfg,old = self.setup_inputs(Candidate.B)
        baseline = self.run_path(cfg,old,self.series)
        times = (*self.times, at-US, at, at+US, self.days[229].available_at,self.days[230].available_at)
        _,plan = self.setup_inputs(Candidate.B,series,times=times)
        path = self.run_path(cfg,plan,series)
        self.assertEqual(path[:3],baseline)
        self.assertTrue(path[3][0].signal_eligible)
        self.assertIn('consumed_history_changed_reset_required',path[4][1].rejection_reasons)
        self.assertEqual(path[5][0].monthly.close,D('317.001'))
        self.assertEqual([s.signal_eligible for s,_ in path[4:]],[False,False,False,True])

    def test_report_rechecks_opening_vintage(self):
        for shift in (-US,timedelta(),US):
            fix = replace(self.releases[1],revision=1,available_at=self.at+shift,
                          body=response(self.days[1].trading_date,102))
            series = replace(self.series,releases=self.releases+(fix,))
            cfg,plan = self.setup_inputs(series=series)
            req = self.request(self.run_path(cfg,plan,series)[-1],plan)
            report = self.report(cfg,plan,series,req)
            self.assertEqual(bool(report.ranked),shift>timedelta())
            if not report.ranked:
                self.assertIn('index history changed since decision', report.other[0].reasons)

    def test_forgery_even_after_rehash(self):
        cfg,plan = self.setup_inputs(Candidate.B)
        signal,regime = self.run_path(cfg,plan,self.series)[-1]
        fake = replace(regime,source_lineage=('0'*64,),entry_eligible=True)
        for pair in ((replace(signal,regime_sha256=digest(fake)),fake),
                     (replace(signal,monthly=replace(signal.monthly,close=D(1),passes=True)),regime),
                     (replace(signal,initialization_start=self.cal.start+timedelta(days=1)),regime),
                     (replace(signal,history_lineage=()),regime)):
            report = self.report(cfg,plan,self.series,self.request(pair,plan))
            self.assertEqual(report.other[0].quantity,0)
            self.assertIn('index strategy replay mismatch',report.other[0].reasons)

    def test_no_downgrade_or_missing_plan(self):
        cfg,plan = self.setup_inputs()
        signal,regime = self.run_path(cfg,plan,self.series)[-1]
        req = self.request((signal,regime),plan)
        for p, archive in ((None,self.series),(plan,None),(replace(plan,decisions=self.times[1:]),self.series)):
            self.assertFalse(self.report(cfg,p,archive,req).ranked)
        with self.assertRaises(ConfigError):
            Request(signal,regime,self.price,req.expires_at)
        legacy = replace(self.base.request,signal=signal,price=self.price)
        self.assertFalse(self.report(cfg,None,None,legacy).ranked)

    def test_legacy_snapshot_cannot_bypass_adapter_replay(self):
        legacy = self.helper.run_strategy(stock=self.stock)[-1]
        self.assertFalse(legacy.signal_eligible)
        self.assertIn('adapter_equity_requires_index_replay', legacy.reasons)

    def test_wrong_pins_and_sources(self):
        cfg,plan = self.setup_inputs(pinned=True)
        wrong = 'c'*64
        for p in (replace(plan,index_sha256=wrong),replace(plan,equity_sha256=wrong),
                  replace(plan,index_start=self.cal.start+timedelta(days=1)),
                  replace(plan,binding=replace(plan.binding,instrument_id='STOCK')),
                  replace(plan,index_config=cfg),
                  replace(plan,index_config=replace(plan.index_config,
                          data=replace(plan.index_config.data,snapshot_sha256=wrong)))):
            result = self.run_path(cfg,p,self.series)[-1][0]
            self.assertFalse(result.signal_eligible)
        for change in (dict(snapshot_sha256=wrong),dict(provider_version='wrong')):
            bad = replace(cfg,data=replace(cfg.data,**change))
            self.assertFalse(self.run_path(bad,plan,self.series)[-1][0].signal_eligible)

    def test_conflicts_and_stale_coverage(self):
        for series in (replace(self.series,releases=self.releases[1:]),
                       replace(self.series,releases=self.releases+(self.releases[0],)),
                       replace(self.series,decision=self.times[2]-US)):
            cfg,plan = self.setup_inputs(series=series)
            signal,r = self.run_path(cfg,plan,series)[-1]
            self.assertFalse(signal.signal_eligible)
            self.assertEqual(r.status,'UNKNOWN')

    def test_exit_and_resolution_without_benchmark(self):
        snap = replace(self.stock,bars=tuple(replace(b,open=D(50),high=D(51),low=D(49),close=D(50))
                       if b.trading_date==self.times[2].date() else b for b in self.stock.bars))
        times = self.helper.decisions
        cfg,plan = self.setup_inputs(Candidate.B,stock=snap,times=times)
        path = self.run_path(cfg,plan,None,snap)
        intent = path[2][0].exit_intent
        self.assertIsNotNone(intent)
        self.assertEqual(path[3][0].exit_intent,intent)
        self.assertFalse(any(s.signal_eligible for s,_ in path))
        resolution = ExitResolution(intent.intent_id,times[-1],'synthetic')
        resolved = self.run_path(cfg,replace(plan,resolutions=(resolution,)),None,snap)
        self.assertEqual(resolved[-1][0].exit_intent.resolved_at,times[-1])

    def test_changed_equity_cannot_create_or_resolve_exits(self):
        times = self.helper.decisions
        cfg, plan = self.setup_inputs(times=times)
        self.assertIsNone(cfg.data.snapshot_sha256)
        control = self.run_path(cfg, plan, self.series)[2][0]
        self.assertTrue(control.signal_eligible)
        self.assertIsNone(control.exit_intent)
        stock = replace(self.stock, bars=tuple(
            replace(b, open=D(49), high=D(50), low=D(48), close=D(49))
            if b.trading_date == date(2020, 11, 16) else b for b in self.stock.bars))
        rebound = replace(plan, equity_sha256=digest(stock))
        path = self.run_path(cfg, rebound, None, stock)
        intent = path[2][0].exit_intent
        self.assertIsNotNone(intent)
        self.assertEqual(path[3][0].exit_intent, intent)
        resolution = ExitResolution(intent.intent_id, times[-1], 'synthetic')
        for series in (self.series, None):
            for resolutions in ((), (resolution,)):
                with self.subTest(missing=series is None, resolving=bool(resolutions)):
                    bad = replace(plan, resolutions=resolutions)
                    with patch('strategy._history', side_effect=AssertionError('untrusted history')):
                        rejected = self.run_path(cfg, bad, series, stock)
                    for signal, _ in rejected:
                        self.assertEqual(signal.data_status, 'REJECTED')
                        self.assertIn('equity_snapshot_pin_mismatch', signal.reasons)
                        self.assertFalse(signal.signal_eligible)
                        self.assertFalse(signal.history_lineage)
                        self.assertIsNone(signal.opportunity)
                        self.assertIsNone(signal.exit_intent)
                        self.assertIsNone(signal.fast)
        self.assertIsNone(intent.resolved_at)
        good = replace(rebound, resolutions=(resolution,))
        for series in (None, replace(self.series, decision=times[0]),
                       replace(self.series, releases=self.releases[1:])):
            _, bound = self.setup_inputs(stock=stock, series=series, times=times)
            replay = self.run_path(cfg, replace(good, index_sha256=bound.index_sha256), series, stock)
            self.assertEqual(replay[2][0].exit_intent, intent)
            self.assertEqual(replay[-1][0].exit_intent.resolved_at, times[-1])
            self.assertFalse(replay[-1][0].signal_eligible)

    def test_equity_configuration_without_index(self):
        cfg, plan = self.setup_inputs(pinned=True)
        valid = self.run_path(cfg, plan, None)[-1][0]
        self.assertEqual(valid.data_status, 'VALID')
        self.assertIsNotNone(valid.opportunity.levels)
        self.assertFalse(valid.signal_eligible)
        for change in (dict(snapshot_sha256='c'*64), dict(calendar_version=None),
                       dict(provider_version=None), dict(provider=None)):
            bad = replace(cfg, data=replace(cfg.data, **change))
            signal = self.run_path(bad, plan, None)[-1][0]
            self.assertEqual(signal.data_status, 'REJECTED')
            self.assertIsNone(signal.opportunity)
            self.assertFalse(signal.history_lineage)

    def test_opening_index_metadata(self):
        opening = self.at.date()
        prior = self.times[-1].date()
        tomorrow = opening + timedelta(days=1)
        for candidate in (Candidate.A, Candidate.B):
            for kind in ('listing', 'action'):
                for day in (prior, opening, tomorrow):
                    for shift in (-US, timedelta(), US):
                        with self.subTest(candidate=candidate, kind=kind, day=day, shift=shift):
                            seen = (self.at + shift).astimezone(UTC)
                            if kind == 'listing':
                                listing = Identity('NIFTY_50', 'INDEX', day, day+timedelta(days=1),
                                                   seen, 'LISTED', 'synthetic')
                                meta = replace(self.series.metadata, identities=(listing,))
                                reason = 'index listing conflict'
                            else:
                                action = CorporateAction('A', 'NIFTY_50', day, seen, seen,
                                                         'UNSUPPORTED', D(1), 'synthetic')
                                meta = replace(self.series.metadata, actions=(action,))
                                reason = 'index action requires review'
                            series = replace(self.series, metadata=meta)
                            cfg, plan = self.setup_inputs(candidate, series=series, pinned=True)
                            pair = self.run_path(cfg, plan, series)[-1]
                            self.assertTrue(pair[0].signal_eligible)
                            self.assertEqual(pair[1].session, prior)
                            req = self.request(pair, plan)
                            report = self.report(cfg, plan, series, req)
                            if day <= opening and shift <= timedelta():
                                self.assertFalse(report.ranked)
                                self.assertEqual(report.other[0].quantity, 0)
                                self.assertEqual(report.other[0].reasons, (reason,))
                            else:
                                self.assertEqual(len(report.ranked), 1)
                                self.assertEqual(report.ranked[0].request.regime, pair[1])

    def test_only_request_plan_digest_changed(self):
        cfg, plan = self.setup_inputs(pinned=True)
        req = self.request(self.run_path(cfg, plan, self.series)[-1], plan)
        control = self.report(cfg, plan, self.series, req)
        self.assertEqual(len(control.ranked), 1)
        self.assertGreater(control.ranked[0].quantity, 0)
        forged = replace(req, plan_sha256='d'*64)
        report = self.report(cfg, plan, self.series, forged)
        self.assertEqual(len(report.ranked), 0, 'forged plan digest reached ranking')
        self.assertEqual(report.other[0].quantity, 0)
        self.assertEqual(report.other[0].reasons, ('index plan missing or mismatched',))

    def test_isolation_and_operational_blocks(self):
        cfg,plan = self.setup_inputs()
        with self.assertRaises(ConfigError):
            replace(plan,instrument_id='NIFTY_50')
        pair = self.run_path(cfg,plan,self.series)[-1]
        req = self.request(pair,plan)
        blocked = replace(self.base.account,entry_blocks=('reconciliation',))
        self.assertFalse(self.report(cfg,plan,self.series,req,account=blocked).ranked)
        self.assertFalse(pair[0].operational_authorized)
        self.assertFalse(pair[1].trade_authorized)
        self.assertTrue(readiness_issues(cfg))
        self.assertEqual(load_manifest('research_manifest.json').status.value,'UNSEALED')
