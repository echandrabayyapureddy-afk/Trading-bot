"""Offline V3 days/1 fixture decoder. No transport, credentials or research access."""
from dataclasses import dataclass, replace
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation
import json
import re
from typing import Literal

from config import ConfigError, Validated, utc_instant
from data_fetcher import ProviderUnavailable, ingest_ordered_fixture
from data_records import (DailyBar, IST, Snapshot, digest, UPSTOX_EQUITY_SOURCE,
                          UPSTOX_INDEX_SOURCE, require_stock_id)
from data_validator import daily_as_of, validate_daily


@dataclass(frozen=True)
class Request(Validated):
    key: str
    instrument_id: str
    start: date
    end: date
    basis: Literal['RAW_UNADJUSTED_SHARES', 'NIFTY_50_PRICE_INDEX']
    origin: Literal['SYNTHETIC']

    def validate(self):
        if self.start >= self.end or not self.instrument_id.strip():
            raise ConfigError('invalid range or identity')
        if self.basis == 'NIFTY_50_PRICE_INDEX':
            if (self.key, self.instrument_id) != ('NSE_INDEX|Nifty 50', 'NIFTY_50'):
                raise ConfigError('wrong NIFTY 50 binding')
        elif not re.fullmatch(r'NSE_EQ\|SYNTHETIC_[A-Z0-9_]+', self.key):
            raise ConfigError('synthetic equity key required')
        else:
            require_stock_id(self.instrument_id)


@dataclass(frozen=True)
class Release:
    """Independent fixture metadata. The V3 body does not attest these facts."""
    request: Request
    available_at: datetime
    revision: int
    evidence: str
    http_status: int
    body: str

    def __post_init__(self):
        # Opaque payloads cannot use the recursive configuration string validator.
        if type(self.request) is not Request or type(self.available_at) is not datetime:
            raise ConfigError('typed request and availability required')
        utc_instant(self.available_at)
        if (type(self.revision) is not int or self.revision < 0 or type(self.evidence) is not str
                or not self.evidence or self.evidence != self.evidence.strip()):
            raise ConfigError('release provenance required')
        if type(self.http_status) is not int or type(self.body) is not str:
            raise ConfigError('integer HTTP status and string body required')


@dataclass(frozen=True)
class IndexObservation(Validated):
    trading_date: date
    session_close: datetime
    available_at: datetime
    revision: int
    evidence: str
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    reported_volume: int
    instrument_id: Literal['NIFTY_50'] = 'NIFTY_50'
    origin: Literal['SYNTHETIC'] = 'SYNTHETIC'
    basis: Literal['NONTRADABLE_PRICE_INDEX'] = 'NONTRADABLE_PRICE_INDEX'
    provider: Literal['SYNTHETIC'] = UPSTOX_INDEX_SOURCE[0]
    provider_version: Literal['Upstox-V3-index-days-1'] = UPSTOX_INDEX_SOURCE[1]

    def validate(self):
        if (self.revision < 0 or self.reported_volume < 0
                or utc_instant(self.available_at) < utc_instant(self.session_close)
                or not 0 < self.low <= min(self.open, self.close) <= max(self.open, self.close) <= self.high):
            raise ConfigError('invalid index observation')


def _unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ConfigError('duplicate JSON key')
    return dict(pairs)


def _reject_constant(value):
    raise ConfigError('nonfinite JSON constant')


def _candles(release):
    if release.http_status != 200:
        raise ProviderUnavailable(f'offline HTTP {release.http_status}, no retry')
    try:
        doc = json.loads(release.body, parse_float=Decimal, parse_constant=_reject_constant,
                         object_pairs_hook=_unique)
    except (ValueError, InvalidOperation, RecursionError):
        raise ConfigError('invalid fixture JSON') from None
    if (type(doc) is not dict or doc.get('status') != 'success'
            or type(doc.get('data')) is not dict):
        raise ConfigError('unsuccessful V3 envelope')
    rows = doc['data'].get('candles')
    if type(rows) is not list or not rows:
        raise ConfigError('missing candles')
    return rows


def _fields(row):
    if type(row) is not list or len(row) != 7:
        raise ConfigError('expected seven daily fields')
    stamp, *prices, volume, oi = row
    if type(stamp) is not str or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}T00:00:00\+05:30', stamp):
        raise ConfigError('expected IST daily start')
    try:
        day = date.fromisoformat(stamp[:10])
    except ValueError:
        raise ConfigError('invalid exchange date') from None
    if any(type(x) not in (int, Decimal) for x in prices):
        raise ConfigError('numeric OHLC required')
    values = tuple(Decimal(x) for x in prices)
    if any(not x.is_finite() or abs(x.as_tuple().exponent) > 100 for x in values):
        raise ConfigError('nonfinite or unsupported decimal exponent')
    if type(volume) is not int or volume < 0 or type(oi) is not int or oi != 0:
        raise ConfigError('expected nonnegative integer volume and zero open interest')
    return day, values, volume


@dataclass(frozen=True)
class FixtureSeries:
    request: Request
    metadata: Snapshot
    releases: tuple[Release, ...]
    decision: datetime

    def __post_init__(self):
        # Request, Snapshot and Release validate themselves at construction.
        if (type(self.request) is not Request or type(self.metadata) is not Snapshot
                or type(self.decision) is not datetime or type(self.releases) is not tuple
                or any(type(item) is not Release for item in self.releases)):
            raise ConfigError('typed request, snapshot, releases and decision required')
        utc_instant(self.decision)
        if self.metadata.bars:
            raise ConfigError('row-free synthetic metadata required')

    def _decode(self, end=None):
        request = self.request
        cutoff = utc_instant(self.decision)
        calendar = self.metadata.calendar
        if end is None:
            end = request.end
        if type(end) is not date or not request.start < end <= request.end:
            raise ConfigError('index range outside fixture')
        sessions = calendar.sessions(request.start, end, cutoff)
        closes = {d.trading_date: utc_instant(d.segments[-1].closes) for d in sessions}
        if not closes or max(closes.values()) > cutoff:
            raise ConfigError('empty or incomplete session range')
        history = {day: [] for day in closes}
        for release in self.releases:
            available = utc_instant(release.available_at)
            if available > cutoff:
                continue
            if release.request != request:
                raise ConfigError('wrong fixture binding')
            evidence = 'SYNTHETIC:Upstox:V3:days/1:' + digest(release)
            for row in _candles(release):
                day, prices, volume = _fields(row)
                if day not in closes or available < closes[day]:
                    raise ConfigError('unexpected session or premature release')
                if request.basis == 'NIFTY_50_PRICE_INDEX':
                    bar = IndexObservation(day, closes[day], available, release.revision,
                                           evidence, *prices, volume)
                else:
                    ids = [i for i in self.metadata.identities if i.instrument_id == request.instrument_id
                           and i.start <= day < i.end and utc_instant(i.available_at) <= cutoff]
                    if len(ids) != 1 or ids[0].status != 'LISTED':
                        raise ConfigError('missing, ambiguous or inactive identity')
                    bar = DailyBar(request.instrument_id, ids[0].symbol, day, closes[day],
                                   available, *UPSTOX_EQUITY_SOURCE, release.revision,
                                   evidence, *prices, Decimal(volume))
                    result = validate_daily(bar, calendar)
                    if result.reasons:
                        raise ConfigError(', '.join(result.reasons))
                history[day].append(bar)
        for records in history.values():
            records.sort(key=lambda b: b.revision)
            if not records:
                raise ConfigError('missing completed daily candle')
            if any(a.revision == b.revision or a.available_at >= b.available_at
                   for a, b in zip(records, records[1:])):
                raise ConfigError('duplicate, conflicting or unordered revision')
        return history

    def fetch(self) -> Snapshot:
        """DailyProvider for equity. Keep every visible revision for daily_as_of."""
        r, meta = self.request, self.metadata
        if r.basis != 'RAW_UNADJUSTED_SHARES':
            raise ConfigError('index cannot supply equity bars')
        bars = tuple(bar for group in self._decode().values() for bar in group)
        snapshot = ingest_ordered_fixture(meta.calendar, bars, meta.identities,
                                          actions=meta.actions, universes=meta.universes)
        _, result = daily_as_of(snapshot, r.instrument_id, r.start, r.end, utc_instant(self.decision))
        if result.status != 'VALID':
            raise ConfigError(', '.join(result.reasons))
        return snapshot

    def index_as_of(self, *, decision_prefix=False) -> tuple[IndexObservation, ...]:
        if self.request.basis != 'NIFTY_50_PRICE_INDEX':
            raise ConfigError('benchmark fixture required')
        # Replay may use the complete exchange-day prefix, never an arbitrary shorter tail.
        end = self.decision.astimezone(IST).date() + timedelta(days=1) if decision_prefix else None
        return tuple(group[-1] for group in self._decode(end).values())

    def completed_index_at(self, at):
        """Recheck the last completed session at a later intraday report cutoff."""
        if self.request.basis != 'NIFTY_50_PRICE_INDEX':
            raise ConfigError('index archive required')
        cutoff = utc_instant(at)
        end = cutoff.astimezone(IST).date() + timedelta(days=1)
        if cutoff > utc_instant(self.decision) or end > self.request.end:
            raise ConfigError('stale_index_archive')
        sessions = self.metadata.calendar.sessions(self.request.start, end, cutoff)
        completed = [s for s in sessions if utc_instant(s.segments[-1].closes) <= cutoff]
        if not completed:
            raise ConfigError('no_completed_session')
        through = completed[-1].trading_date + timedelta(days=1)
        history = replace(self, decision=cutoff)._decode(through)
        return tuple(group[-1] for group in history.values())
