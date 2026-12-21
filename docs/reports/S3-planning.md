# Sprint 3 — Planning & Discussion Record

**Sprint:** Sprint 3 "Automation & CI" · 18/12/2026 – 25/12/2026 · target tag `v0.3.0`
**Planning date:** Fri 18/12/2026 · **People:** Thong (Intern Tester and, for D26 only, Developer; final decision maker), Claude (Test Lead + PO, Mentor)
**Purpose of this file:** evidence of what we planned, discussed and decided. The "Sprint Review" section at the end was filled on 21/12, when the sprint closed early (D46).

## 1. Inputs checked before planning

- QA repo: `main` at `62e099f` (PR #24), tags `v0.1.0`, `v0.2.0`. Not committed yet: O07 guard script, learning log D16 (evening) + D17, playbook 18/12 (go into the planning PR). `postman/environments/Line_local.environment.yaml` now holds a real secret written by Postman: never committed.
- App repo: `main` at `0fc5394`. D26 fixes merged: PR #1 (LQ-61, LQ-55, LQ-56), PR #2 (LQ-35, LQ-65), PR #3 (LQ-30, migration `20261218070929_add_password_changed_at`, applied to local `linea_test` only).
- Jira: Sprint 2 completed (24/24 points). Sprint 3 "Automation & CI" created 18–25 Dec, empty. Open bugs: 27 (31 at Sprint Review 2, minus 5 fixed critical bugs, plus LQ-66; LQ-65 was opened and fixed in S3). **No critical bug open.**
- Qase (Free plan): 118 cases, Run #1–#5. Regression cases LINEA-161..165 never run. Runs are deleted automatically after the plan's retention period, so every run is exported to the repo the same day.
- Sprint 2 results: `docs/reports/S2-summary.md` (No-Go: 5 critical bugs). Carry-over list: S2-planning §8.
- Test Plan v1.3 §4.1 / §11: Sprint 3 = Playwright + CI, `v0.3.0`; Sprint 4 (26–31/12) = portfolio, `v1.0.0`.

## 2. Gaps found (plan vs reality)

| # | Gap | Resolution |
|---|---|---|
| 1 | D26 fix work (about 1.5 days) is not a Jira item, so velocity would hide it | New task, 3 points, already Done (D30) |
| 2 | Fixed bugs have only Postman/UI evidence, no Qase result; LINEA-161..165 never run | Run #6 confirmation + regression (first item of the sprint) |
| 3 | LQ-65 (found while retesting LQ-35) and LQ-31 AC7 have no Qase case | Add 2 cases before Run #6 |
| 4 | CI needs the app running, but the app is in a separate private repo | Option A (D28) |
| 5 | Test Plan S3 lists a performance smoke and an "AI QA harness" on top of Playwright + CI + M9 | Performance smoke → S4 (D29); AI QA harness → S4, optional (D33) |
| 6 | New column `passwordChangedAt` exists only in `linea_test`; the demo DB (Neon) has not been migrated | Risk R4; only Thong decides when to run `prisma migrate deploy` on Neon |
| 7 | Access tokens of a deactivated user (`isActive = false`) are probably still accepted for up to 15 min (the middleware does not check it) | Check with one API request in Run #6; log a bug if confirmed |

## 3. Discussion and decisions

| ID | Date | Topic | Options discussed | Decision | Decided by |
|---|---|---|---|---|---|
| D27 | 18/12 | Capacity 19–25/12 | (A) every day incl. weekend and 24–25/12, 5 h/day · (B) named days off | **(A)**: 7 days × 5 h ≈ 35 h ≈ 14–17 points | Thong (1A) |
| D28 | 18/12 | Where CI runs the app for E2E tests | (A) QA repo workflow checks out the private app repo with a read-only token, starts Postgres as a service container, migrates + seeds, starts backend + frontend, then runs Newman + Playwright · (B) Playwright tests live in the app repo and run in its CI | **(A)**: the portfolio repo shows the whole pipeline; about half a day more setup | Thong (2A) |
| D29 | 18/12 | Performance smoke (Lighthouse + k6) | (A) move to Sprint 4 · (B) keep in S3, cut M9 | **(A)** | Thong (3A) |
| D30 | 18/12 | Counting the D26 fix work | Not tracked vs Jira task | **Jira task, 3 points, Done** (5 critical bugs + LQ-65) so the S3 velocity is honest | PO |
| D31 | 18/12 | LQ-66 (order empties the whole server cart, multi-tab) | Fix now vs Backlog | **Backlog, not fixed in S3**: D26 limit already reached (LQ-65 was an extra bug); sev-minor | PO |
| D32 | 18/12 | Migration on the demo DB (Neon) | Run now vs before the demo | **Not now.** Thong runs `prisma migrate deploy` on Neon himself before any demo on Neon (Sprint 4). No test or migration from the mentor touches Neon | Thong (production rule) |
| D33 | 18/12 | "AI QA harness" (Test Plan §7.6) | S3 vs S4 | **S4, optional**, only if the portfolio work leaves time | PO, to confirm at Review 3 |
| D34 | 18/12 | Run #6 scope (LINEA-161..165 belong to bugs that are not fixed, so they are not regression) | (A) confirmation 7 (LINEA-123, 146, 147, 182, 185 + 2 new) + regression by impact analysis of the D26 code changes (LINEA-141, 144, 154, 181, 184, 186) + LINEA-161, 164, 165 as "still open" checks; 162, 163 Not run (they change admin data) · (B) old plan · (C) confirmation only | **(A)** | Thong |
| D35 | 18/12 | When an admin locks a customer account (`isActive = false`) | (A) the lock works at the customer's next action · (B) accept up to 15 min until the access token expires | **(A)**: a lock is used to stop fraud, so it must work at once. Checked in Run #6; a bug is logged if the old token still works | Thong (PO rule) |
| D36 | 19/12 | Vietnamese tester notes in committed Qase run exports are translated by `tools/translate-qase-notes.py` with a reviewed glossary (75 rows); raw `qase-export/` untouched; from now on Passed steps have no comment and Failed Actual is English | Thong (card) |
| D37 | 19/12 | M9: admin cancels an order that is already SHIPPING | (A) not allowed (current code) · (B) allowed | **(A)**: cancel only up to PACKAGING; after that the return flow (M10) applies | Thong (PO) |
| D38 | 19/12 | M9: admin picks a wrong status by mistake | (A) no step back, admin writes a note · (B) allow one step back | **(A)** for S3; a step-back feature is an improvement idea, not a bug | Thong (PO) |
| D39 | 19/12 | M9: customer cancels while admin confirms the same order (race) | (A) first action wins, the other gets "order was updated, reload" · (B) admin always wins | **(A)**: an order cancelled with stock returned must never come back as Confirmed | Thong (PO) |
| D40 | 20/12 | M9: customer cancels an order that the shop already CONFIRMED | (A) admin gets a notification · (B) only when cancelled during PACKAGING (current code) | **(A)**: the shop has started work on the order | Thong (PO) |
| D41 | 20/12 | M9: payment label of a cancelled COD order (shows "Chờ thanh toán") | (A) wrong, must show cancelled / nothing to collect · (B) accept | **(A)** | Thong (PO) |
| D42 | 20/12 | M9: guest order delivered or cancelled | (A) send the email to the address typed at checkout · (B) no email | **(A)** (code only emails account orders → check in M9 run) | Thong (PO) |
| D43 | 20/12 | M9: customer cancels an order that used a voucher | (A) the voucher use is returned, the code can be used again · (B) the use is lost | **(A)** | Thong (PO) |
| D44 | 20/12 | Max length of the "Lý do khác" cancel note: (A) 200, as the UI counter shows · (B) 300 | **(A)** | Thong (PO) |
| D45 | 21/12 | LQ-70 CI scope tonight | (A) Playwright only gates PRs · (B) add Newman as report-only job | **(A)** (Newman collections are red by design on open bugs LQ-46/47/48/62/63/64 → Sprint 4) | Thong |
| D46 | 21/12 | Close Sprint 3 early (all planned work done 21/12) | (A) close tonight, Sprint 4 from 22/12 · (B) keep the sprint open until 25/12 | **(A)**: goal met; Sprint 4 gets 10 days instead of 6 | Thong |

## 4. Sprint goal

Prove that the critical fixes hold and stop them from breaking again: confirmation + regression run on the fixed bugs, Playwright E2E tests on the 5 fixed flows, Newman + Playwright running in GitHub Actions on every push; M9 Order status P1 tested.

## 5. Sprint backlog

Parent epic: "Sprint 3 – Automation & CI" (key added when created).

| Jira | Item | Points |
|---|---|---|
| new | [Dev] Fix the 5 critical bugs (D26): LQ-61, LQ-55, LQ-56, LQ-35, LQ-30 (+ LQ-65) | 3 (Done) |
| new | [Regression] Run #6: confirmation of fixed bugs + regression LINEA-161..165 + Newman rerun | 2 |
| LQ-19 | [M9] Order status: story, state transition design, P1 cases, Run #7 | 5 |
| new | [Automation] Playwright setup (POM) + 5 critical E2E flows | 5 |
| new | [CI] GitHub Actions: app + Postgres service, Newman + Playwright on every push | 3 |
| new | Sprint Review 3 + Test Summary S3 + Test Plan update + `v0.3.0` | 2 |
| | **Total** | **20** (17 open) |
| — | Performance smoke (Lighthouse, k6) | moved to Sprint 4 (D29) |
| LQ-66 | Order empties the whole server cart | Backlog (D31) |

Playwright flows (from the fixed bugs, so each one is also a regression test):

1. Sign in / sign out, and the old session is refused after a password change (LQ-30)
2. Cart is cleared on sign-out and restored on sign-in, with no doubling after reload (LQ-35, LQ-65)
3. Guest checkout COD, shipping fee 30,000 decided by the server (LQ-61)
4. Percentage voucher capped by its maximum discount (LQ-55)
5. Fixed voucher larger than the subtotal: total = shipping fee only (LQ-56)

## 6. Day plan

| Day | Jira | Work | Output | Est. |
|---|---|---|---|---|
| Fri 18/12 | — | D26 fixes (done, morning); Sprint 3 Planning; Jira epic + tasks; planning PR | this file, PR `docs/S3-planning` | 5 h |
| Sat 19/12 | Run #6 | 2 new cases (LQ-65, LQ-31 AC7); test-data readiness (rule 12); Run #6 in Qase: cases linked to fixed bugs (LINEA-123, 146, 147, 182, 185 + new) and LINEA-161..165; Newman Cart/Checkout/Voucher rerun; `isActive` check (gap 7); export; PR | Run #6 export, Newman reports | 5 h |
| Sun 20/12 | LQ-19 | M9 step 0: risk table from code (8 statuses in the enum vs 6 in the docs), ≤ 5 A/B questions, story, state transition diagram/table | Jira story, state table | 5 h |
| Mon 21/12 | LQ-19 | M9 P1 cases (valid + invalid transitions) → Qase import → Run #7 → bugs → PR | Run #7 export | 5 h |
| Tue 22/12 | Playwright | Playwright (TypeScript) setup in `e2e/`, POM, test data via API/SQL; flows 1–2 | green local run | 5 h |
| Wed 23/12 | Playwright | Flows 3–5; HTML report; PR | 5 flows green | 5 h |
| Thu 24/12 | CI | GitHub Actions workflow (D28): token secret, Postgres service, migrate + seed, start app, Newman + Playwright, upload reports | green pipeline | 5 h |
| Fri 25/12 | Review 3 | Sprint Review 3: S3 summary, §8 of this file, Test Plan update (§13.4) + .docx, Jira export, tag `v0.3.0`, complete sprint | `S3-summary.md`, Test Plan v1.4 | 5 h |

Cut order if late: Playwright flow 5 → M9 P1 reduced to valid transitions only → Newman step in CI. Run #6 and the CI pipeline with at least one Playwright flow are always kept.

## 7. Risks

| ID | Risk | Mitigation |
|---|---|---|
| R1 | CI setup takes longer than planned (private repo token, seed data, app start-up) | Day 24/12 is reserved for it; fallback: Newman only in CI and Playwright run locally |
| R2 | Emails (verification, reset) cannot be sent in CI (no SMTP) | E2E tests use seeded, already verified users; the reset-password flow stays manual/Postman |
| R3 | Test data drift between runs (stock, quantities, passwords) | Rule 12 readiness check before each run; Playwright creates its own data through the API |
| R4 | Demo DB (Neon) not migrated (`passwordChangedAt`) → every signed-in request fails on Neon | D32: Thong migrates Neon before any demo; noted in app PR #3 |
| R5 | Playwright and CI are new skills | Mentor drafts code, Thong runs and reviews; one flow fully explained before the next |

## 8. Sprint Review (21/12, closed 4 days early)
**Held:** Mon 21/12/2026 evening, Thong + Claude. Results: [S3-summary.md](S3-summary.md).

| Planned | Points | Actual | PR |
|---|---|---|---|
| LQ-67 Fix 5 critical bugs (D26) | 3 | Done 18/12 (app PR #1–#3) + LQ-65 | app repo |
| LQ-68 Run #6 confirmation + regression | 2 | Done 19/12: 13P/3F/2S, all fixed bugs confirmed, Newman rerun, new LQ-72, LQ-73 | #26 |
| LQ-19 M9 Order status | 5 | Done 21/12 (plan 20–21/12): charter, D37–D44, story LQ-80, 17 cases, Run #7 13P/4F, bugs LQ-74..79, 81 | #27 |
| LQ-69 Playwright POM + 5 flows | 5 | Done 21/12 (plan 22–23/12): 8 tests, 19/19 × 3, root cause of LQ-51 | #28 |
| LQ-70 CI GitHub Actions | 3 | Done 21/12 (plan 24/12): Playwright only (D45), 8/8 green in CI | #29 |
| LQ-71 Sprint Review 3 | 2 | Done 21/12: S3 summary, Test Plan v1.4, Jira export, tag `v0.3.0` | #30 |
| **Total** | **20** | **20 done in 4 days** (velocity 20 pts / 4 days, capacity 5 h/day + evening sessions) | |

**What went well**
- Fixing the critical bugs ourselves (Dev role) and confirming them in Run #6 turned the S2 No-Go into "no critical bug open" in two days.
- Each Playwright flow is a fixed critical bug, so the E2E suite is also the regression net for D26; it now runs on every push.
- Charter → PO decisions → story → cases worked again for M9: 7 new bugs, 6 of them found before the first test case was written.

**What to change (Sprint 4)**
- Mentor errors cost reruns: 2 wrong expected results in M9 (banner, 300 vs 200), slug not filled before the first Playwright run, a git command from the mentor's shell left `.git/index.lock`. Rule: mentor reads the screen/FE limit first, fills data before handing over, never runs git on the device.
- Record real values in data-check comments (LINEA-231 had to be rebuilt from SQL history).
- Local stock of VTB-001-36-SILV drains with every E2E run (−3); refill through admin Kho hàng and log it.

**Carry-over to Sprint 4 (22–31/12):** Newman in CI as report-only (D45) · performance smoke (D29) · portfolio README/CV + make the repo public (history scan for emails/secrets first) · M10 Return (order ORD-20261219-011 kept for it) · regression cases for LQ-58, 59 · Neon migration before any demo (D32) · app lock-file debt (frontend `npm ci`).
