# Offline benchmark-to-strategy integration · awaiting independent read-only review

Primary chinmaymr37/Trading-bot main bb868c11a591c9e97fc003cd63d9c06165f7efa5
and secondary echandrabayyapureddy-afk/Trading-bot main f9bdf6ab0697adf3a239bdac5dc3868be718344c
share tree c433f21029f1b45e054cca0180ab5488a93030c0. The release commit
closed the preceding benchmark milestone with 538 tests. Older status text is historical.

Local branch prompt9-research. Read STRATEGY_LAYER.md and SUITABILITY_LAYER.md
first. Verify `sha256sum -c INDEX_STRATEGY_REVIEW.sha256` and run TEST_RESULTS.md
commands. Preserve historical manifests against their own releases and exclude
the pre-existing REAL_DATA_EVIDENCE.md edit. No new dependencies.

## F1–F3 corrections awaiting separate re-review

Incoming INDEX_STRATEGY_REVIEW.sha256 was
ea1e20ce1a74c861aaa87938783e6c9e90d62865a24b11e401abdcf7578f0560.
The ten incoming hashes verified before edits. This round changes strategy.py,
suitability.py, tests/test_index_strategy.py, STRATEGY_LAYER.md,
SUITABILITY_LAYER.md, PROJECT_HANDOFF.md, TEST_RESULTS.md and refreshes the
candidate manifest. The excluded evidence SHA-256 remains
62092c48f0eff8aaade405af6d1a80b10c0947d2321b3fb224770a6db23e90e8.

Independently repeat the November 16 stock substitution with the initial pin,
then rebind only the changed stock and remove the benchmark. Verify that only
valid stock evidence can produce or resolve an exit. Check both candidates for
listing and action conflicts at the November 17 opening, including historical
and future controls. Change only the request plan hash and confirm the exact
rejection reason. In memory, remove only the digest equality in _verify_index
and confirm test_only_request_plan_digest_changed catches the forged ranking.
Verify all candidate fingerprints before and after read-only review.

Trace upstox_adapter.FixtureSeries.completed_index_at, strategy.IndexPlan and
EMACrossoverStrategy.replay_index into suitability.IndexRequest and weekly_report.
Use tests/test_index_strategy.py as a starting point for independent generated
fixtures. Challenge the month-end daily EMA, unseen corrections becoming visible
at report time, altered evidence with recalculated hashes, separate pins, immediate
veto, recovery, stock-only ranking and persistent exits during benchmark failure.

No implementation or publication beyond this local candidate is authorized.
Research remains blocked, the real manifest UNSEALED and submission disabled.
Do not use real observations, evaluate the holdout or start Prompt 12.

# Offline NIFTY 50 regime integration · local candidate for independent review

Release e842f5061ab1c80852ff72e08831e4765423850a closed the adapter.
Secondary 3c829506c2a56ec7a8eb6904eaae498c61a12113 has the same tree
35f6854006ae990f71fc39e93191871a702ca976. The baseline suite had 523 tests.
Preserve the unrelated REAL_DATA_EVIDENCE.md edit. No publication authorized.

Read REGIME_LAYER.md and UPSTOX_ADAPTER.md first. Check the candidate with
`sha256sum -c INDEX_BENCHMARK_REVIEW.sha256` and run the commands in TEST_RESULTS.md.
The historical UPSTOX_REVIEW.sha256 describes the published tree only.
Review upstox_adapter.py and regime_detector.py with tests/test_index_benchmark.py.
Inspect data_records.py and the stock-only guards in strategy.py, execution_engine.py,
risk_manager.py and ledger.py. README.md links the new entry point.

Independently generate at least 211 releases. Challenge parity with the approved
synthetic index fixture, an extreme range, delayed and conflicting releases,
revisions across cutoffs, repeated local hours, stale coverage and incorrect pins.
Verify no recommendation, sizing, execution or holding can result from the index.
Use generated data only. Real research, holdout evaluation and submission remain
blocked. Stop after a read-only verdict. Earlier handoff sections are historical.

# Offline Upstox adapter · F1–F3 corrected locally, independent re-review pending

Primary dfb9ae6c586d4108fd6d99dceba02233c17816c0, release tree
7c6d25364716b08729f71abceee8eb22da8e1293. Preserve the prior uncommitted
REAL_DATA_EVIDENCE.md intake separately. Earlier release notes follow unchanged.

Read UPSTOX_ADAPTER.md, upstox_adapter.py and tests/test_upstox_adapter.py.
Use the commands in TEST_RESULTS.md. Independently challenge delayed revisions,
missing or invalid sessions, binding conflicts, HTTP failures and index separation.
Review data_records.UPSTOX_EQUITY_SOURCE and regime_detector.replay with
211 completed synthetic stock sessions and matching pins. Verify zero indicator
calls, UNKNOWN and no eligibility, then check a genuine synthetic index control.
Check both readers immediately before, at and after each release. Include padded
valid JSON, empty HTTP 429, blank HTTP 200 and nested nonfinite JSON constants.
Verify exact raw provenance and no partial output. The incoming six-file review
manifest was 13636c420bdabcf31c04e8201d9b456e505bb01ef33612c83226b2e4921410d2.
Check the eight candidate files against UPSTOX_REVIEW.sha256 using
`sha256sum -c UPSTOX_REVIEW.sha256`. The manifest excludes itself and the
unrelated supplier intake. The adapter uses synthetic releases only. No real
authorization, broker access, holdout evaluation or Prompt 12 work is included.

# Restricted development reader engineering phase closed

The owner approved closure and publication after an independent read-only GO.
The reviewer reported 505 passing tests. The overlapping calendar was rejected
with zero row opens. Equivalent UTC and New York closes returned identical rows
with the same partition pin. The genuinely later close was rejected.

This heading and closure note are the only post-review edit. The pre-closure
handoff starts at the next heading and extends to EOF. Apply its documented
normalization to those bytes to reproduce its reviewed fingerprint. The seven
other candidate files retain their reviewed bytes. Earlier pending-review
statements below describe the candidate before approval.

Real development research, optimization, manifest sealing, final holdout
evaluation, broker submission and live operation remain blocked.

# Restricted development integration · local review candidate

Start with REAL_DATA_EVIDENCE.md for official documentation, scope of each claim,
unknown real coverage, and outstanding approvals. Both real research and submission
remain BLOCKED. No real partition is approved. The manifest remains UNSEALED.

restricted_development.read_development is the new synthetic-only entry point.
Supply a trusted open development-directory descriptor and independently provisioned
pins for the manifest and Partition catalogue. The catalogue covers the development
directory identity (POSIX device/inode), row-free synthetic metadata, snapshot ID/digest
and dated daily object hashes. Provisioning is a custodian trust boundary. The existing
guard checks the entire [warmup_start,end) using the actual authorization time and four
profiles. The decision cutoff is separate. Session, membership and catalogue checks
precede all row opens. Relative names come only from validated session dates.
Files must be regular, single-link objects; final symlinks are refused. The reader checks
bytes and headers, validates raw series and returns only visible revisions. The trace
records the request, successful opens and selected identities/dates/revisions. Rejection
publishes no partial result. No cache, implicit retry, directory scan or network access.

This POSIX adapter exercises an immutable, custodian-controlled synthetic layout.
Device/inode binding is mount-local; it does not authenticate an untrusted custodian
or confine arbitrary Python. The caller must keep the descriptor valid and the
directory immutable. There is no production mount, signed catalogue, real-data decoder
or downstream study run. All manifest instruments need consistent coverage in this
narrow adapter. Nonbenchmark instruments require visible membership for each session.
Raw rows do not implement corporate-action conversions. The reader returns the vintage
at one decision; historical replay must call it at each actual cutoff.

New files: REAL_DATA_EVIDENCE.md (register), restricted_development.py (reader),
tests/test_restricted_development.py (physical storage probes). The repeated-hour correction below also changes config.py and config_contracts.py. Reproduce in this checkout with bytecode disabled:

```sh
PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -p test_restricted_development.py -q
PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -p test_development_readiness.py -q
PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -q
git diff --check
```

The reviewer should instrument os.open, repeat the end-boundary, revocation,
sentinel change, wrong-directory and revision-cutoff probes, and verify that no
holdout object opens and no rejected read returns rows. All release policies stand.
Separate independent read-only review is pending.

## Pre-open eligibility correction · awaiting read-only re-review

For each authorized daily object, the reader checks type and link count using
descriptor-relative stat with follow_symlinks=False. In the immutable custodian
directory model a pre-existing multi-link or nonregular object is refused before
any row-file open attempt for it. O_NOFOLLOW remains active. After a successful
open the reader checks the descriptor's type, link count and device/inode against
the pre-open observation before reading bytes. A replacement observed at this
stage can produce an open trace but yields no rows. The two system calls do not
provide atomic exclusion of a concurrent writer. Production still requires
separate immutable provisioning and restricted storage permissions.

Independent reviewer: add a second hard link to the first valid synthetic daily
object. Keep the catalogue pin and request fixed and instrument os.open. The
incoming candidate made one attempt; the corrected reader makes zero, traces
only the request, and raises ConfigError. Remove only the link and repeat:
two authorized opens return four rows. Also try replacing the checked object
with an identical-byte different inode between stat and open. Confirm rejection
before data consumption. Repeat the existing interval, revision, approval,
sentinel and partial-failure checks.

## Repeated-hour authorization correction · local independent review pending

Baseline e18e4e81bdddbaf59aaee5b317c31661b651b61e, branch prompt9-research.
A New York approval boundary of 2024-11-03 01:45 fold=0 is 05:45 UTC.
Authorization at 01:15 fold=1 is 06:15 UTC. Before this correction, both
revocation and expiry allowed that request in local time (two opens, four rows)
while rejecting its UTC equivalent (zero opens). Python compares wall times
when two aware datetimes share the same timezone object.

config.py supplies a UTC comparison key and checks snapshot/seal order, the
authorization cutoff and fee interval binding. config_contracts.py uses instant
order for historical coverage, evidence, verification and approval checks.
restricted_development.py uses a UTC decision instant for comparisons after
checking the exchange date in Asia/Kolkata. Request traces retain the supplied
timestamps. Configuration serialization, hash inputs, session dates and the
exclusive development end use the existing contracts.

Independent reviewer: run the commands above and the test_config.py,
test_contracts.py and test_review_regressions.py suites with the same flags.
Repeat both denial probes with one shared ZoneInfo("America/New_York") and
in UTC. Keep the decision and partition fixed. One microsecond before the
boundary expect two authorized opens and four rows. At the boundary, one
microsecond later, and at 06:15 UTC, expect ConfigError, zero calls to os.open
and only a request trace. Check the snapshot/seal and evidence chronology tests
in tests/test_restricted_development.py. The reader remains synthetic-only.

## Calendar corrections · pending independent read-only re-review

On the synthetic 2022-11-06 session, the incoming reader accepted overlapping
segments ending at 06:50 and 06:10 UTC. A decision at 06:15 opened one object
and returned two rows. TradingDay now rejects that calendar during construction,
before any row open. Segment duration and ordering use utc_instant in
data_records.py. A forward segment spanning the clock rollback is valid.
Reversed and touching segments are rejected. Exchange dates still use Asia/Kolkata.

The incoming reader accepted a 05:45 UTC calendar close but rejected the same
close represented as 01:45 EDT with the same partition pin. data_validator.py
now compares both session closes as instants. The reader returns identical rows
for those two representations. The 01:45 EST control, one hour later, fails
row validation after one authorized open, with no returned selection.

This correction edits data_records.py, data_validator.py, the reader tests and
this handoff. The other four files below carry forward the earlier candidate.
Re-review all eight fingerprints, then repeat the three new synthetic
test_restricted_development.py probes with os.open instrumented. Run the data,
Prompt 3 correction, reader, readiness, config, contract and review-regression
suites and the complete suite using the warnings-as-errors commands above.

Review candidate SHA-256 (raw file bytes except the handoff):

* `437761b30043ae69c343b2bcbea0519a167930e711c15ebabaefda214a4f9226` — REAL_DATA_EVIDENCE.md
* `ffe40ee9c18d8171f509735e932b304d4c7c87ab4541315d5f75b667f0c175b7` — config.py
* `ed4087e87ff168b03b0a2a2e877d05704bc94f6d13a82d2f3749c3b83baa84f2` — config_contracts.py
* `2fc7c8923a4731291961d9e6f3090d29847a3f6fd8c4b971c3cb11b275803086` — data_records.py
* `002480cefd59c9f5257ba345660be01b16fbdef0e772d11a0b937337bd4a2493` — data_validator.py
* `700fb867dbb8b59e57c04c857bc1d4a82d4a2779599dfa2e13e9abe1b9ec88d2` — restricted_development.py
* `9fb5dc2ca78d1a79f8987852445a04af2fc6a1efb6a2a52b803e791e378eee4e` — tests/test_restricted_development.py

Handoff fingerprint convention: hash the entire file with the 64 digits on the next line replaced by zeros.
Handoff-SHA256: 8a56d13e0012269dce44671e7594f4d1e6fb653f850991804dfcfe5a5eeb930b

# Development-data readiness preparation · closed

The owner approved closure and publication after an independent read-only GO review.
The review exercised the exclusive development boundary, mismatched hashes, the
UNSEALED manifest and approval revocation. The release check verified all four
reviewed file hashes before closure edits. The Python implementation, its tests
and DEVELOPMENT_READINESS.md retain their reviewed bytes.

Run `PYTHONDONTWRITEBYTECODE=1 python development_readiness.py` to inspect the
current evidence gaps without reading market rows. See DEVELOPMENT_READINESS.md
for the evidence inventory and TEST_RESULTS.md for the release checks.

Real research remains BLOCKED and the real manifest remains UNSEALED. Prompt 12’s
one-time final holdout evaluation remains pending. Broker connections and submission
remain blocked. Real-data evidence preparation and restricted development integration
await a separate bounded implementation prompt.

# Prompt 11 closure · independent adversarial QA

The owner approved closure and publication after the separate read-only re-review
returned GO. The verified candidate diff against the primary Prompt 10 parent was
`4118b3666d0c8543618a796f49b31746ea4ced794b630a3d1181e1a6e823c727`.
Only README.md, TEST_RESULTS.md and this handoff received closure edits.

The reviewer checked alias reuse immediately before, at and after receipt
visibility through restart, valid redelivery and unique exits. A correctly
rehashed unsupported universe claim remained BLOCKED under the original STARTED
receipt after restart, with the original receipt retained. See TEST_RESULTS.md
for release checks. The real manifest remains UNSEALED. Research and execution
remain synthetic-only. Submission and operational readiness remain blocked.
Prompt 12 requires separate owner authorization.

## Historical Prompt 11 correction notes

The following notes record the earlier candidate and its review instructions.

The candidate is based on primary Prompt 10 commit
`050957bd76c111363a0a82c07a97bc269d8b6fe6`. Execution replay now remembers
command aliases for identical event deliveries. Research checks command and event
identities across the decision account audit and visible outcome receipts.
Suitability requires visible dated membership for ranking and binds the membership
record to the proposal dependencies. Research verifies an asserted universe version
at the decision cutoff. An absent claim retains the historical universe limitation.

Re-run the execution, suitability, research and walk-forward suites, then the full
suite. Challenge the alias reuse exit, the 110/109 fill at the later receipt boundary
through restart, and membership exclusion, missing evidence and future publication.
The checked-in Prompt 10 example and review manifest identify the published release.
Prompt 11 closure and publication require separate approval.

## Historical cross-layer corrections

The incoming seven-file diff had SHA-256
`2f90ae3801a4cbba541856a1576eb5673038a3a4e99d057a0250c2f7a0bdf8e2`.
Both independent-review failures were reproduced before editing.

* Each accepted alternate command ID gets one `REDELIVERED` audit receipt.
  The underlying event, applied receipt, cash, holdings and proceeds keep their
  original values. Research resolves redeliveries against the underlying visible
  event and checks reserved IDs across the decision account and outcome receipts.
  The accounting and walk-forward owners count applied fills only.
* A research run claiming a universe version must set `RunSpec.membership_sha256`
  to the digest of the exact dated Universe selected from the synthetic snapshot.
  The run ID commits to this pin before evaluation. The saved report carries that
  record. Construction and journal reconstruction verify the version, membership
  digest, inclusive publication cutoff, half-open effective dates and the
  survivorship statement. With no claim, omit the pin and retain the warning.
  Historical unpinned no-claim reports with the warning remain readable under
  their original run IDs. Historical unsupported claims reconstruct as BLOCKED
  and their original receipts remain available. These checks establish internal
  consistency within a synthetic run. External provenance remains unverified.

**Independent re-review.** Start from this uncommitted checkout on
`prompt9-research`. Use the five unittest commands in the correction request
with bytecode disabled and run `git diff --check`. Use disposable stores outside
the checkout. Replay a fill and its alias, then supply a separate applied exit
receipt using the alias. Check one microsecond before, at and after visibility,
reopen the journal, and compare balances with the original fill. Repeat with a
unique exit ID and with an identical redelivery. For universe evidence, try
substituting both the claimed version and membership payload under the original
STARTED record. Remove the warning from a no-claim report, recompute each
terminal checksum, and verify that replay retains the receipts and returns
BLOCKED before and after restart. Check valid pinned and historical no-claim
controls. Repeat the earlier F1–F4 probes. Prompt 11 remains open.

# Prompt 10 closure · 2026-11-22

The owner approved closure and publication after a separate independent GO review.
The reviewer reproduced the synthetic report and challenged fold boundaries,
receipt timing, gaps, missing marks and restart behavior. All nine candidate
hashes matched before release preparation. P10_REVIEW_MANIFEST.json preserves
the independent review snapshot. Only this handoff, README.md and TEST_RESULTS.md
received closure edits after review.

The primary and secondary release parents are the respective published Prompt 9
heads. See WALK_FORWARD_LAYER.md for reproduction and TEST_RESULTS.md for the
release checks. No real outcome research or broker action is authorized. The
real manifest stays UNSEALED, submission and operational readiness stay blocked,
and Prompt 11 requires separate owner authorization.

# Prompt 9 closure — 2026-11-19

The user approved closure and publication on both main branches after a separate
independent read-only GO review. The reviewer checked delayed fill conflicts in
both input orders and suitability hash contradictions across journal restart.
The release uses the reviewed implementation and tests. All eight review hashes
matched before edits to README.md, RESEARCH_LAYER.md, TEST_RESULTS.md and this
handoff. P9_REVIEW_MANIFEST.json preserves the pre-release review record.

Read RESEARCH_LAYER.md for the supported synthetic workflow and TEST_RESULTS.md
for release checks. The release completion report records the verified remote
heads and shared file tree. Real research, holdout access, broker connections,
submission and operational readiness remain blocked. The real manifest remains
UNSEALED. Prompt 10 requires separate authorization. Earlier entries are historical.

# Prompt 9 second correction package awaiting independent read-only review

The latest corrections cover conflicting execution event IDs across different
command IDs and contradictory daily suitability hashes inside a saved report.
Verify P9_REVIEW_MANIFEST.json, then run the focused and complete suites listed
in TEST_RESULTS.md. Repeat the delayed conflict in both input orders and both
directions of suitability hash mismatch through the journal before and after
restart. The earlier command-ID and semantic replay regressions remain in scope.
Candidate is local on prompt9-research at baseline
85c5df8f0f975bbf888357cd2663c4dc5b60880e. Prompt 9 remains open.

# Prompt 9 corrections awaiting independent re-review

Both MEDIUM findings from the separate NO-GO review reproduced on the eight-hash
candidate. Visible outcome command conflicts now fail before digest selection. The
report constructor and durable replay share semantic checks for PASS and INCOMPLETE.
The append journal preserves inconsistent terminal receipts for diagnosis across restart.
See RESEARCH_LAYER.md and the newest TEST_RESULTS.md entry. Verify the regenerated
P9_REVIEW_MANIFEST.json and independently repeat the two original reproductions,
including late/duplicate receipts and correctly rehashed invalid reports after restart.
Local branch prompt9-research, baseline 85c5df8f0f975bbf888357cd2663c4dc5b60880e.
Prompt 9 closure and publication await separate authorization.

# Prompt 9 — local implementation; separate review required

Verified primary release 85c5df8f0f975bbf888357cd2663c4dc5b60880e and secondary
3bca79977d7448cef138df68a5e19d2a784eca7a at common tree
989e8b1e2aa6e8c15fbf4e5a9c1a6a8a8e8412e7. Remotes are unchanged.
Local review path: /workspace/scratch/36d4b58ef0cb/prompt9-research
Branch: prompt9-research; based on the primary release. The older
prompt2-corrections folder was stale (Prompt 6 plus uncommitted Prompt 7); it and
its unrelated work were preserved. See RESEARCH_LAYER.md for baseline retrieval.

New records, fixed pipeline and research-only SQLite store consume genuine immutable
upstream records without implementing another signal/fee/risk/exit engine. Static
legacy dispositions are in RESEARCH_LAYER.md; no legacy code imported/executed/reused.
All earlier source/tests/config/manifest and historical P7/P8 manifests remain intact.

Read RESEARCH_LAYER.md, research_records.py, research_pipeline.py,
research_journal.py and tests/test_research_pipeline.py. Review preflight before fixture
access, predictive/outcome time separation, hash/source bindings, incomplete statuses,
run versus retry identity, crash/restart/conflict behavior, protected-path checks and
in-process isolation limits. No actual historical authorization path exists here.

Final checks: 36 focused and 449 complete tests passed; zero failures/skips/warnings.
Whitespace checks passed. No commit/push, phase closure, holdout access, broker
connection or Prompt 10 work.
The real manifest is UNSEALED; review-to-execution bridge and operational readiness
remain blocked. TEST_RESULTS.md records actual test results; P9_REVIEW_MANIFEST.json
binds final candidate files. Next: separate independent read-only review, then user
approval before any closure/publication or subsequent phase.

---

# Prompt 8 — approved closure and authorized release

The user approved closure after a separate independent read-only GO review reporting
33 focused / 413 total passing tests and all seven P8_REVIEW_MANIFEST.json hashes.
Release preparation independently verified all seven hashes before edits and both
expected remote main heads: primary e93f63259e51cfc0589a219ee6ec933afee8c499,
secondary 55f91a83ab0c885d53f40898550f3f3e9a50eb4a, common baseline tree
0920b5a58d15dac08adef973a6af7af65b1546b9. No unexpected divergence was found.

Reviewed source/tests remain byte-identical. P8_REVIEW_MANIFEST.json is retained as
the historical review snapshot; its documentation hashes predate the explicitly
authorized closure documentation edits. See the newest TEST_RESULTS.md entry for
release test results. Publication is authorized to both repositories with separate
parents and an identical release tree. Final resulting SHAs are verified and reported
after publishing; this pre-publication entry does not assert a completed remote update.

Read SUITABILITY_LAYER.md first. Ranked rows are individual alternatives, not an
additive basket. Review-to-execution submission remains unsupported and blocked;
operational readiness remains blocked. Actor authentication, production storage and
real data/broker integration remain unverified. The real manifest remains UNSEALED.
No holdout research or broker connection occurred. Prompt 9 requires separate user
authorization. All earlier review/approval status entries below are historical.

---

# Prompt 8 — local independent-review candidate

Baseline primary main e93f63259e51cfc0589a219ee6ec933afee8c499; secondary main
55f91a83ab0c885d53f40898550f3f3e9a50eb4a. Both heads verified unchanged at start.
Prompt 7 closure/publication is authoritative; older phase restrictions below are
historical. Starting working tree was clean. Only Prompt 8 local work is authorized.

Read SUITABILITY_LAYER.md, suitability.py, human_review.py and tests/test_suitability.py.
Important review targets: individual alternative sizing versus additive basket use;
upstream strategy provenance; evidence expiry and exact proposal binding; durable
receipt ordering/conflicts; conservative revalidation; unconditional submission block.
Only Prompt 6 may handle downstream execution facts. Fixed policies and all earlier
source/test files are unchanged. Real research manifest remains UNSEALED.
No commit/push, real market/holdout research, broker access or Prompt 9 work.
Verification: 33 focused / 413 complete tests passed, zero failures/skips/warnings;
whitespace checks passed. P8_REVIEW_MANIFEST.json binds the local review files.
See TEST_RESULTS.md for actual runs. Next: separate independent read-only review;
closure/publication requires the user's separate approval.

---

# Prompt 7 — approved closure and authorized release

2026-11-16: the user approved Prompt 7 closure following a separate independent
read-only GO review (66 focused / 380 complete tests). This release preserves all
six reviewed source/test hashes in REVIEW_MANIFEST.json. That manifest remains an
immutable record of the reviewed local candidate; its status is historical.

Release verification reproduced 66 focused tests (4.087s) and 380 complete tests
(60.707s), zero failures/skips and no emitted warnings. Whitespace checks passed.
Primary baseline: ffb38ef4c11987fe508113443e58747c1db6ea5e.
Secondary baseline: 941212a5e36632e52ddbb53f2b3bdccb75f08350.
Both remote heads were verified at tree 3deb71e7ed29305f443d3a44ef99046612c0b7c0.
Publication is authorized to both main branches, preserving separate parents and
using an identical release tree. Final remote commit/tree verification belongs in
the release completion report; this pre-publication record does not assert success.

Operational readiness remains blocked, real profiles remain unverified and the
research manifest remains UNSEALED. Manual approval/manual broker placement,
fixed safety limits and legacy files are unchanged. Production integration and
unsupported workflows remain bounded by ACCOUNTING_RISK_LAYER.md.
Prompt 8 requires separate authorization. Earlier status entries below are historical.

---

# Prompt 7 purchase-conservation corrections — re-review required

2026-11-16: verified baseline ffb38ef4c11987fe508113443e58747c1db6ea5e and all
six source/test hashes before editing. Preserved the existing local candidate.
Corrected MEDIUM zero-cost BUY and HIGH competing-reservation cash defects in
ledger.py only. Both checks run before any holding, cash or reservation mutation.
Original representable BUY records survive in the journal as blocking anomalies.
The prior paid-fee/refund and side-aware fee corrections are unchanged.

Tests cover both reproductions, exact/just-over boundaries, valid positive purchases,
own-versus-other reservations, duplicate/conflicting receipts and durable restart.
Read the newest TEST_RESULTS.md entry for actual results; REVIEW_MANIFEST.json
contains regenerated source/test hashes. Final verification: 66 focused and 380
total tests passed, zero failures/skips/warnings; diff check passed.
Prompt 7 is NOT closed or published.
Next: separate independent read-only re-review. No Prompt 8 authorization.

---

# Prompt 7 focused corrections — independent re-review required

Baseline verified: ffb38ef4c11987fe508113443e58747c1db6ea5e, main.
All six pre-correction REVIEW_MANIFEST.json hashes matched the local candidate.
Existing Prompt 7 work was preserved. Prompt 7 is NOT approved for closure.

Both separate-review findings reproduced before editing:
F1 (HIGH): paid estimate reduction consumed an unrelated payable, and ADJUST
could book a second benefit. F2 (MEDIUM): an opposite-side quote reversed a
previously accrued side-only scoped charge. Both are corrected locally.

ledger.py now attributes due/paid balances to individual CHARGE IDs. PAY parents
are explicit in the projector; legacy unlinked payments require unique attribution.
ACTUAL_CHARGE affects only its own charge and creates a nonspendable receivable
for excess payments. REFUND receipts consume that receivable once. Generic ADJUST
and sale SETTLE cannot bypass this workflow. Ambiguities retain facts with anomalies.

fee_model.py now exposes ScopeTotals with scope identity and separate BUY/SELL
turnovers, plus bound cumulative FeeQuote.accrued/previous state. Opposite-side
quotes preserve accruals. Unbound charged tuples and ambiguous dependent bases
are rejected. Explicit correction evidence permits tested negative revisions.
One-shot scalar estimates remain supported; they cannot seed incremental quotes.
The execution adapter still rejects unsupported cross-order fee scopes.

Read ACCOUNTING_RISK_LAYER.md for correction workflow and limitations. Exact new
source/test hashes are in regenerated REVIEW_MANIFEST.json. Final actual tests
are recorded at the top of TEST_RESULTS.md. No published source/configuration,
safety values, manual placement or operational gate changed. Manifest UNSEALED.
No commit, push, broker connection, holdout access, research or Prompt 8.
Next: separate independent read-only re-review of F1/F2 and the complete candidate.
Correction verification: 60 focused and 374 complete tests passed, zero failures/
skips/warnings; git diff --check passed. Earlier counts/status below are historical,
not closure approval.

---

# Current handoff — Prompt 7 local review candidate, 2026-11-15

Primary main baseline ffb38ef4c11987fe508113443e58747c1db6ea5e; secondary main
941212a5e36632e52ddbb53f2b3bdccb75f08350; both remotes verified at common tree
3deb71e7ed29305f443d3a44ef99046612c0b7c0 before editing. Local tree was clean.
Baseline reproduced: 314 tests passed in 86.460s, zero failures/skips/warnings.

Read ACCOUNTING_RISK_LAYER.md, then fee_model.py, ledger.py, portfolio.py,
risk_manager.py, accounting_adapter.py and tests/test_accounting_risk.py.
No new dependencies; standard-library SQLite provides atomic local journal storage.
REVIEW_MANIFEST.json records exact source/test hashes for subsequent release checks.
Final verification: 45 focused and 359 total tests passed, zero failures/skips/
warnings; git diff --check passed. Exact commands appear in TEST_RESULTS.md.

Ownership: Prompt 6 remains the only exit/fill engine; accepted audit facts project
into one accounting reducer and optional durable journal. Entry checks reconcile
that projection with the simulator before computing risk approval. No published
execution/configuration/strategy files changed. Real manifest stays UNSEALED.
No legacy imports, holdout access, performance research, commit or push.

Outstanding: real broker/rate approval, production provider/evidence authentication,
complete historical marks, deployment storage security and scalability. Prompt 6
settlement/flow/resumption injection, partial execution, order replacement and
cross-order fee-scope integration remain explicitly unsupported. Standalone journal
settlement/flows/clearance must not be presented as supported simulator resumption.
Review focus: conservation, exactly-once projection, worst-price costs, own versus
other reservations, mark vintage, NAV flows/clearance and late receipt quarantine.

Next action: separate independent read-only Prompt 7 review and user approval.
Prompt 7 is NOT closed. Prompt 8 is NOT authorized. Earlier handoffs are historical.

---

# Current handoff — Prompt 6 approved closure and release

2026-11-14: the user reports a separate planning-chat read-only review with GO,
54 focused and 314 complete tests passing, and explicitly approves Prompt 6 closure
and publication to both repositories. Both causal corrections are included.
Release preparation independently reran 54 focused and 314 complete tests with
zero failures/skips/warnings; git diff --check passed. See TEST_RESULTS.md.

Primary main was verified at f4146432e662c37028e411e33d4496e3021cd51f;
secondary main at 907c8f06bb6d3b3f1d1dce82214c26cfa1a33567. Both baseline trees
were fc3521fab33b4ed38892f024c4f12ffe1e911438. Neither remote had advanced.
The release preserves separate parent histories and publishes identical trees.
Final remote commit IDs and tree verification are recorded in the publication
completion report after branch updates; this text does not claim an unexecuted push.

Only release-status documentation changed during publication preparation. No saved
checksum from the separate review was supplied; exact identity to that review
cannot independently be attested. Current source/tests were inspected and rerun.
No unrelated implementation changes were identified. Synthetic source/test hashes:
- execution_records.py: 2cbee4bc506d4cdd176fcad34986a88428a099896c8112ebdf034792de9a7691
- execution_engine.py: a3ced383435d2f7346a383a34dd900ca95a084349f9031358fab897366bc41af
- tests/test_execution.py: b4f4882456f801c1c5f62317a7ac5c2f608c73755c4f5111b659052b0ec54ab0

Operational prerequisites remain blocked: real providers/calendar/broker evidence,
production dependency adapters, settlement, durable ledger and reconciliation.
Partial execution and in-place reconciliation/resumption remain unsupported.
Safety policy/manual placement are unchanged; the real manifest remains UNSEALED.
Prompt 7 requires separate authorization. Historical review records below are
superseded only as to closure/publication status.

---

# Historical Prompt 6 local implementation and correction handoff

2026-11-14 correction: read-only review found a protective fill accepted before
its trigger and an intent resolved before observation. Trigger occurrence/evidence
are now retained; direct sell guards and the expanded late-mutation guard quarantine
both reproductions. TRIGGER, EXIT_INTENT and unresolved BAR transitions participate.
Original facts remain in audit; no impossible account effects are applied. Equal
timestamp semantics are documented in EXECUTION_LAYER.md. Re-review is required.
Baseline and prior local work preserved; no commit/push or Prompt 7.
Correction verification: 54 focused and 314 complete-suite tests passed, zero
failures/skips and no warnings emitted; git diff --check passed. Both reproductions
are rejected without account effects. Next: independent read-only re-review of
trigger evidence, late mutation quarantine, equal-time ordering and intent resolution.
The remote verification and 48/308 counts below describe the original implementation,
not this correction's verification. See the latest TEST_RESULTS.md entry for current
local results. Remotes were not reverified during this correction.

Verified primary main/local baseline: f4146432e662c37028e411e33d4496e3021cd51f.
Verified secondary main: 907c8f06bb6d3b3f1d1dce82214c26cfa1a33567.
Both remote trees: fc3521fab33b4ed38892f024c4f12ffe1e911438. Working tree was clean.
Prompt 5 is approved, closed and published, including exact tick-floor correction.
Baseline reproduced: 260 tests passed, 0 failed/skipped in 70.614 seconds.

Prompt 6 user authorization is local implementation/tests/docs only. New files:
execution_records.py (immutable synthetic contracts/dependency protocol),
execution_engine.py (shared account, reservation, receipt replay and sole exit path),
tests/test_execution.py and EXECUTION_LAYER.md. README.md, TEST_RESULTS.md and this
handoff updated. No new dependencies; Python 3.12+ standard library.

Read EXECUTION_LAYER.md first, then records, engine, tests and Prompt 2/3/5 contracts.
Run `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_execution.py -q`,
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`, and `git diff --check`.
Actual checks are recorded in TEST_RESULTS.md. All fixtures are synthetic.
Final verification: 48 focused tests and 308 complete-suite tests passed, zero
failures/skips/warnings; git diff --check passed. Both remotes remain at the above
Prompt 5 commits. Self-review corrected the intraday opening-evidence gap and its
temporary validation-wrapper regression; details and intermediate failures are logged.

Review focus: entry D+2 and missed opens; source availability; risk/cash dependency
binding; atomic multi-instrument reservations; no implicit protection; trigger/fill
separation; stop-limit nonexecution; late notifications; idempotence and competing
exits. Daily-OHLC commands deliberately remain unresolved, never account fills.
Partial execution, cancellation/replacement, settlement credits, in-place ambiguity
clearance and drawdown resumption are unsupported. Existing exits remain available.
Production risk sizing/fees/equity/drawdown/ledger belong to Prompt 7, not this engine.
Production data/calendar/broker/evidence integration and performance remain UNVERIFIED.

Fixed policies, prior source, configuration, real UNSEALED manifest and legacy files
are unchanged. No outcomes/holdout access or broker connection. No commit or push.
Next action: independent read-only Prompt 6 review, then user approval. Prompt 6 is
not closed and Prompt 7 has not begun. Historical handoffs below are superseded.

---

# Historical Prompt 5 approved closure and publication — 2026-11-12

The user reports an independent re-review GO and explicitly approves Prompt 5
closure and publication to both main branches. The exact tick-floor correction
is included. Preserve separate repository histories with identical release trees;
no force-push. Prompt 6 requires separate authorization and has not begun.
Real integration remains UNVERIFIED, operational readiness blocked and the manifest
UNSEALED. The release report records resulting remote SHAs after verification.
Earlier review-status sections below are historical and superseded by this approval.

# Prompt 5 focused correction — independent re-review required

Continued on local main 416f87ab74283302e2c27cc9f9c5ea1fa194ad89;
preserved the six existing uncommitted Prompt 5 files. Independent review issued
NO-GO for rounded tick-floor arithmetic (MEDIUM). Replaced quotient flooring and
tick-multiple reconstruction with exact integer arithmetic and Decimal constructors.
Added direct boundary/context/invariant tests and a full replay regression proving
109.(60 nines) gives ceiling 109.95, rejects 110, and preserves frozen levels.
No config, safety policy, earlier-phase source or legacy files changed. No holdout
access, commit, push or Prompt 6. Correction checks: 38 focused / 260 total passed, zero failures/skips/warnings;
git diff --check passed. Read TEST_RESULTS.md for exact commands.
Next action: independent read-only review of the correction and existing package;
prior implementation PASS is not closure approval.

---

# Current handoff — Prompt 5 local review candidate

Primary main baseline: 416f87ab74283302e2c27cc9f9c5ea1fa194ad89.
Secondary main: b61ea6de48373b6fb49788c8aaf17e875af4ca54.
Both remotely verified before implementation at identical tree
1ca1e3e3bdda1a38726f03ceba49c0a200afe689. Local main was clean.
Prompt 4 is approved, closed and published. Baseline rerun: 222 passed,
0 failed, 0 skipped in 38.675 seconds, no warnings emitted.

User authorized Prompt 5 local implementation only on 2026-11-12. Read
STRATEGY_LAYER.md, strategy.py and tests/test_strategy.py first, followed by
REGIME_LAYER.md, DATA_LAYER.md and CONTRACTS.md. No additional dependencies.
This phase implements daily EMA9/21 weekly event selection, daily retirement,
Candidate B monthly daily-EMA200 evidence, frozen proposal levels, D+2 necessary
conditions, persistent ordinary exit intents and auditable deterministic replay.
Regime evidence is checked against Prompt 4 replay; all operational gates remain
blocked. No ranking, sizing, fees, execution simulator or broker integration.
Known effective actions block raw strategy histories; adjusted views unsupported.
Real data, calendar, ticks, universe and benchmark authenticity remain UNVERIFIED.
Research manifest remains UNSEALED. No performance research or holdout access.

Run the focused and full unittest commands in STRATEGY_LAYER.md; actual final
results are in TEST_RESULTS.md: 36 focused / 258 full passed, zero failed/skipped,
no warnings; git diff --check passed. Independent reviewer should challenge selection
identity/lifecycle, late missing-data recovery and revisions, monthly cutoff basis,
exit resolution, frozen levels and supplied regime evidence authenticity boundaries.
All changes remain local, uncommitted and unpushed. Next authorized action is
independent read-only Prompt 5 review. Prompt 6 requires separate user approval.
Historical sections below describe earlier phases and do not override this status.

---

# Historical Prompt 4 closure/publication handoff

# Current handoff — Prompt 4 approved closure

Primary main/local baseline: f53204c75dc2b6f1274eb9196a28d4f9211f95f2.
Secondary main: 8ec7a0d785a11263b88818423ac1af4488f5ca6a.
Both verified at tree e60912f5cefd8b3e2d6ebb57e86661960d14e40a before editing.
No repository had advanced; the primary checkout was clean. Existing 177 tests
passed before implementation. No archive or legacy implementation was used.

Read REGIME_LAYER.md, regime_detector.py and tests/test_regime_detector.py first,
then TEST_RESULTS.md. Python 3.12+ standard library, no installation required.
Run `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q` and
`git diff --check` from the repository root.

Completed locally: required daily regime indicators, raw synthetic index binding,
causal vintage replay, explicit warmup/zero handling, independent immediate veto,
two-session confirmation and immutable results with initialization/evidence hashes.
Real index identity/provider/calendar integration remains UNVERIFIED. Research
manifest remains UNSEALED; live readiness remains blocked. Prompt 2/3 code and
configurations are unchanged. No indicators for trade signals or strategy evaluation.

Reviewer focus: indicator indexing and seeds; non-overlapping returns; prior-only
ATR reference; inclusive spike convention; unknown/reset behavior; same-session
retries; revised-history rejection; confirmation chain and configuration isolation.
All semantics and remaining limitations are documented in REGIME_LAYER.md.

Independent Prompt 4 review reproduced 220 passing tests but found two HIGH defects.
The local corrections use exact rational close ratios to recognize geometric
prices as zero volatility and pairwise return differences to preserve genuine
small variance. UNKNOWN or incompatible-history revision now clears current
confirmation; diagnostic_previous separately records the prior label. Eligibility
requires two fresh consecutive valid completed sessions after recovery.
Two new end-to-end regressions cover both defects and ordinary UNKNOWN recovery.
Corrected full verification: 222 tests passed, 0 failed / 0 skipped; see
TEST_RESULTS.md for actual commands and timings. A subsequent independent read-only review ran 45 focused and 222 complete tests,
0 failed / 0 skipped, verified the two corrections with independent probes, and
recommended GO. The user approved Prompt 4 closure on 2026-11-11. Real integration
and production throughput remain unverified.

The user authorized publication of the approved Prompt 4 package to both main
branches on 2026-11-11. Publication preserves each repository’s existing history
and identical release trees; no force-push is permitted. The release report records
the resulting commit SHAs after remote verification. Prompt 5 has not begun and
requires separate authorization. Operational prerequisites above remain blocked.

---

# Historical Prompt 3 release handoff

# Current handoff — Prompt 3 approved release

Primary repository: chinmaymr37/Trading-bot, branch main.
Implementation baseline commit: 8af831aa8e0da840671fa9e1dbb9975953a1cec7.
The primary remote main was verified at this commit before implementation.
Prompt 3 closure and publication to both repositories are explicitly approved.
Publication baseline: primary 8af831aa8e0da840671fa9e1dbb9975953a1cec7;
secondary 6961d9a985e53ce69f5200a52b780a8174c7ffb8. Their trees matched.
Publish identical file trees while preserving each repository history. Commit IDs
may differ; primary remains authoritative. Consult remote refs for release SHAs.

Read DATA_LAYER.md, SYNTHETIC_DATA_REPORT.json and TEST_RESULTS.md first, then
data_records.py, data_validator.py, data_fetcher.py, data_cache.py and
tests/test_data_layer.py. No dependency installation: Python 3.12+ standard library.

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_data_layer.py -q
git diff --check
```

Completed: immutable revision-aware synthetic daily data, explicit calendar vintages,
validation/rejection reporting, completed raw weekly/monthly aggregation, split-only
nontradable views, dated identity/universe records, content-addressed cache and
snapshot metadata. All 108 Prompt 2 tests and 69 data-layer tests pass (177 total).
No performance research, strategy algorithms, holdout reads or operational ingestion.
Real manifest remains UNSEALED. Prompt 2 code/configuration/safety policies unchanged.

Outstanding: approved real provider and sourced NSE calendar; verified point-in-time
action-feed completeness and historical universe; production evidence/authentication;
cache durability/access controls and isolation; current approval/revocation feeds.
Synthetic metadata is never evidence of unbiased historical validation.

Independent reviewer should challenge period completeness, as-of revision selection,
calendar vintage selection, unknown/late action evidence, identity availability,
canonical cache hashing and the explicit research authorization cutoff. Review the
limitations in DATA_LAYER.md before authorizing any actual data integration.

Focused review follow-up: both confirmed findings corrected locally. Date-only
split effectivity is explicitly midnight Asia/Kolkata, inclusive; AdjustedView v2
records the decision/effectivity basis and has a cutoff reuse guard. Daily queries
reject incompatible selected series while retaining diagnostic records.
Read tests/test_prompt3_corrections.py (11 passing regressions) and the focused
correction section in DATA_LAYER.md. Synthetic fixture/report hash is unchanged.

The user explicitly approved Prompt 3 closure after independent review reporting
177 passing tests and additional split-boundary and mixed-series probes. A local
verification on 2026-11-10 again ran 177 tests successfully; `git diff --check`
passed. This approval supersedes the earlier review-candidate status above.

Publication authorization: on 2026-11-10 the user instructed, "Now push the
project till prompt 3 to both the github accounts". Release preparation updates
documentation only. Publication must verify both remote trees after branch updates.
Next development phase: Prompt 4, after publication and receipt of its exact scope.
Prompt 4 implementation has not begun. Stop for independent review after that phase.

---

# Historical Prompt 2 handoff (superseded phase-status text below)

# Prompt 2 — approved closure

Primary: chinmaymr37/Trading-bot, main.
Baseline: 57dd136a596f7850f316f82e0d892c22d4c53406.
Both remote main branches were verified at this baseline before publication.
The user approved Prompt 2 closure following independent review and authorized
publication to the primary repository, then the identical commit/history to
echandrabayyapureddy-afk/Trading-bot main, without force or overwriting divergence.
Consult the publication report and Git history for the final verified remote SHA.

Read README.md, APPROVAL_PROVENANCE.md, CONTRACTS.md and TEST_RESULTS.md first.
Then review config.py, config_contracts.py and tests/test_contracts.py alongside
existing tests/test_config.py. Generated schemas/examples/catalog are updated.
Python 3.12+, standard library only; no dependency installation required.

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -v
git diff --check
```

108 passed / 0 failed / 0 skipped in the final run. No historical/live data used.

F1: corrected dual-risk input/formula validation, protection coverage and unknowns.
F2: immutable linked event records; late notifications preserve actual occurrence;
anomalies retained as reconciliation issues. No persistence/order processor.
F3: evidence-backed profile contracts, hash/approval/purpose/validity checks and
configuration pins. Authenticating evidence remains external.
F4: operational entry points deny all readiness while trust is unprovisioned;
non-authorizing signature tests cannot enable operations. No bypass flag exists.
F5: stale documentation corrected; schema 3.0 explicitly rejects old approvals.
F6: precise experimental D/D+1/D+2 delay documented; operational approval remains
false pending broker timing evidence and explicit operational workflow decision.

Unresolved operational prerequisites: real account/data/provider/calendar/universe;
verified broker/fees/slippage/adverse allowance profiles; mark validity and expense
basis; authentic protection/reconciliation; trusted operational credentials and
runtime deployment isolation. Keep blocked; do not invent data or approvals.

Holdout manifest remains UNSEALED. No outcome research, tuning, holdout reads,
legacy edits or broker orders. Portfolio sizing/capacity/ledger engines are not
implemented. Fixed policy and Candidate A/B timing/EMA semantics are preserved.

Old artifacts/*.zip and *.bundle intentionally remain historical, not corrected
releases. Do not use them in place of current working files.

Prompt 2 is closed by user approval following the reported independent 108-test
review. Release verification reran all 108 tests successfully. Recommendation: GO
for Prompt 2 closure only; operational trading remains blocked. Prompt 3 requires
separate approval and has not begun. Before future development, verify checkout
and both remote SHAs against the publication report; do not use historical archives.


Focused review follow-up: all three additional findings corrected locally.
- Marks <= trigger now block position and combined new-entry checks without mutation.
- Broker version and duplicated typed execution inputs bind explicitly to config.
- Historical applicability is distinct from evidence/approval cutoff and approval
  expiry/revocation. Retrospective execution assumptions are explicitly labelled.
Read CONTRACTS.md temporal semantics before calling research authorization.
New regression module: tests/test_review_regressions.py (19 passing tests).
Full suite: 108 passed, 0 failed, 0 skipped. Schema 3.0 / config 0.3.0.
The closure authorization supersedes the earlier local-only publication restriction.
No source changes were made during publication preparation; only closure, approval
provenance and test-result documentation was updated. There is no retained review
hash manifest, so exact byte identity to the independent review cannot be attested.
Current code was inspected and its 108-test result reproduced; no unrelated changes
were identified. Prompt 3 remains behind a separate approval gate.
