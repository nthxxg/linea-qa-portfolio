# Sprint 3 — Test Summary (18–21/12/2026)

**Sprint goal:** prove that the critical fixes hold and stop them from breaking again: confirmation + regression run on the fixed bugs, Playwright E2E tests on the 5 fixed flows, automated tests in GitHub Actions on every push; M9 Order status P1 tested. **Result: met, 4 days early** (sprint closed 21/12, decision D46). Newman was kept out of CI (D45).

**Delivery:** 20 of 20 story points (LQ-67 3, LQ-68 2, LQ-19 5, LQ-69 5, LQ-70 3, LQ-71 2) · PR #25–#30 · tag `v0.3.0`. Planning, decisions D27–D46 and the review are in [S3-planning.md](S3-planning.md).

## Fixes (Dev role, D26, LQ-67)

5 critical bugs fixed in the app repo (PR #1–#3): LQ-61 shipping fee decided by the server, LQ-55 percentage voucher capped, LQ-56 fixed voucher never larger than the subtotal, LQ-35 cart hidden on sign-out, LQ-30 old session refused after a password change; plus LQ-65 (cart doubled after reload, found while retesting LQ-35). LQ-60 was fixed as a side effect of the LQ-55 fix.

## Execution (Qase)

| Run | Cases | Tested | Passed | Failed | Skipped | Coverage | Pass rate |
|---|---|---|---|---|---|---|---|
| Run #6 confirmation + regression (LQ-68) | 18 | 16 | 13 | 3 | 2 | 89% | 81% |
| Run #7 M9 Order status P1 (LQ-19) | 17 | 17 | 13 | 4 | 0 | 100% | 76% |
| **Total Sprint 3** | **35** | **33** | **26** | **7** | **2** | **94%** | **79%** |

- Run #6: every case of a fixed bug passed (LQ-61, 55, 56, 35, 30, 65); the 3 failures are bugs not fixed yet, as expected (LINEA-161 → LQ-47, 164 → LQ-51, 165 → LQ-52). LINEA-162, 163 skipped on purpose (they change admin data, D34).
- Run #7: 216 → LQ-74, 221 → new LQ-81, 226 → LQ-76 + LQ-79, 228 → LQ-78. LINEA-222 first failed on a wrong expected result (mentor error), passed on retest.
- Newman rerun (18/12, `evidence/LQ-68/`): fixed bugs stay green, every red assertion is a known open bug, no regression.
- Traceability M9 (`test-cases/traceability.csv`): LQ-80 AC 7/7 covered and executed, 5 AC failed.
- Qase repository: 137 cases (19 added in S3).

## Automation (LQ-69, LQ-70)

| Item | Result |
|---|---|
| Playwright (TypeScript, POM) in `e2e/` | 8 tests on 5 flows, each flow = one fixed critical bug (LQ-30, 35/65, 61, 55, 56) |
| Local stability | 8/8 green; main flows × 3: 19/19, 0 flaky (`evidence/LQ-69/README.md`) |
| CI (`.github/workflows/e2e.yml`) | New Postgres 16 per run + app repo + `ci/e2e-fixture.sql`; 8/8 green in about 2.5 min on every push/PR |
| Newman in CI | Not included (D45): the collections are red by design while LQ-46, 47, 48, 62, 63, 64 are open → Sprint 4 |

Findings from automation: the order API drops `subtotal` and both order pages print the total as "Tạm tính" (root cause of LQ-51, Jira comment); the app's frontend `package-lock.json` is out of sync with `package.json` (`npm ci` fails on a clean machine, workaround in CI).

## Defects (Jira)

Export: `evidence/jira-export/jira-export_S3.csv` (42 bugs, labels checked: every bug has one module label and one `sev-*` label).

| Severity | M1 Auth | M5 Cart | M6 Checkout | M8 Voucher | M9 Order | New in S3 | Fixed in S3 | All open |
|---|---|---|---|---|---|---|---|---|
| Critical (S1) | 0 | 0 | 0 | 0 | 0 | 0 | 5 (LQ-30, 35, 55, 56, 61) | **0** |
| Major (S2) | 1 (LQ-73) | 1 (LQ-65) | 0 | 0 | 1 (LQ-81) | 3 | 1 (LQ-65) | 18 |
| Minor (S3) | 0 | 0 | 1 (LQ-66) | 1 (LQ-72) | 5 (LQ-74, 75, 76, 78, 79) | 7 | 1 (LQ-60) | 16 |
| Cosmetic (S4) | 0 | 0 | 0 | 0 | 1 (LQ-77) | 1 | 0 | 1 |

Open bugs: 31 at Sprint Review 2 → **35** (−7 fixed, +11 new; LQ-65 was opened and fixed inside S3).

**Defect clustering:** M9 Order status has 7 of the 11 new bugs. They sit on the edges of the state machine (an arrow the FE offers but the BE forbids, LQ-74; statuses the progress bar does not know, LQ-75) and on what happens after a status change (emails, notifications, payment label: LQ-76, 78, 79, 81). The main path PENDING → DELIVERED works. One regression (LQ-72) came from a correct fix (LQ-55) waking dormant code. Guest customers are a weak spot across modules: no email (LQ-62, 81), no per-customer voucher limit (LQ-63).

## Key lessons
- Fix → confirm → regression around the changed code: a correct fix (LQ-55) woke dormant code and caused LQ-72.
- State transition testing finds bugs on the arrows nobody walks (LQ-74). Expected results come from the screen under test.
- Automated tests are also exploration: a `NaN` in an oracle led to the root cause of LQ-51.
- CI is a clean machine: test data must be created by code with a readiness check (rule 12 automated).

## Recommendation
Sprint 3 exit: **no critical bug open; ready for a portfolio demo on the local environment, not ready for a real release.** 18 major bugs stay open, among them a security gap (LQ-73: a locked customer keeps access up to 15 minutes), server-side trust of client input (LQ-46, 47, 62) and voucher rules that leak money in edge cases (LQ-63, 64). The 5 fixed critical flows are protected by Playwright in CI on every push.

Sprint 4 (22–31/12, D46): portfolio (README, CV, make the repo public after a history scan for emails and secrets), Newman in CI as report-only (D45), performance smoke (D29), M10 Return exploratory if time allows, Neon migration before any demo (D32).
