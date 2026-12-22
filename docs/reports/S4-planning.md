# Sprint 4 — Planning & Discussion Record

**Sprint:** Sprint 4 "Portfolio" · 22/12/2026 – 31/12/2026 · target tag `v1.0.0`
**Planning date:** Tue 22/12/2026 · **People:** Thong (Intern Tester, final decision maker), Claude (Test Lead + PO, Mentor)
**Purpose of this file:** evidence of what we planned, discussed and decided. The "Sprint Review" section is filled at the end of the sprint.

## 1. Inputs checked before planning

- QA repo: local `main` at `09711d0` (PR #30), tag `v0.3.0` exists locally on that commit. Push of the tag to GitHub: to confirm.
- Jira: 7 items of Sprint 3 Done, 20/20 points; the sprint itself still shows "Complete sprint". LQ-80 has no points on purpose: the M9 work is counted in LQ-19.
- Jira export S3: 42 bugs, 35 open (18 major, 16 minor, 1 cosmetic), 0 critical.
- Qase: 137 cases, Run #1–#7. Qase deletes Run #1 in 13 days (about 04/01/2027); the exports of all 7 runs are already in `test-cases/`.
- Git history scan (31 commits, text files): no token or real password found; passwords in `e2e.yml` belong to the throwaway CI database. The first commit (`a18ef8c`) carries a personal email as author. Screenshots in `evidence/d0/` still need a look by eye.

## 2. Gaps found (plan vs reality)

| # | Gap | Proposed resolution |
|---|---|---|
| 1 | `README.md` still says "In progress — Sprint 0". It is the first page a recruiter sees | Rewrite as the first portfolio task |
| 2 | README links to the app repo, which is private: a recruiter gets a 404 | Decide with Thong: screenshots/video, or make the app repo public after its own scan |
| 3 | `APP_REPO_TOKEN` expires 20/01/2027: after that CI turns red while recruiters may be looking | Renew with a longer expiry before publishing |
| 4 | `PROJECT-PLAN.md` "Plan vs Actual" stops at 03/12; `docs/MENTOR-HANDOFF.md` stops at 01/12; `CLAUDE.md` says no test commands exist | Update or remove before the repo goes public |
| 5 | LQ-58 and LQ-59 have no regression case | Add 2 cases before the final regression run |
| 6 | M10 Returns: high risk (money + stock), 0 cases | Full module in S4 (D47), see §4 |

## 3. Discussion and decisions

| ID | Date | Topic | Options | Decision | Decided by |
|---|---|---|---|---|---|
| D47 | 22/12 | Sprint 4 scope | (A) portfolio first, M10 as one 3-hour exploratory session · (B) M10 as a full module, less portfolio time | **Both**: full M10 (story, P1 cases, run) and the full portfolio work. If time runs short, the cut order in §7 applies | Thong |
| D48 | 22/12 | M10: return window | (A) 30 days · (B) 7 days | **(B) 7 days** after delivery. The code already uses 7; the pages that say 30 days are wrong | Thong (PO) |
| D49 | 22/12 | M10: highest refund the admin may enter | (A) never more than the customer paid · (B) no limit | **(A)** | Thong (PO) |
| D50 | 22/12 | M10: shipping fee in a refund | (A) refund goods only · (B) refund shipping too | **(A)**: the shipping fee is not refunded. Mentor's reading of D49 + D50 together: highest refund = order total − shipping fee (voucher discount already taken off) | Thong (PO) |

## 4. M10 Returns — first risks (read from code, not reproduced yet, not bugs yet)

| # | Risk | Where |
|---|---|---|
| R1 | The site contradicts itself: 7 days in the code, the announcement bar and the home page, 30 days on four pages (wrong after D48) | `env.ts` `RETURN_WINDOW_DAYS`, `AnnouncementBar.tsx`, `TrustSignals.tsx`; `TermsOfService.tsx`, `ShoppingGuide.tsx`, `CustomerCare.tsx`, `FAQ.tsx` |
| R2 | (D49, D50) The refund form proposes the full order total, shipping included. Refund amount has no upper limit in the admin form or the API; the API does not validate it at all | `ReturnActionDialogs.tsx`, `returnController.ts`, `returnService.ts` |
| R3 | The refund puts every item of the order back in stock, also for a partial refund or damaged goods | `returnService.ts` `processRefund` |
| R4 | After a rejection the order goes back to DELIVERED and the customer can send a new request, with no limit | `returnService.ts` |
| R5 | Who pays to send the goods back: Terms say the customer; the announcement bar, Shopping guide and Customer care say free. PO question for the story | `TermsOfService.tsx`, `AnnouncementBar.tsx`, `ShoppingGuide.tsx`, `CustomerCare.tsx` |

Test data: order ORD-20261219-011 (status "Yêu cầu đổi trả", pending request) was kept for this session. More delivered orders are needed; the readiness check (rule 12) comes before the session.

## 5. Sprint goal

A recruiter can open the public repo, understand the project in 30 seconds, and see real evidence: test cases, bugs, automation in CI and a final test report. M10 Returns P1 is tested.

## 6. Sprint backlog

| Item | Points | Priority |
|---|---|---|
| Sprint 4 planning + playbook audit | 1 | Must |
| README, 3 bug stories (STAR), clean stale docs | 3 | Must |
| Go public: scan, screenshots, CI token, app link | 2 | Must |
| Performance + accessibility smoke (Lighthouse, k6), KPI first | 2 | Should |
| M10 Returns: charter, story, P1 cases, Run #8, bugs | 5 | Should |
| Newman in CI, report-only (D45) | 3 | Could |
| Final regression Run #9 (+ 2 cases for LQ-58, LQ-59) + Test Summary + Go/No-Go | 3 | Must |
| CV + 2 mock interviews | 3 | Must |
| Retrospective + tag `v1.0.0` | 1 | Must |
| **Total** | **23** | |

## 7. Day plan

| Day | Work |
|---|---|
| Tue 22/12 | Close Sprint 3, planning, Jira tasks, planning PR; M10 test data check + charter |
| Wed 23/12 | M10 story + P1 cases |
| Thu 24/12 | M10 Run #8, bugs, PR |
| Fri 25/12 | README + stale docs |
| Sat 26/12 | 3 bug stories; performance + accessibility smoke |
| Sun 27/12 | Newman in CI |
| Mon 28/12 | Final regression Run #9 + Test Summary + Go/No-Go |
| Tue 29/12 | CV + mock interview 1; go-public checks |
| Wed 30/12 | Mock interview 2; repo public |
| Thu 31/12 | Retrospective, `v1.0.0` (buffer day) |

Cut order if late: Newman in CI → performance smoke → M10 cases (keep the charter). Checkpoint on the evening of 24/12: M10 stops there, finished or not, so the portfolio keeps its days. The "Must" items are always kept.

## 8. Sprint Review
To be filled at the end of the sprint.
