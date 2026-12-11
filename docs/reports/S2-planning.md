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
| | **Total** | **23** |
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

## 7. Risks
- Overload (23 pts in 7 days) → P1 only, cut order above.
- Qase trial end → export by 14/12, continue on Free plan.
- Docs vs code gaps in checkout/voucher → gray-box risk table first, PO decides.

## 8. Sprint Review (fill on 17/12)
- Planned vs done (points):
- Decisions made during the sprint (add rows to §3):
- What went well / what to change:
