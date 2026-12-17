# Sprint 2 — Planning & Discussion Record

**Sprint:** Sprint 2 "API & Data" · 11/12/2026 – 17/12/2026 · target tag `v0.2.0`
**Planning date:** Fri 11/12/2026 · **People:** Thong (Intern Tester, final decision maker), Claude (Test Lead + PO, Mentor)
**Purpose of this file:** evidence of what we planned, discussed and decided. The "Sprint Review" section at the end is filled on 17/12 (planned vs actual).

## 1. Inputs checked before planning
- Repo: `main` at `6544f80` (PR #16), only `main` left locally and on remote; `docs/learning-log.md` edited, not committed.
- Qase: 87 cases (M1 62, M5 25); suites M8/M9/M10 empty, no M6 suite; Run #1 14P/9F, Run #2 7P/7F, Run #3 9P/2F. Trial ends ~15/12.
- Jira: Sprint 2 had LQ-17/18/19, no estimates, not started; 14 open bugs in Backlog.
- Sprint 1 results: `docs/reports/S1-summary.md` (48/87 run = 55%, 30 passed / 18 failed, 14 bugs: 2 critical, 6 major, 6 minor).

## 2. Gaps found (plan vs reality)
| # | Gap | Resolution |
|---|---|---|
| 1 | `S1-summary.md` says S2 starts with API tests; Test Plan §12 says M6 first | M6 first (risk), API from 15/12 |
| 2 | PROJECT-PLAN gave all 7 days of S2 to API + SQL; M6/M8/M9 were added on top. Real speed in S1 ≈ 3 days per module | Scope cut (decision D1) |
| 3 | Traceability for M1/M5 promised in Test Plan §7.6.4, no Jira task | New task in Sprint 2 |
| 4 | M9: API docs list 6 order statuses, DB enum has 8 (PACKAGING, SHIPPING, DELIVERED, RETURN_REQUESTED, RETURNED…) | Clarifying question for Sprint 3, not a bug |
| 5 | Qase trial ends mid-sprint | Export every run and the repository by 14/12 |
| 6 | Tag `v0.1.0` push to GitHub not verified | Thong checks `git ls-remote --tags origin` |

## 3. Discussion and decisions
| ID | Date | Topic | Options discussed | Decision | Decided by |
|---|---|---|---|---|---|
| D1 | 11/12 | Sprint 2 scope | (a) M6 + M8 + API, M9 → S3 · (b) M6 + M8 + M9, API → S3 · (c) M6 + API + SQL, M8 + M9 → S3 | **(a)** | Thong (decision card) |
| D2 | 11/12 | Estimation | No estimates in S1 | Story points (Fibonacci), 1 pt ≈ 2–3 h, to measure velocity at Review 2 | PO proposal |
| D3 | 11/12 | Run scope | P1 + P2 | **P1 only** for M6/M8; P2 only if time is left | Test Plan §4.1 |
| D4 | 11/12 | Evidence of each sprint | Chat only vs repo file | **One record per sprint** in `docs/reports/S<n>-planning.md` (planning, discussions, decisions, review); linked from the Test Plan at Sprint Review | Thong |
| D5 | 11/12 | API test tool | Postman (Newman CLI) vs Bruno (collection already in app repo) | **Postman** | Thong |
| D6 | 11/12 | Jira language | Mixed Vietnamese/English titles | **All Jira text in English** (titles, descriptions, comments) | Thong |
| D7 | 11/12 | Parent of new tasks | None vs epic | Epic **LQ-10 "Sprint 2 – API & Data"** | Thong |
| D8 | 12/12 | M6 payment scope | COD + VNPay vs COD only | **COD only** in Sprint 2 (VNPay needs a sandbox gateway) | PO, Thong agreed |
| D9 | 12/12 | Checkout field rules (LQ-45 AC5/AC6) | No rule (app: non-empty only) vs explicit rule | Trim leading/trailing spaces, then spaces-only = empty; phone = 10 digits starting with 0 | PO; trim wording raised by Thong |
| D10 | 12/12 | Clean `orders` before Run #4? | Delete exploratory orders vs keep | **Keep** (cases use newest order + before/after stock; orders link to payments/stock history; ORD-20261212-005 is evidence for LQ-46) | PO, rule from 04/12 |
| D11 | 12/12 | Run #4 timing | 13/12 (plan) vs 12/12 | Ran on 12/12 evening, one day ahead of the day plan | Thong |
| D12 | 13/12 | "Mua ngay" and the cart | Clear same product from cart vs keep cart | **Keep the cart unchanged**: buy-now is a separate purchase; the cart is the customer's saved list | PO |
| D13 | 13/12 | LQ-47 scope | Names only (sev-minor) vs every required field with only spaces | **Every required field** (names, phone, address), sev-major, relates to LQ-48 | Thong agreed to PO proposal |
| D14 | 13/12 | Parent and label of bugs | Epic LQ-10 + session label vs no parent + module label | **No parent** for bugs (epics group sprint work; bugs live in Backlog); label = module where the bug lives; add "Found in: <session>" to the Description | Thong |
| D15 | 13/12 | Day plan after M6 finished early | Keep plan vs re-plan | Day plan v2 below (§6.1) | PO, Thong to confirm |
| D16 | 13/12 | Process documentation | Chat only vs living repo doc | **`docs/02-e2e-testing-playbook.md`** on the 6 STLC phases, new task LQ-53 (1 pt) in Sprint 2, updated in the last PR of every module (CLAUDE.md rule 11) | Thong (1A 2A 3A) |
| D17 | 14/12 | Rule 11 timing | Update playbook only in the module's last PR vs during every task | **During every task** that teaches something important; tell the intern what was added | Thong |
| D18 | 14/12 | Fixed voucher larger than the item total | (A) cap the discount at the subtotal, shipping still paid · (B) discount shipping too, total 0 | **(A)** like Shopee; the saved discount equals the real reduction | Thong (1A) |
| D19 | 14/12 | Voucher code letter case | (A) case-insensitive · (B) exact match | **(A)** | Thong (2A) |
| D20 | 14/12 | M8 Run #5 scope | (A) percentage + fixed + free shipping, UI only · (B) percentage + fixed | **(A)**; per-user limit and category/product scope have no admin UI, so they move to API tests (LQ-42) | Thong (3A) |
| D21 | 14/12 | Empty "Giá trị đơn tối thiểu" / "Số lần sử dụng tối đa" in the admin form | Required vs optional | **Optional, empty = no limit** (UI has no `*` and says "0 = không giới hạn"); the 400 error is a bug, not a missing `*` | PO |
| D22 | 14/12 | Severity scale names | Compass S1 Blocker…S4 Minor vs Jira labels sev-critical…sev-cosmetic | **Names follow the labels**: S1 Critical, S2 Major, S3 Minor, S4 Cosmetic; wrong money = S1. Glossary in Test Plan §1.4 (v1.2.1) | PO, after Thong asked for a full field check |
| D23 | 17/12 | LQ-31 AC7 has no test case (found by the traceability matrix) | Add a case now vs accept the gap | **Accept for Sprint 2**, add the case in Sprint 3; the matrix shows the reason | PO, Thong confirmed AC7 exists in Jira |
| D24 | 17/12 | Jira labels differ from the decisions (10 bugs: missing module label, LQ-39/40/41 major instead of minor) | Edit the export vs fix Jira | **Fix in Jira and export again** (CLAUDE.md rule 4: never edit an export by hand) | PO, Thong |
| D25 | 17/12 | Regression cases LINEA-161..165 | Run in Sprint 2 vs after fixes | **Run after the first fixes** (Sprint 3): with no app fix they can only fail again | PO |
| D26 | 17/12 | Direction for Sprint 3–4 after the No-Go | (A) keep the plan, no app fix · (B) hybrid: about 2 days in the Dev role fixing the 5 critical bugs (LQ-61, 55, 56, 30, 35) on a `bugfix/` branch, then confirmation + regression testing (Newman, LINEA-161..165) and Playwright on those flows · (C) switch to fixing code | **(B)**, hard limit 5 bugs, at most half a day each; M9 may run P1 only (Test Plan §10.1 Dev role) | Thong (decision card) |

## 4. Sprint goal
Test checkout and vouchers end to end (UI, API, DB), confirm the FE/BE cause of Sprint 1 bugs with API tests, and close the traceability gap for M1 and M5.

## 5. Sprint backlog
| Jira | Item | Points |
|---|---|---|
| LQ-17 | [M6] Checkout: story, P1 cases, Run #4, SQL check of order / stock | 8 |
| LQ-18 | [M8] Voucher: decision table, P1 cases, Run #5 | 5 |
| LQ-42 | [API] M1/M5/M6 API tests in Postman: FE/BE cause of S1 bugs, basic RBAC/IDOR | 5 |
| LQ-43 | Traceability matrix M1 + M5 (AC × test case) | 2 |
| LQ-44 | Sprint Review 2 + Test Summary S2 + Test Plan update | 3 |
| LQ-53 | E2E testing playbook (living doc, added 13/12, D16) | 1 |
| | **Total** | **24** |
| LQ-19 | [M9] Order status | moved to Sprint 3 |

## 6. Day plan
1. Fri 11/12 — Sprint Planning; M6 step 0 (risk table docs vs code, 45' exploratory charter)
2. Sat 12/12 — M6 questions (≤ 5 A/B) → Jira story → P1 cases → Qase suite M6
3. Sun 13/12 — Run #4 M6 P1 + SQL reconciliation → bugs
4. Mon 14/12 — M8 decision table → Run #5; export all of Qase
5. Tue 15/12 — API M1/M5 (LQ-30, 35, 37, 38 and Auth bugs)
6. Wed 16/12 — API M6 + IDOR + CLI report; traceability
7. Thu 17/12 — Sprint Review 2, Test Plan update (§13.4), tag `v0.2.0`

If late, cut in this order: IDOR → API M6 → M8.

### 6.1 Day plan v2 (13/12, after M6 exploratory session #2)
Progress on 13/12 evening: LQ-17 M6 ≈ 90% (left: regression cases, exports, PR); 0/15 points of LQ-18, LQ-42, LQ-43, LQ-44 started. Bugs in S2 so far: LQ-46..LQ-52 (7).

Capacity (Thong, 13/12): **5 h per day Mon–Thu** = 20 h ≈ 8 points left at 2–3 h per point, against 15 points planned → work is re-cut below and AI drafts more of the documents.

| Day | Jira | Work (Test Plan step, §8) | Output | Est. |
|---|---|---|---|---|
| Sun 13/12 (evening) | LQ-17 | Close M6 cycle (§6.2.2): 5 regression cases LINEA-161..165 (done); repository export (done, 103 cases); learning log D12; PR | PR `test/LQ-17-m6-run4`, LQ-17 + LQ-45 Done | 1 h |
| Mon 14/12 | LQ-18 | M8 Voucher: risk table (AI, from code) → ≤ 5 A/B questions → story → decision table → P1 cases → import to Qase; export all of Qase again at the end of the day (trial ends ~15/12) | Story, Qase suite M8 | 5 h |
| Tue 15/12 | LQ-18, LQ-42 | Run #5 M8 P1 → bugs → PR (2 h); API part 1: Postman environment + M1/M5 requests that show the FE/BE cause of S1 bugs (3 h) | Run #5 export, Postman collection | 5 h |
| Wed 16/12 | LQ-42 | API part 2: M6 (shippingFee sent by client, guest without email, stack trace in errors) + Newman CLI report; IDOR only if time is left | Newman HTML report, PR | 5 h |
| Thu 17/12 | LQ-43, LQ-44 | Traceability M1 + M5 (AI drafts from Qase export + stories, Thong reviews, 1 h); Sprint Review 2: Test Summary S2, §8 of this file, Test Plan update (§13.4) + .docx, tag `v0.2.0`, close sprint (4 h) | traceability CSV, `S2-summary.md`, Test Plan v1.3, tag | 5 h |

Cut order if late (unchanged): IDOR → API M6. M8 P1 run is always kept.

**Progress 14/12 (evening):** LQ-18 M8 done one day early. Story LQ-54 (7 AC); 15 P1 cases LINEA-181..195 (Qase total 118); Run #5 (Qase run 5): 11 Passed / 4 Failed (182 → LQ-55, 185 → LQ-56, 189 → LQ-60, 194 → LQ-57). New bugs LQ-55..60 (2 critical, 1 major, 3 minor). Qase repository exported 14/12 before the trial ends. Points done: 14/24 (LQ-17 8, LQ-53 1, LQ-18 5). Bugs in S2 so far: LQ-46..52 + LQ-55..60 (13). Tue 15/12 is now free for API part 1 (LQ-42) only.

## 7. Risks
- Overload (23 pts in 7 days) → P1 only, cut order above.
- Qase trial end → export by 14/12, continue on Free plan.
- Docs vs code gaps in checkout/voucher → gray-box risk table first, PO decides.

## 8. Sprint Review (17/12)
**Held:** Thu 17/12/2026, Thong + Claude. Results: [S2-summary.md](S2-summary.md).

| Planned | Points | Actual | PR |
|---|---|---|---|
| LQ-17 M6 Checkout | 8 | Done 13/12 (one day early): story LQ-45, 11 cases, Run #4 8P/3F, exploratory #2, 5 regression cases | #18 |
| LQ-18 M8 Voucher | 5 | Done 14/12 (one day early): story LQ-54, 15 cases, Run #5 11P/4F | #20 |
| LQ-53 Playbook (added 13/12) | 1 | Done 14/12 | #19 |
| LQ-42 API Postman + Newman | 5 | Done 16/12 (part 1 + 2): 4 collections, Newman reports, 4 new bugs | #21, #22 |
| LQ-43 Traceability M1 + M5 (+ M6, M8) | 2 | Done 17/12: matrices for 4 modules + defect matrix | #23 |
| LQ-44 Sprint Review 2 | 3 | Done 17/12: S2 summary, Test Plan v1.3, Jira export, tag `v0.2.0` | #24 |
| **Total** | **24** | **24 done** (velocity 24 pts / 7 days; capacity 5 h/day from 14/12) | |

**What went well**
- Exploratory charters again found the important bugs: 10 of the 17 new bugs (M6: LQ-46, 47, 49..52; M8: LQ-55..58).
- API tests confirmed the FE/BE layer of 16 bugs and found 4 bugs the UI cannot reach; predictions matched 100%.
- M6 and M8 finished one day early each, which left two full days for API tests.

**What to change (Sprint 3)**
- Test data readiness before every run (rule 12): 4 invalid runs on 16/12 cost about 1 hour.
- Check labels when a bug is created (module + `sev-*`): 10 bugs had to be fixed at the review.
- Keep regression for bugs found outside cases: LQ-58, 59 and the API bugs LQ-61..64 still have no Qase case (the Postman requests cover LQ-61..64).
- Save Jira/Qase exports by choosing the folder first: a "/" in the file name becomes ":" on macOS.

**Carry-over to Sprint 3 (to plan on 18/12):** fix the 5 critical bugs in the Dev role + confirmation/regression testing (D26) · LQ-19 M9 Order status · run LINEA-161..165 after fixes · case for LQ-31 AC7 · regression cases for LQ-58, 59 · Playwright E2E + GitHub Actions (Test Plan §4.1).
