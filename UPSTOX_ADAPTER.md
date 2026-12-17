# Offline Upstox daily adapter · review candidate

The fixture shape follows the [V3 historical candle field dictionary](https://upstox.com/developer/api-documentation/v3/get-historical-candle-data/)
checked 2026-12-17. Only generated in-memory strings are supported. No SDK,
environment variables, account, token, network client, filesystem ingestion,
catalogue writer or authorization path is present. Nothing here qualifies a supplier.

## Calling the adapter

Run the example in tests/test_upstox_adapter.py (AdapterTests.test_normal_provider).
Supply a SYNTHETIC Request for one instrument and a nonempty [start,end)
exchange-date range. Each Release binds the same request to an HTTP status,
body, aware availability instant, revision integer and evidence reference. These
are independent fixture assertions. Each batch has one visibility time for all
its rows. Use separate releases for separate availability times. No time is
inferred from a date, array position, retrieval time or the response status.
A release may contain a subset of dates, including a correction to just one day.

Build FixtureSeries(request, row_free_snapshot, releases, decision). For equity,
call data_fetcher.fetch_daily(series, config) to enforce configured pins.
The returned Snapshot retains all visible revisions. Use data_validator.daily_as_of
at the decision for selected records and require VALID. Never iterate the snapshot
as if it contained only the latest records. Dated identities are mandatory.
Action and universe metadata pass through, with eligibility remaining the
responsibility of their existing consumers. This adapter cannot certify completeness.

For the benchmark call series.index_as_of(). The result is dated nontradable
NIFTY 50 price-index OHLC, latest visible version per day. Reported volume is
opaque. The current DailyBar contract requires RAW_SHARES, so no index-to-equity
conversion is supplied. The fixture key is a test binding.

## Offline NIFTY 50 integration

The index source is SYNTHETIC / Upstox-V3-index-days-1. Each immutable
IndexObservation preserves exact OHLC, the opaque reported integer volume,
session close, availability, revision and release digest. A missing volume field
remains unsupported. No adjustment evidence is inferred. Only the price levels
enter the existing numerical kernel. See REGIME_LAYER.md and the runnable
tests/test_index_benchmark.py for replay_index.

The default index_as_of() checks the full request. Replay uses
index_as_of(decision_prefix=True) with the cutoff set on a frozen copy. It
requires every expected session through the exchange date and rejects premature
or out-of-range rows. Never replay past decisions from a final selected series.
The reserved ID, key and display name are denied as stocks in the buy path,
sizing and ledger purchases. These synthetic contracts cannot authenticate
arbitrary externally relabelled data or establish real supplier completeness.

## Source and release checks after independent review

The (SYNTHETIC, Upstox-V3-days-1) pair identifies equity DailyBars only.
Regime replay checks both the asserted binding and selected visible bars.
An incompatible source yields equity_source_cannot_supply_benchmark, UNKNOWN,
empty indicators and no entry eligibility even with matching pins. The existing
synthetic index control remains supported. This check covers the declared
source pair and cannot authenticate relabelled inputs.

Release and FixtureSeries check typed metadata at construction without applying
configuration string rules to the response body. The body must be a string.
All whitespace remains in the provenance hash. At or after availability,
a non-200 status raises ProviderUnavailable before parsing. A successful body
must be valid JSON. Formatting whitespace is allowed. Empty and malformed
bodies, duplicate keys and unquoted NaN or signed infinities anywhere in the
document reject the entire call, including when found in unused metadata.

## Strict fixture conventions

- Only days/1 responses with successful status and seven fields are modeled.
  Use an IST midnight offset string for the interval start. The last calendar
  segment supplies completion. All requested sessions must have completed.
- Use exact JSON numeric prices with finite decimal exponents in [-100,100]
  to bound expansion, nonnegative integer volume and integer zero open interest.
  These restrictions and the explicit unadjusted basis describe synthetic fixtures.
  Real conventions remain unverified. There is no automatic adjustment.
- Wire order may vary. Revisions must be unique per day with strictly increasing
  availability. Each observation references a digest over the complete release,
  including request, evidence and exact response string. Reordering wire bytes
  changes provenance. Moving the decision alone leaves that digest unchanged.
- A visible error (including 429), invalid candle, incomplete range or duplicate
  rejects the call atomically. No cache, retries, quota scheduling or partial
  fallback. Future bodies are skipped. The caller must construct trusted fixture
  metadata. A synthetic label or digest cannot authenticate the source.

## Scope for review

Check a correction just before and at availability, a later corrupt release,
an exclusive-end row, a missing session, a changed source pin and index isolation.
The input is already in memory. It cannot enforce storage isolation. Never pass
a mixed partition or real provider data to this fixture adapter. Any later real
integration requires separately approved restricted storage and authorization
before opening rows, verified publication and correction history, dated universe,
identity and action evidence, approved profiles and a sealed manifest. See
REAL_DATA_EVIDENCE.md and DEVELOPMENT_READINESS.md. Keep credentials out of Git.
