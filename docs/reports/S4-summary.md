# Final Test Summary: Sprint 4 and v1.0 (LQ-87)

**Date:** 25/12/2026 · **Tester:** Thong · **App under test:** main `e943cb8`, local, database `linea_test`

## 1. Recommendation

**No-Go for a real release. Go for a portfolio demo on the local environment.** *(Proposed by the Test Lead, decided by Thong on 25/12/2026, D68.)*

- **Why No-Go:** 2 of the 4 exit criteria are not met (§2), 23 major bugs are open, and a large part of the app was never tested (§3).
- **Why a demo is fine:** all 6 critical bugs found so far are fixed. In the tested modules, the main path works: order with or without a voucher, delivery, cancel, return and refund.

## 2. Exit criteria (Test Plan §6.1.2)

| # | Criterion | Result | Met? |
|---|---|---|---|
| 1 | 100% of P1 cases run, pass rate ≥ 95% | 97 of the 99 P1 cases written were run (98%), 67 passed (69% of those run) | No |
| 2 | 0 open critical or major bugs in the 5 critical flows | 0 critical, but 23 major open among the bugs found, most of them in these flows | No |
| 3 | API and E2E suites green in CI | Playwright 8/8. Newman job green: 40 checks passed, 16 failed, all from 8 known open bugs | Yes, with known bugs |
| 4 | Test Summary with a Go/No-Go decision | This report, decision D68 | Yes |

The 2 P1 cases not run (LINEA-162, 163) change admin data and were skipped on purpose (D34).

**These percentages describe the test cases we wrote, not the whole app.** The untested parts in §3 have no cases, so they do not appear in any pass rate.

## 3. What was tested and what was not

The project had 30 days and one tester, so modules were chosen by risk. Counted from the app code (`e943cb8`):

| | In the app | Tested | Not tested |
|---|---|---|---|
| Modules (Compass §3) | 13 | 6 with a story and test cases: Auth, Cart, Checkout, Voucher, Order status, Returns | 7: 3 checked only in part, 4 not tested |
| Customer pages | 35 | 16 used in at least one case or checklist | 19 |
| Admin pages | 20 | 7 used in at least one case | 13 |

"Used" does not mean fully tested. For example, one case reads a single sentence on 4 policy pages, and the admin product form was opened only to check one field.

**Checked only in part:** roles and permissions (spot checks, no full role × endpoint matrix), products and variants, categories and search (interface checklist on the category page; search not tested).

**Modules not tested:** VNPay payment · stock, suppliers and goods receipt · reports · the low-risk group (reviews, wishlist, notifications page, banners, blog, email templates, audit log, settings).

**Pages not tested:**
- Customer: search, promotions, coupons, compare, wishlist, notifications, payment result, account overview, profile, addresses, change password, blog (2), our story, sustainability, size guide, store locator, privacy policy, 404.
- Admin: dashboard, categories, customers (2), stock, suppliers, staff, reports, settings, content, marketing, audit log, VNPay log.

Bugs in these parts are unknown, so 61 is the number of bugs **found**, not the number of bugs in the app.

## 4. Test results of the written cases

| Run | Cases | Passed | Failed | Pass rate |
|---|---|---|---|---|
| Run #8: M10 Returns, P1 | 16 | 5 | 11 | 31% |
| Run #9: final regression | 14 | 12 | 2 | 86% |
| **All written cases, last result of each case** | **117 of 158 run** | **80** | **37** | **68%** |

39 cases, all medium or low priority, were never run, and 2 were skipped. In the 6 modules with stories, 70 of 70 acceptance criteria have at least one case, 66 were run and 25 have at least one failed case.

**Run #9 in detail:**

| Group | Cases | Result |
|---|---|---|
| Retest of the 4 bugs fixed in Sprint 4 | 235 (LQ-90), 234 (LQ-91), 249 (LQ-103), 250 (LQ-107) | 4 passed |
| Main path | 154, 186, 215, 220, 222, 236, 239 | 7 passed |
| Refund of an order with a free-shipping voucher (first test) | 248 | Passed |
| Bugs not fixed yet, failure expected | 251 (LQ-58), 252 (LQ-59) | 2 failed |

No new bug was found in Run #9.

**Performance and accessibility (LQ-85):** 5 of 7 criteria passed. The API is fast (p95 about 15 ms with 10 virtual users), but pages load too slowly on mobile (LQ-104) and 2 of 3 pages miss the accessibility score. See the [report](../../perf/performance-report.md).

## 5. Bugs

| Severity | Found so far | Fixed | Open | New in Sprint 4 |
|---|---|---|---|---|
| Critical | 6 | 6 | **0** | 1 |
| Major | 27 | 4 | **23** | 8 |
| Minor | 27 | 1 | 26 | 10 |
| Cosmetic | 1 | 0 | 1 | 0 |
| **Total** | **61** | **11** | **50** | **19** |

M10 Returns has 12 of the 19 new bugs. Its rules (time limit, highest refund, who may refund) had not been decided before testing started.

## 6. Risks if released today

| Risk | Bugs |
|---|---|
| **Money:** a STAFF user can refund; "Hoàn tiền" on the order list reports success but refunds nothing; voucher limits are skipped for guests and for other categories | LQ-100, 102, 63, 64 |
| **Stock:** damaged goods go back on sale after a refund; the cart can hold more than the stock | LQ-92, 38 |
| **Data and access:** hidden products are still visible through one public API; a locked customer keeps access for up to 15 minutes | LQ-108, 73 |
| **Orders that cannot be delivered:** a phone number made of letters, a name made of spaces, a guest without an email | LQ-46, 47, 62 |
| **Old libraries:** `npm audit` (25/12) reports 22 vulnerable packages in the backend (1 critical) and 32 in the frontend (4 critical). Nobody has checked yet whether they can be attacked in this app | No bug yet |
| **Not tested:** 4 modules and 32 of 55 pages (§3), behaviour under heavy load | Unknown |

## 7. Before a real release

1. Fix the bugs in the first 4 rows of §6, then retest them.
2. Update the vulnerable packages and run the regression again.
3. Test the parts listed in §3, in risk order: VNPay (sandbox), roles and permissions, stock and goods receipt, products, reports, then the rest.
4. Reduce the image sizes (LQ-104) and measure again.

## 8. Limits of this report

- One tester, one computer, a small set of test data. Production was not tested.
- "Last result" can be old: a case counts as failed until it is run again, even if its bug was fixed. Example: LINEA-189 (LQ-60, fixed) failed in Run #5 and was not run again in Qase.
- LQ-37 is still open in Jira, but its case LINEA-144 passed in Run #6. It needs one more check before it is closed.
- In LINEA-235, order ORD-20261225-002 was first approved with 160,000 by a typing error. The case was repeated with 1,600,000 on ORD-20261225-010.

**Data:** [S4_test-summary.csv](S4_test-summary.csv) · [S4_defect-severity.csv](S4_defect-severity.csv) · Jira export `evidence/jira-export/jira-export_S4.csv` · results and traceability in [test-cases/](../../test-cases/README.md) · raw run exports in `evidence/qase-export/`
