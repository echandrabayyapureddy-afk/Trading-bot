# Offline benchmark-to-strategy F1–F3 corrections · independent re-review pending

Incoming 553 tests plus four new synthetic tests. Focused suites in order below
passed 19, 38, 34, 15, 18, 45 and 55 tests. Full suite passed 557 in 747.882s.
Zero failures, errors, skips or reported warnings in the corrected suites.

```sh
export PYTHONDONTWRITEBYTECODE=1
for suite in index_strategy strategy suitability index_benchmark upstox_adapter regime_detector execution; do
  python -W error -m unittest discover -s tests -p "test_${suite}.py" -q
done
python -W error -m unittest discover -s tests -q
python -W error development_readiness.py
git diff --check
git diff --cached --check
sha256sum -c INDEX_STRATEGY_REVIEW.sha256
```

Check untracked files separately against /dev/null with git diff --no-index
--check. Real research BLOCKED, manifest UNSEALED, no pinned profiles.

- F1. With the original plan and no optional pin, changing November 16 OHLC
  to 49/50/48/49 previously created an exit and allowed its resolution. Now
  both calls return REJECTED before stock history. Rebinding the stock restores
  exit handling even without a benchmark.
- F2. A November 17 listing or action previously ranked ten shares at the
  opening. Now visibility at or before 09:00 IST blocks ranking with quantity
  zero. One microsecond later preserves the control. Both A and B were tested
  over three effective dates, two evidence types and three visibility times.
- F3. In an isolated process remove only the plan digest comparison from
  suitability._verify_index. All 15 incoming tests survived. The new
  test_only_request_plan_digest_changed failed as intended because the altered
  request ranked once. Restoring the guard passed. Mutation runs are separate
  from the corrected suite totals.

## Historical incoming results

# Offline benchmark-to-strategy integration · local review candidate

Baseline 538 plus 15 new synthetic tests. Full suite 553 passed in 126.294s.
Focused counts in order below were 15, 38, 34, 15, 18, 45 and 55. Included
in the full suite. Zero failures, errors, skips or reported warnings in final
runs. Standard library only. No supplier, real data, holdout or broker tests.

```sh
set -eo pipefail
for suite in index_strategy strategy suitability index_benchmark upstox_adapter regime_detector execution; do
  PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -p "test_${suite}.py" -q 2>&1 | cut -c1-260
done
PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -q 2>&1 | cut -c1-260
PYTHONDONTWRITEBYTECODE=1 python -W error development_readiness.py
git diff --check
git diff --cached --check
sha256sum -c INDEX_STRATEGY_REVIEW.sha256
```

Also check new files with git diff --no-index --check against /dev/null.
A difference exit code of 1 with empty output is expected for new files.

Additional synthetic controls reproduced the same pinned B report twice.
Changing either archive pin and rebinding the request produced NO TRADE.
Disabling only suitability._verify_index in process let a rehashed fabricated
lineage reach ranking. Restoring the check returned NO TRADE. Deliberate
mutations are outside the suite totals. Real research remains BLOCKED.

# Offline NIFTY 50 benchmark integration | local candidate

Published baseline 523. New synthetic tests 15. Complete run 538 passed in
118.444s. No failures, errors, skips or warnings reported. In command order
the other focused suites passed 18, 58, 45, 38, 55, 66, 34, 13, 50, 39 and 19.
All are included in the total. No real API, data, research or holdout tests.

```sh
PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -p test_index_benchmark.py -q
for suite in upstox_adapter data_layer regime_detector strategy execution accounting_risk suitability restricted_development config contracts review_regressions; do
  PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -p "test_${suite}.py" -q
done
PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -q
PYTHONDONTWRITEBYTECODE=1 python -W error development_readiness.py
git diff --check
sha256sum -c INDEX_BENCHMARK_REVIEW.sha256
```

The readiness inventory still reports BLOCKED and UNSEALED. Verify untracked
files separately with git diff --no-index --check against /dev/null. Older
reviews below refer to their respective historical trees.

# Offline Upstox corrections F1-F3 | local re-review candidate

Synthetic only. Focused results in command order were 18, 58, 45, 13, 50,
39 and 19 passed. Full suite 523 passed in 107.367s. No failures, errors,
skips or reported warnings. Five tests added since the 518-test candidate.
Separate in-memory checks temporarily removed the source rejection, rejected
blank bodies eagerly and allowed nonfinite constants. Each change caused its
corresponding regression to fail or error as expected.

```sh
PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -p test_upstox_adapter.py -q
for suite in data_layer regime_detector restricted_development config contracts review_regressions; do
  PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -p "test_${suite}.py" -q
done
PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -q
git diff --check
sha256sum -c UPSTOX_REVIEW.sha256
```

Historical results below predate the corrections.

# Offline Upstox candidate (local, pending independent review)

Python 3.12.16, synthetic fixtures only. Full baseline 505 passed before code changes.
After implementation, the commands below passed 13, 58, 13 and 518 tests respectively.
Zero failures, errors, skips or reported warnings. Focused counts overlap the full suite.
An additional synthetic Feb 3 segmented-session probe rejected 10:00 IST release
and accepted the 12:00 IST final close. No authenticated API checks.

```sh
PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -p test_upstox_adapter.py -q
PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -p test_data_layer.py -q
PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -p test_restricted_development.py -q
PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -q
git diff --check
```

# Development-data readiness preparation · closure verification

The independent review recommended GO for preparation. Before closure edits,
the release check matched the reviewed hashes of the implementation, tests,
readiness report and handoff. The implementation and tests stayed byte-identical.

| Release command | Result |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -p test_development_readiness.py -q` | 7 passed in 0.181 s |
| `PYTHONDONTWRITEBYTECODE=1 python -W error -m unittest discover -s tests -q` | 492 passed in 254.520 s |
| `PYTHONDONTWRITEBYTECODE=1 python development_readiness.py` | Real research BLOCKED, manifest UNSEALED, zero pinned profiles |
| `git diff --check` and staged whitespace check including new files | Passed |

Both test runs had zero failures, errors, skips or emitted warnings. The seven
focused tests are included in the full count. Prompt 12’s one-time final holdout
evaluation remains pending.

# Prompt 11 closure verification

The independent re-review recommended GO, and the owner approved closure and
publication. The release check verified candidate diff SHA-256
`4118b3666d0c8543618a796f49b31746ea4ced794b630a3d1181e1a6e823c727`
before documentation edits. Reviewed Python files stayed byte-identical.

| Release command | Passed | Seconds |
|---|---:|---:|
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_execution.py -q` | 55 | 22.223 |
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_research_pipeline.py -q` | 50 | 17.602 |
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_suitability.py -q` | 34 | 26.083 |
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_walk_forward.py -q` | 20 | 139.139 |
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q` | 485 | 258.975 |

All five offline runs exited successfully with zero failures, errors, skips or
emitted warnings. The focused tests are included in the full count.
Git whitespace checks passed. Only the README, handoff and test record received
closure edits. Earlier results below refer to their respective release trees.

# Prompt 10 closure verification · 2026-11-22

The independent reviewer recommended GO and the owner approved closure and
publication. The release check matched the review manifest and all nine
candidate hashes before the three closure-only documentation edits.

| Release command | Result |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_walk_forward.py -q` | 20 passed in 124.823 s |
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q` | 476 passed in 230.523 s |

Both runs exited successfully with zero failures, errors, skips or emitted
warnings. The release checks included Git whitespace validation and a scan
of all seven new files. The stored synthetic report matched the reviewed
canonical digest below. P10_REVIEW_MANIFEST.json records the review candidate.
Only README.md, PROJECT_HANDOFF.md and this test record differ from its hashes.

# Historical Prompt 10 implementation verification

All runs used offline synthetic fixtures. Each unittest run below had zero failures,
errors and skips. No warnings were emitted.

| Check | Command | Result |
|---|---|---|
| Clean Prompt 9 baseline | `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q` | 456 passed in 181.096s |
| Final Prompt 10 candidate | `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_walk_forward.py -q` | 20 passed in 190.850s |
| Complete local candidate | `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q` | 476 passed in 363.714s |

A fresh replay of the paired fixture reproduced the complete stored JSON data and
13 expected audit receipts. The canonical report digest is
`f2ffa9660e7c30d0ebb54c3e4b42cda9d05d243d056b44c354f89d4814ff9fbd`.
The final checks include `git diff --check` and an explicit whitespace scan of
all untracked files. Source, fixture, report, tests and documentation are pinned
in P10_REVIEW_MANIFEST.json. Separate independent review is pending.

# Prompt 9 closure release verification — 2026-11-19

All eight candidate hashes matched the independent review manifest before closure
documentation edits. Release verification used only offline synthetic fixtures.

| Command | Result |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_research_pipeline.py -q` | 43 passed in 15.827s |
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q` | 456 passed in 173.943s |

Both commands exited successfully with zero failures, errors, skips or emitted
warnings. Whitespace checks covered tracked and newly added files. The original
P9_REVIEW_MANIFEST.json retains all eight pre-closure hashes.

# Prompt 9 second correction verification — 2026-11-19

The pre-fix probes reproduced a false PASS at the conflicting event receipt
cutoff and false PASS results for both correctly rehashed suitability mismatches.
During development a local variable shadowed the command helper. The initial
focused and complete runs each reported 12 failures and 18 errors. That error
was corrected before the following final synthetic runs.

| Command | Final result |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_research_pipeline.py -q` | 43 passed in 17.023s |
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q` | 456 passed in 179.116s |
| `git diff --check` | Passed |

Zero final failures, errors, skips or emitted warnings. Untracked files passed
separate whitespace checks. The eight incoming hashes matched before editing.

# Prompt 9 correction verification — 2026-11-18

Both original false PASS results were reproduced before editing the implementation.
The two targeted red tests reported 13 failing assertions/subtests. The new replay
test supplies altered JSON with a freshly computed SHA-256, retains the raw terminal
receipt and checks the reconstructed state before and after reopening the database.

Final synthetic runs on baseline 85c5df8f0f975bbf888357cd2663c4dc5b60880e:

| Command | Result |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_research_pipeline.py -q` | 41 passed in 6.705s |
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q` | 454 passed in 75.135s |
| `git diff --check` | Passed |

Both final suites had zero failures, errors, skips or emitted warnings. New untracked
files were checked separately for whitespace. All eight initial candidate hashes
matched before correction. The regenerated P9 manifest binds the corrected package.

# Prompt 9 local verification — 2026-11-17

Published Prompt 8 baseline reproduced in the separate clean primary-based checkout:
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_suitability.py -q`
  33 passed, 0 failed, 0 skipped, 15.916s.
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
  413 passed, 0 failed, 0 skipped, 74.570s.

Final Prompt 9 checks:
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_research_pipeline.py -q`
  36 passed, 0 failed, 0 skipped, 6.781s.
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
  449 passed, 0 failed, 0 skipped, 76.126s.
- `git diff --check`: passed. New untracked files separately whitespace-checked.
No errors or warnings emitted in these runs. Synthetic data only, no historical
performance, holdout or live-provider testing. No third-party dependencies added.

Earlier development runs: 29 tests passed (3.069s), 35 passed (6.148s), 35 passed
(6.265s), full 448 passed (75.018s). No failing test run occurred. Final inspection
identified that a future conflicting outcome ID could invalidate an earlier view;
conflict validation was limited to visible receipts and a regression added. The final
36/449 runs above include that change; earlier runs are not presented as final checks.

Source inspection includes all new modules/tests and documentation, plus a static-only
legacy audit recorded in RESEARCH_LAYER.md. Previous source/tests, fixed configuration,
real UNSEALED manifest and P7/P8 historical review manifests are byte-unchanged.
Production sandboxing, external provenance/authentication, adversarial concurrency,
real data/provider research authorization and operational integrations remain unverified.
Next: separate independent read-only review, not automatic closure/publication.

---

# Prompt 8 closure release verification — 2026-11-16

The user approved closure after separate independent GO review. All seven reviewed
P8_REVIEW_MANIFEST.json hashes matched before release preparation. Source/tests are
unchanged; closure documentation changes are explicitly authorized. The manifest
remains the historical pre-release review snapshot, not a hash of updated release docs.

Actual release commands:
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_suitability.py -q`
  33 passed, 0 failed, 0 skipped in 18.515s.
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
  413 passed, 0 failed, 0 skipped in 76.763s.
- `git diff --check`: passed, repeated after documentation edits.
- `git diff --cached --check`: release staging whitespace check.
No test warnings or errors emitted. All test data synthetic. No source/test changes
were needed, and no failing test run occurred during this release preparation.
No holdout, performance research or broker access. Operational/submission gates
remain blocked. Final remote publication SHAs are in the release completion report.
Earlier results and local-only status below are historical.

---

# Prompt 8 local verification — 2026-11-16

Baseline suite before edits:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
380 passed, 0 failed, 0 skipped, 56.395s. No warnings emitted.

Final focused command:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_suitability.py -q`
33 passed, 0 failed, 0 skipped, 13.210s. No warnings emitted.
Final complete command:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
413 passed, 0 failed, 0 skipped, 70.358s. No warnings emitted.
`git diff --check`: passed. New untracked files separately checked for trailing whitespace.

Development runs were not all green: initial 20-test runs had 18 constructor errors,
then 18 blank-ID validation errors, then 10 heterogeneous-tuple validation errors.
These were corrected in the new layer without changing shared validation. Subsequent
20-test (5.681s), 29-test (10.738s), and final 33-test runs passed. All runs synthetic.

All six Prompt 7 reviewed hashes remain unchanged. P8_REVIEW_MANIFEST.json binds
this new local review package; the old REVIEW_MANIFEST.json is preserved historically.
No publication, holdout research or operational approval is claimed. Production
integration/identity authentication/concurrency security remain unverified.

---

# Prompt 7 closure release verification — 2026-11-16

Actual release commands and results:
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_accounting_risk.py -q`
  66 passed, 0 failed, 0 skipped in 4.087s.
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
  380 passed, 0 failed, 0 skipped in 60.707s.
- `git diff --check`: passed; repeated after closure documentation updates.
No warnings emitted. Six reviewed source/test SHA-256 hashes match REVIEW_MANIFEST.json.
Only synthetic tests were run; no holdout or performance research was accessed.
The user approved closure after separate independent GO review. Earlier results
and pre-approval status below are historical; publication verification is recorded
in the release completion report.

---

# Prompt 7 purchase-conservation correction verification — 2026-11-16

Verified local main baseline ffb38ef4c11987fe508113443e58747c1db6ea5e and all six
pre-edit review hashes. Both confirmed purchase defects corrected with atomic
precondition checks; prior fee/refund and side-aware fee corrections preserved.

Actual final commands:
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_accounting_risk.py -q`
  66 passed, 0 failed, 0 skipped in 4.274s.
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
  380 passed, 0 failed, 0 skipped in 57.104s.
- `git diff --check`: passed; new source/test no-index whitespace checks passed.
No test warnings emitted. All inputs synthetic. No failing test run in this correction.

Six new tests cover zero consideration, underfunded commitments, exact/just-over
cash boundaries, small positive prices, own reservation exclusion, duplicates,
conflicting receipts and SQLite restart. Invalid purchases preserve pre-transition
cash/payables/reservations/holdings/receivables/P&L/flows/buying power. Their original
records remain durable; anomalies make current equity unavailable for readiness.
Valid boundary example: cash 100, own reserve 60, other reserve 40, payable 30,
purchase 30 -> cash 70, payable 30, other reserve 40, buying power 0, equity 70
at cost mark. Purchase 30 plus 1e-28 is rejected with no account effects.

Updated files in this correction: ledger.py, tests/test_accounting_risk.py,
ACCOUNTING_RISK_LAYER.md, PROJECT_HANDOFF.md, TEST_RESULTS.md, REVIEW_MANIFEST.json.
Regenerated hashes for all six source/test files verified. Protected configuration,
safety policy, strategy and Prompt 6 execution sources unchanged. No legacy/holdout
access, performance research, commit, push or Prompt 8. Independent re-review next.

---

# Prompt 7 F1/F2 correction verification — 2026-11-15

Verified baseline main ffb38ef4c11987fe508113443e58747c1db6ea5e and all six
pre-correction REVIEW_MANIFEST.json source/test hashes. Both reported defects
reproduced before editing. F1 gave cash 90/payables 15/buying power 75 with no
anomaly; ADJUST +5 gave cash 95/payables 15/equity 80. F2 gave BUY fee +5 then
opposite-side SELL fee -5. These were confirmed defects, not hypothetical risks.

Final focused command:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_accounting_risk.py -q`
60 passed, 0 failed, 0 skipped in 8.313s. No warnings emitted.

Final complete command:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
374 passed, 0 failed, 0 skipped in 102.253s. No warnings emitted.

`git diff --check`: passed. Additional no-index checks cover the untracked source
and test files. Regenerated review hashes matched all six source/test files.
Intermediate correction run: 57 focused passed in 8.174s before three further
boundary tests. No failing correction-suite run occurred.

Added 15 tests (including a 12-case payment/actual-charge matrix): unpaid/part-paid/
fully-paid corrections; unrelated liabilities; refund receipt/duplicates/conflicts;
ambiguous payments; restart; BUY/SELL scoped updates; side-specific rates;
dependent tax/rounding; explicit negative corrections; scope/profile isolation;
prior-accrual forgery; and preserved adapter cross-order rejection.
Fixed reproduction: cash 90, payable 20, nonspendable refund 5, buying power 70,
equity 75, realized P&L -25. Explicit REFUND produces cash 95, payable 20,
buying power 75, equity 75 and unchanged P&L -25. Opposite-side bound quote
increment is zero. Ambiguous old charged tuples now reject rather than infer sides.

All tests synthetic. Configuration/safety/Prompt 6 execution source unchanged.
No production integration, holdout/outcome research, commit, push or Prompt 8.
Prompt 7 remains open for separate independent read-only re-review.

---

# Prompt 7 local verification — 2026-11-15

Baseline before editing:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
314 passed, 0 failed, 0 skipped in 86.460s; no warnings emitted.

Final focused command:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_accounting_risk.py -q`
45 passed, 0 failed, 0 skipped in 4.827s; no warnings emitted.

Final complete command:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
359 passed, 0 failed, 0 skipped in 118.101s; no warnings emitted.
`git diff --check`: passed. New source/test no-index whitespace checks passed.
REVIEW_MANIFEST.json hashes independently recalculated and matched all six files.

Development results, not final claims:
- Initial focused run: 36 tests, 13 passed, 23 errors, 0 failures/skips in 3.368s.
  Strict shared config validation rejected blank optional journal identifiers;
  changed those fields to explicit None. Missing exit positions now raise ConfigError
  instead of StopIteration. No published Prompt 6 source was changed.
- After fixes: 36 passed in 4.359s, then 44 passed in 6.216s.
- Following risk coverage checks: 44 passed in 5.180s; 358 complete tests passed in
  112.089s. Final self-review then included cash adjustments in realized P&L and
  added durable clearance coverage; final counts above supersede these runs.

All inputs synthetic. Tests exercise fees/scopes/rounding, journal conservation,
restart/rollback/corruption, duplicates/conflicts, settlement/calendar evidence,
marks/P&L, exact risk boundaries, unitization/clearance and computed execution
integration. No broker, real rates, performance research or holdout observations.
Unverified production features and unsupported execution integration are documented
in ACCOUNTING_RISK_LAYER.md; exhaustive event permutations, concurrency/load,
external authenticity and production database recovery were not tested.
Prior configuration, safety settings, execution, strategy and data sources have
no diff. No legacy imports or credential-pattern matches in new source/tests.
No commit/push. Separate independent review is the next gate; Prompt 8 not begun.

---

# Prompt 6 closure release verification — 2026-11-14

User approved closure after reporting separate independent GO. Release reruns:
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_execution.py -q`
  54 passed, 0 failed, 0 skipped in 26.010s.
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
  314 passed, 0 failed, 0 skipped in 99.572s.
- `git diff --check`: passed. No test warnings emitted.

Source/tests unchanged during release preparation; only closure documentation updated.
Protected earlier-phase files unchanged. Credential-pattern scan of release files
found no matches. No generated Python files, caches, datasets or legacy sources are
included in the seven-file release. Existing archives retain historical status.
Both remote baseline heads/trees verified unchanged; final publication SHAs and
remote tree verification are reported after publication. No outcome/holdout research.

---

# Prompt 6 causal correction verification — 2026-11-14

Baseline: `f4146432e662c37028e411e33d4496e3021cd51f`, local main.
Corrections retain trigger occurrence/evidence, enforce activation/trigger/fill
ordering and prevent intent resolution before observation. The late-state guard
also covers TRIGGER, EXIT_INTENT and unresolved BAR transitions. Original anomalous
facts are retained without account effects, requiring explicit reconciliation.

Focused command:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_execution.py -q`
Final result: 54 passed, 0 failed, 0 skipped in 22.828s; no warnings emitted.
Earlier correction run: 52 passed in 21.197s before two additional tests.

Complete command:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
Final result: 314 passed, 0 failed, 0 skipped in 100.089s; no warnings emitted.
`git diff --check` passed. Protected configuration/strategy/data/regime diff check
passed. No commit or push; remote heads were not reverified for this correction.
Intermediate result: 312 passed, 0 failed, 0 skipped in 102.119s, before the final
two tests were collected; no warnings emitted. A prior completion output was not
recoverable and is not counted as verified.

Direct and replay regressions cover both reported reproductions, chronological and
equal-time protective fills, already-observed intent resolution, receipt ordering,
late receipts, duplicate idempotence, preserved historical prefixes and account
conservation. Existing late-acknowledgement regressions remain in the full suite.
All fixtures are synthetic. No production integration, research or holdout access.
The original implementation results below are historical, not correction results.

---

# Prompt 6 local execution verification — 2026-11-13

Baseline on primary f4146432e662c37028e411e33d4496e3021cd51f:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
260 passed, 0 failed, 0 skipped in 70.614 seconds. No warnings emitted.

Focused command throughout development:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_execution.py -q`

- First run: 68 tests, 67 passed, 1 failed, 0 skipped in 47.033s. This accidentally
  collected 35 imported strategy tests; changed the fixture import to a module.
  The failure compared receipt-alias audit labels rather than conserved account
  state. The regression now checks cash, quantities, orders and accepted events.
- Subsequent focused runs: 42 passed (10.640s), 47 passed (13.953s),
  47 passed (11.890s), 47 passed (12.587s); zero failures/skips.
- Two intermediate complete suites: 307 passed in 85.300s and 86.482s,
  zero failures/skips. Later source changes required final reruns.
- Self-review added a missing opening-price check for intraday entries, including
  below-stop rebound blocking and separately evidenced trades after an above-limit
  open. Initial implementation of that guard built an invalid EVENT wrapper:
  48 tests, 23 passed, 7 failed, 18 errors, 0 skipped in 11.317s. Fixed validation
  to accept the separate observation without changing or fabricating a command.
- Final focused suite: 48 passed, 0 failed, 0 skipped in 17.775s.

Final complete command on the final source:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
308 passed, 0 failed, 0 skipped in 77.106s. No warnings emitted.
`git diff --check` passed. Protected-file `git diff --exit-code` passed.
Both remote heads were rechecked unchanged at the approved Prompt 5 commits.
Seven local files added/modified; no commit or push. Recommendation: GO for
independent review only, not Prompt 6 closure or Prompt 7 authorization.

No warnings emitted. All new scenarios use synthetic data and explicit synthetic
approval/cost/cash adapters; no market outcomes, real broker connections or holdout
access. Source code and test files are inspected; exact tick-floor, prior source,
configuration, parameter catalog and actual UNSEALED manifest remain unchanged.
Tests cover D+2 timing, gaps, slippage, explicit opening/intraday evidence, protection,
stop types, ordinary exits, quantity/cash conservation, conflicts, causal anomalies,
data revisions, source rejection, receipt replay and operational isolation.

Production dependencies, durable ledger, settlement, cancellation/replacement,
partial execution, in-place reconciliation/resumption and throughput are untested
and unsupported. See EXECUTION_LAYER.md. No commit/push or Prompt 7.

---

# Historical Prompt 5 publication verification — 2026-11-12

User reports independent re-review GO and approves closure/publication to both
repositories. Source and tests unchanged during publication preparation; only
closure/publication documentation updated. Release command:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
260 passed, 0 failed, 0 skipped in 88.495s. No warnings emitted.
`git diff --check` passed. No holdout/outcome research. Prompt 6 not begun.

# Prompt 5 exact tick-floor correction — 2026-11-12

Verified existing local main baseline 416f87ab74283302e2c27cc9f9c5ea1fa194ad89
and preserved the uncommitted Prompt 5 package. Independent MEDIUM finding confirmed:
close=Decimal('109.'+'9'*60), tick=0.05: old expression returned 110.00;
corrected exact arithmetic returned 109.95. Full replay regression verifies frozen
levels, signal eligibility and rejection of price 110. Direct tests cover below/on/
above boundaries, tick sizes, exact multiple/next-tick inequalities using Fraction,
and ambient precisions 2/28/50/100 with rounding traps and different rounding modes.

Actual commands:
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_strategy.py -q`
  38 passed, 0 failed, 0 skipped in 64.482s.
- `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
  260 passed, 0 failed, 0 skipped in 90.275s.
- `git diff --check`: passed.
No warnings emitted. Suites ran concurrently; all new fixtures synthetic.
Protected configuration and earlier-phase source diff checks passed unchanged.
Changed in this correction: strategy.py, tests/test_strategy.py, STRATEGY_LAYER.md,
TEST_RESULTS.md and PROJECT_HANDOFF.md. Existing README changes preserved.
No commit/push, research, holdout access or Prompt 6. Ready for independent re-review,
not closure. Production integration and extreme-size resource limits remain untested.

# Prompt 5 local verification — 2026-11-12

Baseline before edits:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
222 passed, 0 failed, 0 skipped in 38.675s.

Initial focused run (25 tests): 23 passed, 1 failed, 1 error, 0 skipped.
The test expected exact Decimal equality for a recurring EMA computation and
requested an older week outside the synthetic calendar coverage. Corrected the
expected-value assertion to a 1e-45 numerical error bound, and made incomplete
calendar coverage explicitly reject. No production threshold tolerance was added.
Intermediate focused run: 33 passed, 0 failed, 0 skipped in 47.732s.

Final focused command:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_strategy.py -q`
36 passed, 0 failed, 0 skipped in 79.538s. No warnings emitted.
Final complete command:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
258 passed, 0 failed, 0 skipped in 107.798s. No warnings emitted.
`git diff --check` passed. Six files added/modified; no commit or push.

Final focused and full suites ran concurrently, so elapsed times include contention.
All strategy fixtures are synthetic; no market outcomes or holdout data accessed.

Safety probe loaded config.example.json and research_manifest.json: UNSEALED,
manual approval/placement true, broker API false, all seven fixed safety limits
unchanged. readiness_issues still reports operational_trust_not_provisioned and
unverified account/data/broker/fee inputs. Protected configuration and Prompt 2–4
source files have no diff. A first manifest filename lookup used a nonexistent
research_manifest.template.json; the actual research_manifest.json was then located
and checked successfully. This was a path lookup error, not a test failure.

# Prompt 4 publication verification (2026-11-11)

User authorized publication to both repositories after independent review and
Prompt 4 closure. Full release check executed:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
Result: 222 passed, 0 failed, 0 skipped in 26.609 seconds; no warnings emitted.
`git diff --check` passed. Only publication documentation changed after review;
regime source and tests were preserved. Prompt 5 remains unauthorized.

# Prompt 4 closure review and approval (2026-11-11)

A separate independent read-only review executed the focused suite (45 passed,
0 failed, 0 skipped), full suite (222 passed, 0 failed, 0 skipped), and
`git diff --check` successfully. It independently confirmed exact-zero geometric
volatility, measurable small variance, and two fresh confirmations after revision
or ordinary UNKNOWN. In-memory restoration of each original defect caused the
corresponding new regression to fail. The reviewer recommended GO; the user
approved Prompt 4 closure. Publication was separately authorized by the user after closure.

# Prompt 4 review corrections — latest local verification (2026-11-11)

Independent review reported two HIGH defects after reproducing the original
220 passing tests: false nonzero variance on exact geometric prices and stale
confirmation after revised history. Corrections also define ordinary UNKNOWN
recovery as requiring two fresh consecutive valid completed sessions. Added two
end-to-end tests covering zero-volatility blocking, tiny genuine variation,
revision reset and ordinary UNKNOWN recovery.

Commands actually executed after correction from repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_regime_detector.py -q
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q
git diff --check
```

Focused suite on final code: 45 passed, 0 failed, 0 skipped (22.165 seconds).
Complete suite on final code: 222 passed, 0 failed, 0 skipped (21.705 seconds).
All fixtures are synthetic, and no outcome/holdout evaluation was performed.
Another independent review remains required.

# Prompt 4 — prior local verification (2026-11-11)

Verified primary baseline f53204c75dc2b6f1274eb9196a28d4f9211f95f2, secondary
8ec7a0d785a11263b88818423ac1af4488f5ca6a, common release tree
e60912f5cefd8b3e2d6ebb57e86661960d14e40a. Clean local main before editing.

Commands actually executed from repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_regime_detector.py -q
git diff --check
```

Baseline suite before edits: 177 passed / 0 failed / 0 skipped (3.139 seconds).
Final focused suite: 43 passed / 0 failed / 0 skipped (7.182 seconds).
Final complete suite: 220 passed / 0 failed / 0 skipped (9.645 seconds).
Final full suite includes all 177 prior tests unchanged. No warnings or failures
were emitted in these runs. Intermediate focused runs passed 32, 39 and 42 tests;
an intermediate complete run passed 219 before the explicit rejected-status guard
regression. No relevant offline tests were skipped. git diff --check and explicit
new-file trailing-whitespace checks passed.

Self-review added a previous-result hash for confirmation-chain auditing and an
explicit rejected-quality-status gate independent of rejection-message presence.
Tests cover formula seeds and indices, nonconstant Wilder ADX, directional ties,
zero ranges and denominators, volatility non-overlap, prior-only ATR baseline,
classification equality/conflicts/priority, unknown/reset and two-session state,
immediate veto before warmup/confirmation, duplicate calls/closures/special sessions,
missing/delayed/invalid/mixed-source data, revisions, prefix replay/future invariance,
identity/pin/history/config isolation, immutable output and operational blocking.
Adjusted input rejection is tested; adjusted regime histories are unsupported.

All new inputs are synthetic index fixtures, never real benchmark performance. No
legacy code was imported or executed. No holdout data or research outcomes were read.
Real provider/index/calendar authenticity, deployment isolation and large production
throughput were not tested or claimed. Independent review remains required.

Historical results follow.

# Prompt 3 publication verification — 2026-11-10

Command: `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q`
Result: 177 passed, 0 failed, 0 skipped in 2.487 seconds. No emitted warnings.
`git diff --check` passed. Synthetic tests only; no live/historical performance
or holdout data used. Release preparation changes documentation only.
Earlier records below retain their historical publication status.

# Prompt 3 closure handoff verification — 2026-11-10

After the user's explicit closure approval, the unchanged local code was checked
against primary main at 8af831aa8e0da840671fa9e1dbb9975953a1cec7.
`PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q` ran 177
tests in 1.588 seconds: 177 passed, 0 failed, 0 skipped. `git diff --check`
passed. This was synthetic fixture validation only, not a new independent review.
No historical/live data, strategy outcomes or holdout were accessed. The package
remains uncommitted and unpublished pending separate authorization.

# Prompt 3 focused corrections — earlier verification

Baseline: 8af831aa8e0da840671fa9e1dbb9975953a1cec7, existing local Prompt 3 package.
Both reviewer findings reproduced before editing using the synthetic fixture:
split close=51 with available_at=2024-01-30T16:00:00+05:30; mixed provider query
returned VALID with no reasons. After correction, the split has available_at
2024-02-01T00:00:00+05:30 and the mixed provider query returns REJECTED with
incompatible_series_provider. Mixed versions also reject.

Actual executed commands:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_prompt3_corrections.py -v
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q
git diff --check
```

Focused: 11 passed, 0 failed, 0 skipped (0.147 seconds).
Complete: 177 passed, 0 failed, 0 skipped (2.544 seconds).
The complete run includes the original 166 tests unchanged and 11 new regressions.
No test failures or warnings occurred in these correction runs. All inputs synthetic;
no real ingestion, performance research or holdout access. Whitespace check passed.
The unchanged synthetic report was reproduced and compared for exact equality.

Earlier results below are historical.

# Prompt 3 — earlier local verification

All data-layer tests use generated SYNTHETIC observations and calendars. No live
network, credentials, real market observations, holdout data or performance results.

Actual commands from repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_data_layer.py -q
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -v
git diff --check
```

Focused final run: 58 passed, 0 failed, 0 skipped (0.750 seconds).
Complete final run: 166 passed, 0 failed, 0 skipped (2.172 seconds).
This includes all 108 unchanged Prompt 2 tests. No emitted warnings or errors in
the final runs. Whitespace check passed. No relevant tests intentionally skipped.

First data-layer run: 48 tests, 47 passed and 1 failed. The independently written
monthly volume expectation incorrectly said 582. Rechecking its explicit date
list gives 576 (366 offset volume + 210 base volume); corrected the fixture
expectation, not the aggregation code. Subsequent data runs: 55 and 58 passed.
An intermediate complete run passed 163 tests before the final 3 regression tests.

Self-review added identity provenance/availability to derived outputs and made
volume summation exact and split arithmetic independent of ambient Decimal context.
Coverage includes invalid fields/types/nonfinite/OHLCV, duplicate/conflicting
revisions, holidays/special segmented sessions, missing bars, leap/month-crossing
periods, delayed availability, incomplete periods, identity/suspension, historical
universes, split/unsupported/late actions, cache corruption/hash determinism and
revision/calendar/future-append invariance. Import side effects and no-network
fixture paths are tested. Real provider, production calendars, OS isolation, feed
authenticity/revocation freshness and research performance were NOT tested or claimed.

Earlier Prompt 2 run records follow for provenance.

# Prompt 2 closure verification — 2026-11-10

Executed on the current local package based on
57dd136a596f7850f316f82e0d892c22d4c53406 before publication:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_review_regressions.py -q
git diff --check
```

Full suite: 108 passed, 0 failed, 0 skipped (1.560 seconds).
Focused subset: 19 passed, 0 failed, 0 skipped (0.434 seconds).
Whitespace check: passed, exit 0. The subset is included in the 108 total.
Only synthetic fixtures were exercised; real manifest remains UNSEALED.
No code was changed during closure preparation. No stored independent-review
content hashes were available; the reported test count was reproduced and current
changes inspected. Earlier run records below are historical.

# Focused Prompt 2 follow-up — latest results

Continued from the existing 89-test local correction package, not the remote tree.
All data and evidence in these tests are synthetic.

Commands actually executed from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_review_regressions.py -v
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -q
```

Focused: 19 passed, 0 failed, 0 skipped, 0.324 seconds.
Full: 108 passed, 0 failed, 0 skipped, 1.132 seconds.
The existing 89 tests also passed after fixture/schema migration, before adding the
19 focused regressions. No test failures occurred during this focused correction.

Regressions cover marks above/equal/below trigger through both validation layers;
unrelated broker versions, typed numeric/source/cutoff/order-type/interval mismatches;
free-text-only profiles; historical schedules ending before sealing; missing and
partial-day historical coverage; unavailable evidence; missing/future/expired/revoked
approvals; explicit retrospective knowledge; naive/pre-seal cutoffs; schema migration;
and continued operational blocking. No performance research or holdout was accessed.

Earlier package run history follows for provenance, not as the current test count.

# Prompt 2 correction validation

Python standard-library unittest, synthetic metadata only. No market data, live
credentials, strategy performance or holdout access.

Final command (from repository root):

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -v
```

Actual final result: 89 passed, 0 failed, 0 skipped, 0.759 seconds, exit 0.
`git diff --check` also passed, exit 0.

The first intermediate run reported 91 executions and two failures: the previous
wrong-version fixture now matched default 0.2.0, and importing its TestCase class
into the new test module caused duplicate discovery. Corrected the mismatch to
0.3.0 and imported the fixture module instead. Subsequent runs: 80 passed; 86
passed; final 89 passed after adding arithmetic validation regressions. One earlier
whitespace check found trailing whitespace; fixed and rechecked successfully.

Coverage: strict types/fields and immutable objects; unchanged safety values;
canonical hashes and tampered approval/version pins; schema-1 rejection; template,
sealed development boundaries and profile requirements; missing/partial/triggered
protection; stale/missing marks; remaining costs; both risk measures and conservative
maximum, including precision independence; naive/causally anomalous timestamps;
late acknowledgement and out-of-order receipt; separate partial fills; activation
quantity; profile purpose/evidence/validity/approval/hash; synthetic operational
attempts; exact generated-schema equality and serialization round trips.

The old approval test fixture now exercises verify_signed_config_contract, an
explicitly NON-AUTHORIZING signature checker. Separate regression tests prove
load_approved_live and require_ready cannot authorize these synthetic credentials.

No tests prove actual broker evidence, production identity, account reconciliation,
OS isolation, portfolio capacity or one-time holdout evaluation. Those require
future implementations and independent review. This is implementation self-checking,
not a replacement for the required independent review.
