"""Generated daily responses only. No Upstox client or account."""
from dataclasses import replace
from datetime import timedelta
from decimal import Decimal
import unittest
from unittest.mock import patch

from config import BotConfig, ConfigError
from data_fetcher import fetch_daily, ProviderUnavailable
from data_records import digest
from data_validator import daily_as_of
from test_data_layer import fixture, instant
from upstox_adapter import FixtureSeries, Release, Request


def body(*rows):
    return '{"status":"success","data":{"candles":[' + ','.join(rows) + ']}}'


A = '["2024-01-29T00:00:00+05:30",10,13,8,11.1234567890123456789,123,0]'
B = '["2024-01-30T00:00:00+05:30",11,14,9,12,456,0]'
US = timedelta(microseconds=1)


class AdapterTests(unittest.TestCase):
    def setUp(self):
        self.meta = replace(fixture(), bars=())
        self.start = self.meta.calendar.start
        self.end = self.start + timedelta(days=2)
        self.now = instant(self.end)
        self.q = Request('NSE_EQ|SYNTHETIC_ONE', 'ID1', self.start, self.end,
                         'RAW_UNADJUSTED_SHARES', 'SYNTHETIC')
        self.r = Release(self.q, self.now - timedelta(days=1), 0, 'fixture-v0', 200, body(B, A))
        self.series = FixtureSeries(self.q, self.meta, (self.r,), self.now)

    def run_body(self, text):
        return replace(self.series, releases=(replace(self.r, body=text),)).fetch()

    def index(self, text):
        q = replace(self.q, key='NSE_INDEX|Nifty 50', instrument_id='NIFTY_50',
                    basis='NIFTY_50_PRICE_INDEX')
        return replace(self.series, request=q, releases=(replace(self.r, request=q, body=text),))

    def test_normal_provider(self):
        with patch('socket.socket', side_effect=AssertionError('network')):
            s = fetch_daily(self.series, BotConfig())
            self.assertEqual(digest(s), digest(self.series.fetch()))
        bars, quality = daily_as_of(s, 'ID1', self.start, self.end, self.now)
        self.assertEqual(quality.status, 'VALID')
        self.assertEqual([b.volume for b in bars], [123, 456])
        self.assertEqual(bars[0].close, Decimal('11.1234567890123456789'))
        self.assertEqual(bars[0].session_close, instant(self.start, 15, 30))
        self.assertEqual(bars[0].available_at, self.r.available_at)
        self.assertEqual(bars[0].origin, 'SYNTHETIC')

    def test_pins(self):
        cfg = BotConfig()
        for key in ('calendar_version', 'provider', 'provider_version', 'snapshot_sha256'):
            with self.subTest(key=key), self.assertRaises(ConfigError):
                fetch_daily(self.series, replace(cfg, data=replace(cfg.data, **{key: 'a'*64})))

    def test_index_is_separate(self):
        series = self.index(body(B, A.replace('123,0]', '0,0]')))
        first, last = series.index_as_of()
        self.assertEqual((first.reported_volume, last.close, first.basis),
                         (0, 12, 'NONTRADABLE_PRICE_INDEX'))
        with self.assertRaises(ConfigError):
            series.fetch()
        with self.assertRaises(ConfigError):
            self.series.index_as_of()
        with self.assertRaises(ConfigError):
            self.index(body(B, A.replace('13,8', '9,8'))).index_as_of()

    def test_revision_visibility(self):
        correction = replace(self.r, revision=1, available_at=self.now, body=body(B.replace(',12,', ',13,')))
        both = replace(self.series, releases=(correction, self.r))
        self.assertEqual(replace(both, decision=self.now-US).fetch(), self.series.fetch())
        for cutoff in (self.now, self.now+US):
            snap = replace(both, decision=cutoff).fetch()
            self.assertEqual(len(snap.bars), 3)
            bars, _ = daily_as_of(snap, 'ID1', self.start, self.end, cutoff)
            self.assertEqual((bars[-1].revision, bars[-1].close), (1, 13))

    def test_future_failure_invisible(self):
        failure = replace(self.r, http_status=429, available_at=self.now+US, body='invalid')
        series = replace(self.series, releases=(self.r, failure))
        self.assertEqual(series.fetch(), self.series.fetch())
        with self.assertRaises(ProviderUnavailable):
            replace(series, decision=self.now+US).fetch()

    def test_no_partial_or_retry(self):
        for status in (401, 403, 429, 503):
            with self.subTest(status=status), self.assertRaises(ProviderUnavailable):
                replace(self.series, releases=(self.r, replace(self.r, http_status=status), self.r)).fetch()

    def test_envelopes(self):
        for text in ('', 'null', '{}', body(), body(A, B).replace('success', 'error'),
                     body(A, B).replace('"data"', '"data":{},"data"')):
            with self.subTest(text=text), self.assertRaises(ConfigError):
                self.run_body(text)

    def test_fields(self):
        for invalid in ('null', 'true', '"10"', 'NaN', 'Infinity', '-1', '0', '15', '1e999999'):
            with self.subTest(value=invalid), self.assertRaises(ConfigError):
                self.run_body(body(A.replace(',10,', ','+invalid+','), B))
        for suffix in ('-1,0', '10.5,0', 'true,0', '123', '123,1', '123,0,0'):
            with self.subTest(value=suffix), self.assertRaises(ConfigError):
                self.run_body(body(A.replace('123,0]', suffix+']'), B))

    def test_dates(self):
        for change in ('2024-01-31T00:00:00+05:30', '2024-01-29T00:00:00',
                       '2024-01-29T09:00:00+05:30', '2024-02-31T00:00:00+05:30'):
            with self.subTest(stamp=change), self.assertRaises(ConfigError):
                self.run_body(body(A.replace('2024-01-29T00:00:00+05:30', change), B))

    def test_missing_duplicate_conflict(self):
        for rows in ((A,), (A, B, B), (A, B, B.replace(',12,', ',13,'))):
            with self.assertRaises(ConfigError):
                self.run_body(body(*rows))
        with self.assertRaises(ConfigError):
            replace(self.series, releases=(self.r, replace(self.r, revision=1))).fetch()

    def test_incomplete_or_early(self):
        early = self.r.available_at-timedelta(hours=1)
        with self.assertRaises(ConfigError):
            replace(self.series, decision=early).fetch()
        with self.assertRaises(ConfigError):
            replace(self.series, releases=(replace(self.r, available_at=early),)).fetch()

    def test_suspended_or_missing(self):
        for ids in ((), (replace(self.meta.identities[0], status='SUSPENDED'),)):
            with self.assertRaises(ConfigError):
                replace(self.series, metadata=replace(self.meta, identities=ids)).fetch()

    def test_binding_and_scope(self):
        for change in (dict(origin='REAL'), dict(basis='ADJUSTED'), dict(key='NSE_FO|1'),
                       dict(end=self.start)):
            with self.assertRaises(ConfigError):
                replace(self.q, **change)
        with self.assertRaises(ConfigError):
            replace(self.series, request=replace(self.q, key='NSE_EQ|SYNTHETIC_TWO')).fetch()
        with self.assertRaises(ConfigError):
            replace(self.series, metadata=fixture())
        with self.assertRaises(ConfigError):
            replace(self.r, evidence='')

    def test_equity_cannot_confirm_regime_even_with_all_pins(self):
        from test_regime_detector import fixture as benchmark_fixture
        from regime_detector import BenchmarkBinding, Indicators, replay

        index, binding, bars = benchmark_fixture(211)
        decisions = tuple(b.available_at for b in bars[-2:])
        cfg = BotConfig()
        control = replay(index, cfg, binding, index.calendar.start, decisions)[-1]
        self.assertEqual((control.status, control.confirmation.confirmed, control.entry_eligible),
                         ('READY', 'TRENDING_UP', True))
        identity = replace(index.identities[0], instrument_id='ID1', symbol='STOCK',
                           evidence='synthetic equity')
        meta = replace(index, bars=(), identities=(identity,))
        request = replace(self.q, start=index.calendar.start, end=index.calendar.end)
        releases = tuple(Release(request, b.available_at, 0, 'stock', 200, body(
            f'["{b.trading_date}T00:00:00+05:30",{b.open},{b.high},{b.low},{b.close},100,0]'))
            for b in bars)
        series = FixtureSeries(request, meta, releases, decisions[-1])
        snap = fetch_daily(series, cfg)
        self.assertEqual(len(snap.bars), 211)
        pinned = replace(cfg, data=replace(cfg.data, provider='SYNTHETIC',
                         provider_version='Upstox-V3-days-1', calendar_version=index.calendar.version,
                         snapshot_sha256=digest(snap)))
        stock = BenchmarkBinding('ID1', 'SYNTHETIC', 'Upstox-V3-days-1', 'fixture',
                                 index.calendar.available_at)
        with patch('regime_detector._indicator_series', side_effect=AssertionError('consumed equity')):
            results = replay(fetch_daily(series, pinned), pinned, stock, request.start, decisions)
        self.assertEqual(len(results), 2)
        for result in results:
            self.assertIn('equity_source_cannot_supply_benchmark', result.rejection_reasons)
            self.assertEqual((result.data_status, result.status), ('REJECTED', 'UNKNOWN'))
            self.assertEqual(result.indicators, Indicators())
            self.assertIsNone(result.candidate)
            self.assertIsNone(result.confirmation.confirmed)
            self.assertFalse(result.entry_eligible)

    def _both(self):
        return ((self.series, FixtureSeries.fetch),
                (self.index(self.r.body), FixtureSeries.index_as_of))

    def test_formatting_preserved(self):
        for series, read in self._both():
            original = series.releases[0]
            for text in (original.body+'\n', ' \t'+original.body+'\r\n '):
                with self.subTest(reader=read.__name__, padding=repr(text[-2:])):
                    formatted = replace(original, body=text)
                    self.assertEqual(formatted.body, text)
                    self.assertNotEqual(digest(formatted), digest(original))
                    for offset in (-US, timedelta(), US):
                        at = self.now + offset
                        later = replace(formatted, available_at=self.now, revision=1)
                        result = read(replace(series, releases=(original, later), decision=at))
                        records = result.bars if read is FixtureSeries.fetch else result
                        latest = max(records, key=lambda b: b.revision)
                        self.assertIn(latest.close, (Decimal('11.1234567890123456789'), 12))
                        self.assertEqual(latest.revision, int(at >= self.now))
                        self.assertTrue(latest.evidence.endswith(digest(later if at >= self.now else original)))

    def _visibility(self, text, status):
        for series, read in self._both():
            original = series.releases[0]
            later = replace(original, available_at=self.now, revision=1, http_status=status, body=text)
            combined = replace(series, releases=(original, later))
            with self.subTest(reader=read.__name__, status=status, text=text[:35]):
                self.assertEqual(read(replace(combined, decision=self.now-US)), read(series))
                for at in (self.now, self.now+US):
                    with self.assertRaises(ConfigError) as error:
                        read(replace(combined, decision=at))
                    self.assertIs(type(error.exception), ProviderUnavailable if status != 200 else ConfigError)

    def test_opaque_body_visibility(self):
        for status in (200, 429):
            for text in ('', '  \n', 'bad', ' {broken '):
                self._visibility(text, status)

    def test_release_types_and_metadata_still_strict(self):
        for change in (dict(body=None), dict(body=b''), dict(body=0), dict(evidence=' padded '),
                       dict(http_status=True), dict(revision=True), dict(request=None),
                       dict(available_at=self.now.replace(tzinfo=None))):
            with self.assertRaises(ConfigError):
                replace(self.r, **change)
        for change in (dict(releases=[self.r]), dict(releases=(None,)), dict(metadata=None),
                       dict(decision=self.now.replace(tzinfo=None))):
            with self.assertRaises(ConfigError):
                replace(self.series, **change)
        with self.assertRaises(ConfigError):
            replace(self.q, instrument_id=' padded ')

    def test_nonfinite_anywhere_only_when_visible(self):
        for constant in ('NaN', 'Infinity', '-Infinity'):
            for value in (constant, '{"nested":[' + constant + ']}'):
                self._visibility('{"extra":' + value + ',' + self.r.body[1:], 200)
