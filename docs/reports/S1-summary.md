# Sprint 1 — Test Summary (02–10/12/2026)

**Scope delivered:** M1 Auth, M5 Cart, Web GUI checklist. **Moved to Sprint 2:** M6 Checkout, M8 Voucher, M9 Order status (LQ-17/18/19), decided on 08/12 because M1 took 4 days and M5 took 3.

## Execution (Qase)
| Module | Cases | Tested | Passed | Failed | Coverage | Pass rate |
|---|---|---|---|---|---|---|
| M1 Auth | 62 | 23 (P1 only) | 14 | 9 | 37% | 61% |
| M5 Cart | 25 | 25 (P1 + P2) | 16 | 9 | 100% | 64% |
| **Total** | **87** | **48** | **30** | **18** | **55%** | **63%** |

Runs: Run #1 M1 P1 (23), Run #2 M5 P1 (14), Run #3 M5 P2 (11). Status = latest result per case. M1 P2/P3 (39 cases) not run: risk-based cut.

## Defects (Jira, 14 open)
| Severity | M1 Auth | M5 Cart | GUI | Total |
|---|---|---|---|---|
| Critical (S1) | 1 (LQ-30) | 1 (LQ-35) | 0 | 2 |
| Major (S2) | 3 (LQ-25, 26, 27) | 3 (LQ-36, 37, 38) | 0 | 6 |
| Minor (S3) | 4 (LQ-28, 29, 39, 40) | 1 (LQ-32) | 1 (LQ-41) | 6 |

**Defect clustering:** 3 of 5 cart bugs are about the cart across sign-in and sign-out (LQ-35, 37, 38). Both critical bugs are session related (LQ-30 password reset keeps old sessions, LQ-35 cart leaks to the next user).

## Key lessons
- App docs match only ~40% of real behaviour: from M5 we used several oracles (app, DB, code, PO decision).
- Exploratory testing before scripted runs found 3 cart bugs early; one regression case (LINEA-149) re-caught LQ-38.
- UI vs DB checks (gray-box SQL) showed where a bug lives (FE vs BE).

## Recommendation
Sprint 1 exit: **not ready for release** while the 2 critical bugs are open. Sprint 2 starts with API tests for M1/M5 to confirm FE vs BE causes, then M6, M8, M9.
