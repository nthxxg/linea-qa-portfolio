# Sprint 4 — Planning & Discussion Record

**Sprint:** Sprint 4 "Portfolio" · 22/12/2026 – 30/12/2026 (moved up from 31/12, D66) · target tag `v1.0.0`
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
| D51 | 22/12 | How the repo is presented and released | (A) README + GitHub Release + one landing page on GitHub Pages · (B) README + Release only · a docs site (Docusaurus) was studied and not chosen | **(A)**, see §4b. Newman in CI is cut first if time runs short | Thong |
| D52 | 22/12 | M10: who pays to send the goods back | (A) the customer · (B) the shop | **(B) the shop**. The Terms page, which says the customer pays, is wrong | Thong (PO) |
| D53 | 22/12 | M10: voucher covered all the goods, so the customer paid 0 for them | (A) approve with a 0 refund · (B) no return request allowed | **(B)**: the request is not allowed, there is nothing to refund | Thong (PO) |
| D54 | 22/12 | M10: new request after a rejection | (A) allowed inside the 7 days · (B) one request only | **(B)**: one request per order | Thong (PO) |
| D55 | 22/12 | M10: damaged goods after the refund | (A) not put back in stock automatically, the admin chooses · (B) always put back | **(A)** | Thong (PO) |
| D56 | 22/12 | M10: voucher use after a refund | (A) not given back · (B) given back | **(A)**: the order was completed | Thong (PO) |
| D57 | 22/12 | M10: new request after the admin cancels an approved return | (A) not allowed, it counts as the one request · (B) allowed inside the 7 days | **(A)**, same as D54 | Thong (PO) |
| D58 | 22/12 | M10: may a STAFF user refund money | (A) no: STAFF approves or rejects, only an ADMIN refunds · (B) yes, same as ADMIN | **(A)**, in line with M9 (STAFF cannot cancel orders) | Thong (PO) |
| D59 | 22/12 | How to test the 7-day return limit before 27/12 | (A) change `deliveredAt` of 2 delivered test orders by SQL, only in `linea_test`, logged · (B) wait until 27/12 | **(A)**: tests both sides of the limit (M10-13) | Thong |
| D60 | 22/12 | Fix LQ-90 (critical) and LQ-91 in this sprint | (A) yes, after Run #8, max half a day on 25/12, Dev role with Claude Code, retest in Run #9 · (B) no fix, Go/No-Go = No-Go | **(A)**; if late, LQ-86 is cut first | Thong |
| D61 | 24/12 | Max refund of an order with a free-shipping voucher | (A) the full amount the customer paid · (B) that amount minus the shipping fee | **(A)**: the customer paid no shipping, so D50 has nothing to subtract | Thong (PO) |
| D62 | 24/12 | Order of LQ-83 and LQ-85/86 | (A) README first, protects a Must item · (B) performance and Newman first, README written once with real results | **(B)**, possible because the LQ-90 fix was finished a day early; hard stop on the evening of 26/12 | Thong asked, mentor proposed |
| D63 | 24/12 | LQ-85: acceptance criteria before measuring | 7 criteria, `perf/performance-test-plan.md` §3; load level: (A) 10 virtual users (Test Plan) · (B) 50 (Compass) | **All 7 approved, (A) 10 virtual users**: smoke on one local machine | Thong (PO), mentor proposed |
| D64 | 25/12 | LQ-86: when Newman in CI turns red | (A) red only for a failure that is not a known open bug · (B) always green, report only (first plan, D45) | **(A)**: with (B) a new bug would stay hidden. Known failures are in `ci/newman-known-failures.csv` | Mentor proposed, Thong can still change it |
| D65 | 25/12 | Fix LQ-103 (cost price) and LQ-107 (hidden products) in this sprint | (A) yes, on 26/12 in the Dev role · (B) no, stay open | **(A)**: both are P1 and visible without sign-in | Thong |
| D66 | 25/12 | Last day of the sprint | 31/12 with a buffer day · 30/12 | **30/12**, same as in Jira. There is no buffer day, so work is moved forward and the cut order in §7 applies | Thong |
| D67 | 25/12 | Order of the remaining work | (A) README first, then Run #9 · (B) LQ-87 → LQ-89 → LQ-83 → LQ-84 → LQ-88 | **(B)**: test first, conclude, then present. The README is written once, with final results. LQ-83 stops at its first draft; the clean-up of the CSV files waits for it too. Only the `v1.0.0` release and closing the sprint in Jira stay on the last day | Thong |
| D68 | 25/12 | Go/No-Go for v1.0 | (A) No-Go for a real release, Go for a local portfolio demo · (B) Go with conditions | **(A)**: 0 critical bugs open, but 23 major; P1 pass rate 69% of the written cases (95% needed); only 6 of 13 modules have test cases. See [S4-summary.md](S4-summary.md) | Thong, mentor proposed |
| D69 | 26/12 | What must be ready before test cases are written | (A) risk table written by the mentor, then cases (Sprint 1–4) · (B) Thong explores the app first, then both agree on a feature map (FE, BE, DB, gaps, edge cases), then cases | **(B)**, from the next module on. Reason: retrospective, §9 | Thong |
| D70 | 26/12 | Test case files in the repo | (A) readable files, generated from the raw exports: 11 instead of 27, one row per step · (B) keep the raw exports and explain them | **(A)**: a reader must understand a file without knowing Qase. The raw exports stay as evidence in `evidence/qase-export/` | Thong |
| D71 | 26/12 | Vietnamese documents in the repo | (A) English documents only, learning notes move to a private folder · (B) keep everything and label it | **(A)**: the M1 story, the clarification log, the performance plan and the learning log are now in English. Playbook, Compass, Roadmap, templates and other notes are private | Thong |
| D72 | 26/12 | Contact in the README | (A) LinkedIn · (B) email · (C) none | **(C)**: the contact is in the CV | Thong |
| D73 | 26/12 | Handover documents | (A) only `.md` and `.csv` files · (B) also a handover set in Word and PDF | **(B)**: Test Closure Report, Bug Report and Test Cases in `deliverables/`, with document control and a table of contents. The headings follow published templates (UKHSA Test Exit Report, OWASP and Trail of Bits reports, Georgia Technology Authority test case template) | Thong |
| D74 | 26/12 | Format of the handed-over test cases and bug report | (A) Word and PDF · (B) Excel with the sheets and columns of the course templates | **(B)**: a tester shares, filters and updates these lists in Excel. Only the Test Closure Report stays in Word and PDF. Replaces the Word versions of D73 | Thong |
| D75 | 27/12 | One product in two materials (gold, silver) cannot have its own price and weight in the admin form (LQ-112, LQ-113) | (A) accept for the local demo and record it as a known limitation · (B) fix it before 30/12 | **(A)**: the gap comes from the first design of the web app. Staff can create one product per material. No new story or acceptance criteria. It must be solved before a real shop uses the app | Thong |
| D76 | 28/12 | Folders of the repository | (A) keep all 14 folders · (B) 9 folders, with the evidence in one place | **(B)**: `bug-reports/` and `sql/` move to `evidence/`. Empty folders, setup screenshots, the first Newman reports, the learning log and tool settings are kept on the tester's machine only. User stories of M5, M6, M8, M9 and M10 are added from Jira | Thong |

## 4. M10 Returns — first risks (read from code, not reproduced yet, not bugs yet)

| # | Risk | Where |
|---|---|---|
| R1 | The site contradicts itself: 7 days in the code, the announcement bar and the home page, 30 days on four pages (wrong after D48) | `env.ts` `RETURN_WINDOW_DAYS`, `AnnouncementBar.tsx`, `TrustSignals.tsx`; `TermsOfService.tsx`, `ShoppingGuide.tsx`, `CustomerCare.tsx`, `FAQ.tsx` |
| R2 | (D49, D50) The refund form proposes the full order total, shipping included. Refund amount has no upper limit in the admin form or the API; the API does not validate it at all | `ReturnActionDialogs.tsx`, `returnController.ts`, `returnService.ts` |
| R3 | The refund puts every item of the order back in stock, also for a partial refund or damaged goods | `returnService.ts` `processRefund` |
| R4 | After a rejection the order goes back to DELIVERED and the customer can send a new request, with no limit (against D54) | `returnService.ts` |
| R5 | Who pays to send the goods back: Terms say the customer; the announcement bar, Shopping guide and Customer care say free. D52: the shop pays, so the Terms page is wrong | `TermsOfService.tsx`, `AnnouncementBar.tsx`, `ShoppingGuide.tsx`, `CustomerCare.tsx` |

Test data: order ORD-20261219-011 (status "Yêu cầu đổi trả", pending request) was kept for this session. More delivered orders are needed; the readiness check (rule 12) comes before the session.

**Result (24/12):** story LQ-99, 16 P1 cases (LINEA-232..247), AC coverage 8/8. Run #8: 5 Passed / 11 Failed after the retest of 24/12. 10 bugs: LQ-90 (critical), LQ-91, LQ-92, LQ-100 (major), LQ-93..98 (minor).

**Not covered yet (known gaps, P2):**

- API called without the form: empty reason, refund amount 0, negative or text (check the amounts in the LQ-90 retest)
- Two return requests for one order sent at the same time
- Photo or video as evidence: type, size, number of files
- Approve or reject from an old page (only the refund was tried from an old page)
- The voucher type can be edited after an order is placed, which changes the max refund of that order (read from code, rare)
- Refund methods "Hoàn về phương thức thanh toán gốc" and "Tín dụng cửa hàng"; orders with several products

## 4a. Performance + accessibility result (LQ-85, 25/12)

5 of 7 criteria passed (D63). Failed: LCP on 3 pages, accessibility score on 2 of 3 pages. 5 bugs: LQ-103 to LQ-107. LQ-103 (cost price) and LQ-107 (hidden products) are visible without sign-in, so they come first if there is time for fixes. Report: [performance-report.md](../../perf/performance-report.md).

**Update 25/12, afternoon:** LQ-103 and LQ-107 are fixed (app PR #5), manual checks passed, both CI workflows green on the new app. Final retest in Run #9. The retest found LQ-108 (major) and LQ-109 (minor), not fixed in this sprint.

## 4b. Portfolio presentation and release (D51, LQ-83 + LQ-84)

Markdown and CSV stay the source files: GitHub shows them as pages and tables. What is missing is the front door.

| Layer | Content | Jira | When |
|---|---|---|---|
| 1. README (English) | One-sentence intro, CI badge, quick links, numbers, 3 notable bugs with a screenshot, one full trace (requirement → case → run → bug → retest), limits, how AI was used, short Vietnamese summary | LQ-83 | 27–28/12, after Run #9 (D67) |
| 2. GitHub Release `v1.0.0` | Test Plan and Test Summary as PDF, sanitized test reports as a zip; notes say it is the QA deliverables at that date, not a release of the app | LQ-89 | 30/12 |
| 3. Landing page on GitHub Pages | One page with its own link for the CV; opens the sanitized HTML reports | LQ-84 | built 28/12, online after the repo is public (29/12) |

Checks before going public (LQ-84):
- Internal notes (mentor handoff, learning notes) decided one by one: keep, tidy or move out. Deleting a file does not remove it from old commits.
- Git history scanned for secrets with a dedicated tool; old Actions runs and logs reviewed; `evidence/d0` screenshots looked at by eye.
- Reports to publish are opened and read first: Playwright reports can show typed passwords.
- `APP_REPO_TOKEN` renewed (expires 20/01/2027), read-only, one repo.
- GitHub Pages needs a public repo on the Free plan, so the page is previewed locally first.
- After the switch: every README link tested in a private browser window; description, topics, social preview image, repo pinned on the profile.

## 5. Sprint goal

A recruiter can open the public repo, understand the project in 30 seconds, and see real evidence: test cases, bugs, automation in CI and a final test report. M10 Returns P1 is tested.

## 6. Sprint backlog

Epic: LQ-12.

| Jira | Item | Points | Priority |
|---|---|---|---|
| LQ-82 | M10 Returns: charter, story, P1 cases, Run #8, bugs | 5 | Should |
| LQ-83 | README, 3 bug stories (STAR), clean stale docs | 3 | Must |
| LQ-84 | Go public: scan, screenshots, CI token, app link, landing page (D51) | 2 | Must |
| LQ-85 | Performance + accessibility smoke (Lighthouse, k6), KPI first | 2 | Should |
| LQ-86 | Newman in CI, red only for new failures (D64) | 3 | Could |
| LQ-87 | Final regression Run #9 (+ 2 cases for LQ-58, LQ-59) + Test Summary + Go/No-Go | 3 | Must |
| LQ-88 | CV + 2 mock interviews | 3 | Must |
| LQ-89 | Sprint 4 planning, playbook audit, retrospective + tag `v1.0.0` | 2 | Must |
| | **Total** | **23** | |

## 7. Day plan

| Day | Work |
|---|---|
| Tue 22/12 | Close Sprint 3, planning, Jira tasks, planning PR; M10 test data check + charter |
| Wed 23/12 | M10 story + P1 cases |
| Thu 24/12 | M10 Run #8, bugs, PR; LQ-90 + LQ-91 fixed (planned for 25/12) |
| Fri 25/12 | Performance + accessibility smoke (LQ-85); Newman in CI (LQ-86, planned until 26/12); LQ-103 + LQ-107 fixed and retested (planned for 26/12) |
| Sat 26/12 | Final regression Run #9 + Test Summary + Go/No-Go (LQ-87), prepared from 25/12 |
| Sun 27/12 | Sprint Review + retrospective (LQ-89); README, bug stories, readable CSV files (LQ-83) |
| Mon 28/12 | LQ-83 finished; go-public checks, landing page (LQ-84) |
| Tue 29/12 | Repo public (LQ-84); CV + mock interview 1 (LQ-88) |
| Wed 30/12 | Mock interview 2 (LQ-88); GitHub Release `v1.0.0`, sprint closed in Jira (last step of LQ-89) |

Order changed on 24/12 after a question from Thong (D62): LQ-85 and LQ-86 come before LQ-83, so the README is written once, with their results. Changed again on 25/12 (D66): everything ends on 30/12. And again on 25/12 (D67): LQ-87 and LQ-89 come before LQ-83, LQ-84 and LQ-88.

Cut order if late (updated 25/12, the first items are done): landing page → second mock interview. First plan: Newman in CI → performance smoke → M10 cases (keep the charter). Checkpoint on the evening of 24/12: M10 stops there, finished or not, so the portfolio keeps its days. The "Must" items are always kept.

## 8. Sprint Review (testing part, 26/12)

**Held:** Sat 26/12/2026, Thong + Claude, one day before the plan. Results: [S4-summary.md](S4-summary.md). The rows still open are filled on 30/12, when the sprint is closed.

| Planned | Points | Actual | PR |
|---|---|---|---|
| LQ-82 M10 Returns | 5 | Done 24/12: charter, rules D48–D50 and D52–D58, story LQ-99, 16 cases, Run #8 5P/11F, bugs LQ-90..98 and LQ-100 | #32 |
| LQ-85 Performance + accessibility smoke | 2 | Done 25/12: 5 of 7 criteria passed, bugs LQ-103..107 | #33 |
| LQ-86 Newman in CI | 3 | Done 25/12, one day early: red only for new failures (D64) | #34 |
| LQ-87 Final regression + Test Summary + Go/No-Go | 3 | Done 25/12, one day early: Run #9 12P/2F, No-Go for a release, Go for a demo (D68) | #35 |
| LQ-89 Planning, retrospective, `v1.0.0` | 2 | In progress: review and retrospective done, release on 30/12 | |
| LQ-83 README, bug stories, readable CSV files | 3 | Done 27/12: handover documents (D73, D74), README, 3 bug stories, 11 readable CSV files (D70), documents in English only (D71) | #37, #39 |
| LQ-84 Go public | 2 | In progress: history and screenshots checked 27/12, landing page built 28/12 (D51) | #40 |
| LQ-88 CV + 2 mock interviews | 3 | Not started | |
| **Total** | **23** | **13 done on day 5 of 9** | |

Not planned, but done: 4 bugs fixed in the Dev role (LQ-90, LQ-91, LQ-103, LQ-107; app PR #4 and #5) and confirmed in Run #9.

**Update 28/12:** 16 of 23 points are done in Jira. LQ-84 and LQ-89 are in progress, LQ-88 is not started. The Backlog has 54 open bugs: the 50 of the final report, and LQ-110 to LQ-113 found on 27/12.

**Sprint goal:** "M10 Returns P1 is tested" is met. "A recruiter can open the public repo" is not met yet (LQ-83, LQ-84).

## 9. Retrospective (26/12)

**Thong's answers** (translated from Vietnamese):

1. *What went well?* Sprint 4 was acceptable overall.
2. *What cost the most time?* Manual testing with unclear test data, and test cases that were not complete or did not fit the app (edge cases missing). We must first be clear with each other about what the FE, BE and DB of the app really have, and only then decide.
3. *What would you change?* Analyse every requirement clearly first, by exploring the web app, before designing test cases.

**What the project data says**

| Point | Evidence |
|---|---|
| Written cases find less than exploring | Only 23 of the 61 bugs are linked to a planned case in a run. In Sprint 4 it is 1 of 19: 9 came from the M10 charter, 5 from the performance and accessibility check, 4 from retests of fixes |
| Test data was unclear | Run #8: 5 of 16 cases had to be repeated. Run #9: 7 old cases still had old order codes, some cases said "SQL-1" without the query |
| The analysis was not shared | The mentor read the code and wrote a list of risks, but never showed one table of what the FE, BE and DB do for Thong to check. These are mentor mistakes, not tester mistakes |

**What to keep** (from the results): criteria and rules agreed before the test (D48–D58, D63); a fix is searched for in every place, not only the one in the report (LQ-103); known bugs are kept in a list, so CI turns red only for something new (D64).

**Actions**

| # | Action | Owner | From when | How we see it is done |
|---|---|---|---|---|
| 1 | Explore first: 45 minutes on the real app before any case is written (D69) | Thong | Next module | Notes of the charter exist before the CSV of the cases |
| 2 | Feature map: one table per function with FE, BE, DB, gaps and edge cases, checked by Thong (D69; template and example in the private playbook §2.1) | Claude writes, Thong checks | Next module | Thong agreed on it before the first case |
| 3 | Every edge case in the map gets a case, or a written reason why not | Claude | Next module | No empty cell in the last column of the map |
| 4 | Test data and full SQL inside each case, checked before the run is created (project rule 12) | Claude prepares, Thong agrees | Now | Step 1 of each case matches the database |

No new module is tested in this sprint, so actions 1–3 start with the next module (first in line: VNPay, Test Plan §4.2).
