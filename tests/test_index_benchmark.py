"""Only generated index levels, with a pre-existing benchmark as parity control."""
from dataclasses import FrozenInstanceError, replace
from datetime import timedelta, UTC
from decimal import Decimal as D
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfo

from config import BotConfig, ConfigError, content_hash, load_manifest, readiness_issues
from data_records import Snapshot, digest
from data_validator import daily_as_of
from ledger import Record, reconstruct
from strategy import planned_levels
import test_strategy as strategy_fixtures
from regime_detector import BenchmarkBinding, Indicators, replay, replay_index
from risk_manager import size
from test_regime_detector import fixture
import test_suitability as suitability
from upstox_adapter import FixtureSeries, Release, Request

US = timedelta(microseconds=1)


def response(day, close, high=None, volume=0):
    high = close+1 if high is None else high
    return ('{"status":"success","data":{"candles":[["'
            f'{day}T00:00:00+05:30",{close},{high},{close-1},{close},{volume},0]]}}}}')


class IndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old, cls.legacy, cls.raw = fixture(215)
        cal = cls.old.calendar
        cls.cfg = BotConfig()
        cls.q = Request('NSE_INDEX|Nifty 50', 'NIFTY_50', cal.start, cal.end,
                        'NIFTY_50_PRICE_INDEX', 'SYNTHETIC')
        cls.binding = BenchmarkBinding('NIFTY_50', 'SYNTHETIC', 'Upstox-V3-index-days-1',
                                       'synthetic benchmark', cal.available_at)
        cls.times = tuple(b.available_at for b in cls.raw)
        cls.releases = tuple(Release(cls.q, b.available_at, 0, f'synthetic-{i}', 200,
                                     response(b.trading_date, 100+i)) for i, b in enumerate(cls.raw))
        cls.archive = FixtureSeries(cls.q, Snapshot(cal, (), ()), cls.releases, cls.times[-1]+US)

    def run_index(self, decisions, archive=None, config=None, binding=None):
        return replay_index(archive or self.archive, config or self.cfg, binding or self.binding,
                            self.q.start, tuple(decisions))

    def test_211_parity_and_seed(self):
        times = self.times[209:211]
        actual = self.run_index(times)
        control = replay(self.old, self.cfg, self.legacy, self.q.start, times)
        for a, b in zip(actual, control, strict=True):
            self.assertEqual(a.indicators, b.indicators)
            self.assertEqual(a.confirmation, b.confirmation)
            self.assertFalse(a.trade_authorized)
            self.assertEqual(a.price_basis, 'NONTRADABLE_PRICE_INDEX')
        first, last = actual
        # 100..299 seed = 199.5, linear recurrence increments by exactly one.
        self.assertEqual((last.indicators.ema, last.indicators.slope, last.indicators.atr,
                          last.indicators.adx), (D('210.5'), 1, 2, 100))
        self.assertFalse(first.entry_eligible)
        self.assertTrue(last.entry_eligible)
        self.assertEqual(last.confirmation.confirmed, 'TRENDING_UP')
        self.assertEqual(len(last.source_lineage), 211)
        self.assertEqual(last.config_sha256, content_hash(self.cfg))
        self.assertEqual(actual, self.run_index(times))

    def test_precision_and_nontradable_type(self):
        text = response(self.raw[-1].trading_date, D('314.123456789012345678901'), volume=987)
        releases = self.releases[:-1]+(replace(self.releases[-1], body=text),)
        series = replace(self.archive, releases=releases)
        level = series.index_as_of()[-1]
        self.assertEqual(level.close, D('314.123456789012345678901'))
        self.assertEqual(level.reported_volume, 987)
        self.assertFalse(hasattr(level, 'volume_basis'))
        self.assertTrue(level.evidence.endswith(digest(releases[-1])))
        self.assertEqual(self.run_index(self.times[-1:], series)[0].source_lineage[-1], digest(level))
        with self.assertRaises(FrozenInstanceError):
            level.close = D(1)
        with self.assertRaises(ConfigError):
            replace(level, basis='RAW')
        with self.assertRaises(ConfigError):
            replace(self.old, bars=(level,))
        with self.assertRaises(ConfigError):
            replace(self.raw[0], provider=level.provider, provider_version=level.provider_version)

    def test_spike_transition(self):
        releases = tuple(replace(r, body=response(self.raw[i].trading_date, 100+i, 500))
                         if i >= 211 else r for i, r in enumerate(self.releases))
        _, up, alert, risk = self.run_index(self.times[209:213], replace(self.archive, releases=releases))
        self.assertTrue(up.entry_eligible)
        self.assertEqual(alert.confirmation.confirmed, 'TRENDING_UP')
        self.assertEqual(alert.candidate, 'HIGH_RISK')
        self.assertTrue(alert.immediate_veto)
        self.assertFalse(alert.entry_eligible)
        self.assertEqual(risk.confirmation.confirmed, 'HIGH_RISK')

    def test_missing_conflicting_stale_and_incomplete(self):
        at = self.times[-1]
        for releases in (self.releases[1:], self.releases[:-1], self.releases+(self.releases[1],),
                         self.releases+(replace(self.releases[-1], evidence='different'),)):
            with self.subTest(count=len(releases)):
                result = self.run_index((at,), replace(self.archive, releases=releases))[0]
                self.assertEqual(result.status, 'UNKNOWN')
                self.assertFalse(result.entry_eligible)
                self.assertEqual(result.indicators, Indicators())
        for t in (at+2*US, at-timedelta(hours=1)-US):
            self.assertEqual(self.run_index((t,))[0].data_status, 'REJECTED')

    def test_delay_and_two_fresh_sessions(self):
        t = self.times[211]
        out = self.run_index((*self.times[209:211], t-US, t, t+US, *self.times[212:214]))
        self.assertEqual([x.entry_eligible for x in out], [False, True, False, False, False, False, True])
        self.assertEqual(out[2].status, 'UNKNOWN')
        self.assertEqual(out[3].confirmation.count, 0)

    def test_consumed_revision_exact_boundary_and_recovery(self):
        t = self.times[210]+timedelta(minutes=1)
        fix = replace(self.releases[2], revision=1, available_at=t,
                      body=response(self.raw[2].trading_date, 103))
        series = replace(self.archive, releases=(fix,)+self.releases)
        prefix = (*self.times[209:211], t-US)
        out = self.run_index((*prefix, t, t+US, *self.times[211:213]), series)
        self.assertEqual(out[:3], self.run_index(prefix))
        self.assertTrue(out[2].entry_eligible)
        self.assertIn('consumed_history_changed_reset_required', out[3].rejection_reasons)
        self.assertNotEqual(out[2].source_lineage[2], out[3].source_lineage[2])
        self.assertEqual(out[3].source_lineage, out[4].source_lineage)
        self.assertEqual([x.entry_eligible for x in out[3:]], [False, False, False, True])

    def test_future_append_and_invalid_release(self):
        times = self.times[209:211]
        prefix = replace(self.archive, releases=self.releases[:211])
        expected = self.run_index(times, prefix)
        self.assertEqual(expected, self.run_index(times))
        later = replace(self.releases[211], body='broken')
        extra = replace(prefix, releases=prefix.releases+(later,))
        self.assertEqual(expected, self.run_index(times, extra))
        self.assertEqual(self.run_index(self.times[211:212], extra)[0].status, 'UNKNOWN')

    def test_pins(self):
        pins = replace(self.cfg.data, provider=self.binding.provider, provider_version=self.binding.provider_version,
                       snapshot_sha256=digest(self.archive), calendar_version=self.old.calendar.version)
        times = self.times[209:211]
        ok = self.run_index(times, config=replace(self.cfg, data=pins))[-1]
        self.assertTrue(ok.entry_eligible)
        self.assertNotEqual(ok.config_sha256, content_hash(self.cfg))
        for name in ('provider', 'provider_version', 'calendar_version'):
            bad = replace(self.cfg, data=replace(pins, **{name:'wrong'}))
            self.assertEqual(self.run_index(times, config=bad)[-1].indicators, Indicators())
        with self.assertRaises(ConfigError):
            self.run_index(times, replace(self.archive, releases=self.releases[:-1]), replace(self.cfg, data=pins))

    def test_wrong_identity_and_equity(self):
        with patch('regime_detector._indicator_series', side_effect=AssertionError('bad input consumed')):
            for change in (dict(instrument_id='STOCK'), dict(provider_version='Upstox-V3-days-1'),
                           dict(provider='other'), dict(available_at=self.times[-1]+US)):
                out = self.run_index(self.times[-1:], binding=replace(self.binding, **change))
                self.assertEqual(out[0].status, 'UNKNOWN')
            equity = replace(self.q, key='NSE_EQ|SYNTHETIC_STOCK', instrument_id='ID',
                             basis='RAW_UNADJUSTED_SHARES')
            with self.assertRaises(ConfigError):
                self.run_index(self.times[-1:], replace(self.archive, request=equity))
            with self.assertRaises(ConfigError):
                self.archive.fetch()
            with self.assertRaises(ConfigError):
                replay(self.archive, self.cfg, self.binding, self.q.start, self.times[-1:])

    def test_actual_instants(self):
        ny = ZoneInfo('America/New_York')
        times = self.times[209:211]
        self.assertEqual(self.run_index(times), self.run_index([t.astimezone(ny) for t in times]))
        with self.assertRaises(ConfigError):
            self.run_index(tuple(reversed(times)))
        self.assertEqual(self.run_index(times)[-1].as_of.astimezone(UTC), times[-1].astimezone(UTC))

    def test_no_size_or_holding(self):
        t = self.times[-1]
        for key in ('NIFTY_50', 'NSE_INDEX|Nifty 50'):
            result = size(key, 99, 100, 98, 5000, 5000, 0, (), (), (), lambda q: 0, 0, t)
            self.assertEqual(result.quantity, 0)
            def fact(i, kind, **kw):
                return Record(i, 'acct', kind, t, t, t, 'SYNTHETIC', 'fixture', D(100), **kw)
            entries = (fact('d','DEPOSIT'), fact('r','RESERVE'),
                       fact('b','BUY', instrument=key, quantity=1, parent='r', series='test'))
            balance = reconstruct(entries, 'acct', t)
            self.assertTrue(balance.anomalies)
            self.assertEqual((balance.cash, balance.holdings, balance.buying_power), (100, (), 0))

    def _execution_case(self, f, instrument):
        # Model a caller presenting stock-shaped evidence under a reserved ID.
        # Build it directly so the strategy guard cannot mask the execution guard.
        symbol = 'SYN-' + instrument
        identity = replace(f.snapshot.identities[0], instrument_id=instrument, symbol=symbol,
                           evidence='synthetic identity ' + instrument)
        bars = tuple(replace(b, instrument_id=instrument, symbol=symbol) for b in f.snapshot.bars)
        snapshot = Snapshot(f.snapshot.calendar, bars, (identity,))
        tick = replace(strategy_fixtures.StrategyTests.tick, instrument_id=instrument)
        proposal = f.selection.opportunity
        original, quality = daily_as_of(snapshot, instrument, proposal.levels.session,
                                        proposal.levels.session+timedelta(days=1), proposal.selected_at)
        self.assertEqual(quality.status, 'VALID')
        source, = original
        levels = planned_levels(snapshot, f.cfg, source, proposal.levels.atr, proposal.selected_at, tick)
        key = digest((instrument, proposal.candidate, proposal.week_start,
                      content_hash(f.cfg), f.selection.initialization_start))
        opportunity = replace(proposal, instrument_id=instrument, opportunity_id=key, levels=levels)

        def bind_signal(signal):
            _, quality = daily_as_of(snapshot, instrument, signal.initialization_start,
                                     signal.session+timedelta(days=1), signal.as_of)
            self.assertEqual(quality.status, 'VALID')
            return replace(signal, instrument_id=instrument, opportunity=opportunity,
                           history_lineage=quality.lineage, identity_lineage=(digest(identity),))

        commands = []
        for command in f.chain():
            event = command.event
            linked = replace(event, trade_id=key, order_id=instrument+'-buy',
                             event_id=instrument+'-'+event.event_id,
                             parent_id=instrument+'-'+event.parent_id if event.parent_id else None)
            commands.append(replace(command, command_id=linked.event_id, trade_id=key,
                                    instrument_id=instrument, event=linked,
                                    signal=bind_signal(command.signal) if command.signal else None,
                                    point=replace(command.point, instrument_id=instrument)
                                    if command.point else None))
        return snapshot, tuple(commands)

    def test_execution_and_recommendation_isolation(self):
        suitability.SuitabilityTests.setUpClass()
        cases = suitability.SuitabilityTests()
        context = self.run_index(self.times[209:211])[-1]
        self.assertTrue(context.entry_eligible)
        with self.assertRaises(ConfigError):
            replace(cases.request, regime=context)

        f = cases.f
        stock, valid = self._execution_case(f, 'STOCK')
        submitted = f.run_sim(valid[:3], snapshot=stock)
        self.assertEqual(submitted.orders[0].reservation, D(221))
        filled = f.run_sim(valid, snapshot=stock)
        self.assertEqual([a.outcome for a in filled.audit], ['APPLIED'] * 5)
        self.assertEqual((filled.positions[0].instrument_id, filled.positions[0].quantity,
                          filled.settled_cash), ('STOCK', 2, D(9779)))

        index, denied = self._execution_case(f, 'NIFTY_50')
        for length in (1, 3, 5):
            account = f.run_sim(denied[:length], snapshot=index)
            decision = account.audit[0]
            self.assertEqual(decision.command, denied[0])
            self.assertEqual(decision.outcome, 'REJECTED')
            self.assertEqual(decision.reasons, ('nontradable benchmark cannot be a stock',))
            self.assertEqual(len(account.audit), length)
            self.assertEqual(account.events, ())
            self.assertEqual(account.orders, ())  # Reservations live on pending orders.
            self.assertEqual(account.positions, ())
            self.assertEqual((account.settled_cash, account.unsettled_proceeds), (D(10000), D(0)))
            self.assertFalse(account.operational_authorized)

    def test_research_blocked(self):
        self.assertTrue(readiness_issues(self.cfg))
        self.assertEqual(load_manifest('research_manifest.json').status.value, 'UNSEALED')

    def test_repeated_hour_release_and_close(self):
        from datetime import datetime
        from data_records import Segment, TradingDay, ExchangeCalendar
        ny = ZoneInfo('America/New_York')
        first = datetime(2020, 11, 1, 1, 45, tzinfo=ny, fold=0)
        later = first.replace(minute=15, fold=1)
        d = first.date()
        prior = first - timedelta(hours=1)
        day = TradingDay(d, (Segment(prior, first),), 'synthetic special session')
        cal = ExchangeCalendar('fold-test', prior, d, d+timedelta(days=1), (day,), 'fixture')
        q = replace(self.q, start=d, end=cal.end)
        release = Release(q, later, 0, 'fixture', 200, response(d, 100))
        series = FixtureSeries(q, Snapshot(cal, (), ()), (release,), later)
        out = replay_index(series, self.cfg, replace(self.binding, available_at=first), d, (first, later))
        self.assertEqual([r.data_status for r in out], ['REJECTED','VALID'])
        self.assertEqual(out[-1].indicators.close, 100)
        with self.assertRaises(ConfigError):
            replay_index(series, self.cfg, self.binding, d, (later, first))

    def test_stock_listing_conflict(self):
        identity = replace(self.old.identities[0], instrument_id='NIFTY_50')
        archive = replace(self.archive, metadata=replace(self.archive.metadata, identities=(identity,)))
        out = self.run_index(self.times[-1:], archive)[0]
        self.assertIn('index_has_equity_identity', out.rejection_reasons)
        self.assertEqual(out.indicators, Indicators())
