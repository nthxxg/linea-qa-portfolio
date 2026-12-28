# Sprint 2 — Test Summary (11–17/12/2026)

**Sprint goal:** test checkout and vouchers end to end (UI, API, DB), confirm the FE/BE cause of Sprint 1 bugs with API tests, and close the traceability gap for M1 and M5. **Result: met.** M9 Order status (LQ-19) was moved to Sprint 3 at planning (decision D1).

**Delivery:** 24 of 24 story points (LQ-17 8, LQ-18 5, LQ-42 5, LQ-43 2, LQ-44 3, LQ-53 1) · PR #17–#24 · tag `v0.2.0`. Planning, decisions D1–D26 and the review are in [S2-planning.md](S2-planning.md).

## Execution (Qase)

| Module | Cases | Tested | Passed | Failed | Coverage | Pass rate |
|---|---|---|---|---|---|---|
| M6 Checkout (Run #4, P1) | 11 | 11 | 8 | 3 | 100% | 73% |
| M8 Voucher (Run #5, P1) | 15 | 15 | 11 | 4 | 100% | 73% |
| S2 Regression (LINEA-161..165) | 5 | 0 | 0 | 0 | 0% | – |
| **Total Sprint 2** | **31** | **26** | **19** | **7** | **84%** | **73%** |
| Cumulative S1 + S2 | 118 | 74 | 49 | 25 | 63% | 66% |

Status = latest result per case. The 5 regression cases (one per bug found outside a case) were designed but not run: no app fix was made in Sprint 2, so they would only fail again. They run after the first fixes.

## API tests (Postman + Newman, LQ-42)

| Collection | Requests | Assertions | Failed | Meaning of the failures |
|---|---|---|---|---|
| Auth (manual run, not in Newman) | 12 | – | – | Layer of LQ-25, 26, 27, 28, 30 |
| Cart | 9 | 13 | 3 | LQ-38 (BE) |
| Checkout | 9 | 17 | 6 | LQ-46, 47, 48 (BE) + new LQ-61, 62 |
| Voucher | 15 | 23 | 8 | LQ-55, 56, 57 (BE) + new LQ-63, 64 |

Every failed assertion is a known bug (100% as predicted). Layer found: **BE** = LQ-25, 27, 28, 30, 38, 46, 47, 48, 55, 56, 57 · **FE** = LQ-26, 32, 36, 37, 60. Security checks passed: RBAC (customer gets 403 on admin order list and voucher create), IDOR (another user's order gives 404). Reports: the later rerun is in `evidence/LQ-68/`.

## Traceability (LQ-43)

| Module | AC with ≥ 1 case | AC executed | AC failed |
|---|---|---|---|
| M1 Auth | 20/20 | 16/20 | 6 |
| M5 Cart | 20/21 | 20/21 | 6 |
| M6 Checkout | 7/7 | 7/7 | 2 |
| M8 Voucher | 7/7 | 7/7 | 4 |

Gaps: LQ-31 AC7 has no case (accepted for S2, case in S3) · critical bug LQ-30 was found by a case that traces to a business rule, not to any AC · 10 of 31 bugs were found outside Qase cases (charters, GUI checklist, Postman). Matrices: `test-cases/traceability.csv`, `test-cases/bugs-to-cases.csv`.

## Defects (Jira, 17 new, 31 open)

| Severity | M3 Product | M6 Checkout | M8 Voucher | New in S2 | All open |
|---|---|---|---|---|---|
| Critical (S1) | 0 | 1 (LQ-61) | 2 (LQ-55, 56) | 3 | 5 |
| Major (S2) | 3 (LQ-49, 50, 52) | 4 (LQ-46, 47, 51, 62) | 3 (LQ-58, 63, 64) | 10 | 16 |
| Minor (S3) | 0 | 1 (LQ-48) | 3 (LQ-57, 59, 60) | 4 | 10 |

**Defect clustering:** all 3 new critical bugs are **wrong money** (voucher cap ignored, fixed voucher larger than the subtotal, shipping fee taken from the client). Most S2 bugs are in input validation and server-side trust of client data, not in the main flow, which works. M8 Voucher has the most bugs (8): the voucher check API returns neither the maximum discount nor the minimum order, so one design gap produced several bugs.

Jira data quality: at the review, 10 bugs had a missing module label or a severity label different from the decision; fixed in Jira before the export `evidence/jira-export/jira-export_S2.csv`.

## Key lessons
- API tests split FE from BE bugs in minutes and found 4 bugs the UI cannot reach (parameter tampering, guest limits, voucher scope).
- 4 test runs on 16/12 were invalid because the test data no longer fitted (stock, changed price, token). Rule 12: check test data before every run; a green test counts only with the right reason.
- 100% AC coverage does not mean enough testing: the worst bugs sat outside the AC, so exploratory sessions and API tests stay in every module.

## Recommendation
Sprint 2 exit: **not ready for release.** 5 critical bugs are open, 3 of them make the shop lose money (LQ-55, 56, 61) and 2 are session/security bugs (LQ-30, 35). Sprint 3 (decision D26): fix the 5 critical bugs in the Dev role (about 2 days), retest and run the API and regression cases, automate those flows with Playwright + CI, then M9 Order status (P1).
