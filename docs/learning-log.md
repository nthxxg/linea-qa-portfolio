# Learning Log

## D0 · 01–02/12/2026
- Done (LQ-9): Git, SSH and GitHub CLI; this repository with a protected `main`; Jira (4 epics, 4 sprints, 10 tasks); Qase project LINEA (7 suites); the app runs on the test database `linea_test`
- Tests: a direct push to `main` is refused (GH013), passed. Smoke test of the home page, admin sign-in and add to cart, passed
- Found: no app bug. One setup problem: the branch rule has no effect while the repository is private
- Learned: check the behaviour, not the status ("rule created" does not mean "rule works"); epic, sprint and task are different things; adding a task to a running sprint is a scope change; tests need their own database, because they destroy data and must be repeatable; a smoke test shows that a build is stable enough for deeper testing
- Problems: repository first created as private, a wrong `git stash pop` command
- Next: testing fundamentals (LQ-13)

## D1 · 02/12/2026
- Done (LQ-13): the 7 testing principles, the test process (STLC) and defect clustering, applied to Linea; Jira key changed from `LQA` to `LQ`
- Found: the app repository has only one placeholder test file. Past fixes are concentrated in the money logic: price, checkout, voucher, revenue
- Learned: error, defect, failure and root cause are different; a tester reports the failure and does not guess the line of code; never say "there are no bugs", say "in this scope no S1 or S2 defect was found"; numbers need clean data and a stated limit; expected results come from the requirements, not from the source code
- Problems: a test commit reached `main` by mistake and was cleaned up in PR #2
- Changed: more practice, less theory: user stories, boundary and negative cases, bug reports, Postman, SQL, basic Playwright
- Next: review the user stories of M1 Auth and send questions

## D2 · 03/12/2026
- Done: LQ-15 Test Plan v1.0.1 + templates (PR #5) · LQ-14 M1 static review, story v1.1 (PR #6) · LQ-23 working model v4 (PR #7) · Jira re-plan Sprint 1
- In progress: LQ-14 M1 test design – 62 cases drafted (W1), not yet reviewed/imported
- Learned: 6 standard questions to make a requirement clear · one source of truth (Qase and Jira) · CSV import vs export · stash before creating a branch
- Blockers: none
- Tomorrow: review + import M1 into Qase, Run #1

## D3 · 04/12/2026
- Done: Run #1 M1 Auth P1 – 15/23 executed (US-M1-01 Register, US-M1-02 Sign in/out)
- Findings: 3 bug candidates (B1 403 vs 401 EMAIL_NOT_VERIFIED · B2 FE wrong message for disabled account · B3 stack trace in API error) – pending confirmation; 71/73 to retest (possible data issue)
- Learned: test data placeholder vs env var · end-to-end via UI (FE/BE layer via Network) · Gmail +alias, no DB delete mid-run · 1 expected point off = Failed
- Blockers: none
- Tomorrow: clean test data, retest, run US-M1-03 (6 cases), log bugs in Jira, complete Run #1

## D4 · 05/12/2026
- Done: Run #1 M1 Auth P1 – 23/23 (14 Passed, 9 Failed); 6 bugs in Jira LQ-25..LQ-30, linked to Qase defects
- Learned: Retest ≠ result; 1 bug = many failed cases; Jira bug vs Qase defect; labels for severity
- Tomorrow: export M1 CSV + PR (LQ-20), start M5 Cart

## D5 · 06/12/2026
- Done: M1 exports + PR #10 merged, LQ-14 Done; M5 risk review (R1–R7); story LQ-31 "Add product to cart" (7 AC)
- Learned: docs are only one test oracle; Scrum story template (As a / I want / so that + Given/When/Then); ask before writing AC
- Tomorrow: stories US-M5-02 (change qty/remove), US-M5-03 (cart across sign-in); test cases for LQ-31

## D6 · 07/12/2026
- Done: PR #11 (D5 log); M5 stories LQ-31/33/34 + bug LQ-32; exploration + SQL found 3 cart sync issues; 24 P1+P2 cases in Qase (LINEA-125..148); Run #2 P1 executed 14/14
- Learned: SQL to find the failing layer (UI vs DB); shift-left; test data sheet; reset data before a run; fix "src refspec" push error
- Tomorrow: log bugs from failed cases, export Run #2 + PR, P2 if time allows

## D7 · 08/12/2026
- Done: M5 Run #2 P1 final (retest 126 passed, 147 failed); 4 cart bugs LQ-35..LQ-38 linked to Qase defects; PR #12 (Run #2 + repository export); regression case LINEA-149
- Learned: read results from the run export; Blocked vs Failed; one root cause = one bug; regression case for exploratory bugs
- Decision: Sprint 1 ends 10/12; M6/M8/M9 (LQ-17/18/19) moved to Sprint 2
- Tomorrow: Run #3 M5 P2, close LQ-16

## D8 · 09/12/2026
- Done: Jira Sprint 1 cleaned (end 10/12 11:59 PM, new goal, LQ-17/18/19 to Sprint 2); M5 Run #3 P2: 11 cases, 9 passed, 2 failed (LINEA-142 -> LQ-37, LINEA-149 -> LQ-38), no new bugs; repository export now 25 cases
- Learned: a regression case catches its bug again (LINEA-149 -> LQ-38); one root cause = link the existing bug, not a new one; gray-box: UI and DB quantities can differ
- Tomorrow: LQ-20 Web GUI checklist, LQ-21 Sprint Review + Test Summary Report

## D9 · 10/12/2026
- Done: Web GUI checklist (EN) + bugs LQ-39..41; Sprint Review 1: S1 test summary (48/87 run, 55%; 30 passed, 18 failed), defect severity (2 critical, 6 major, 6 minor), Test Plan v1.2 aligned with reality, Jira bug export (PR #15, #16); tag v0.1.0; Sprint 1 completed in Jira
- Learned: DevTools fonts check; "allowed?" checklist items are facts; squash merge vs git branch -d; local vs remote branches; open bugs go to Backlog, not the next sprint
- Blockers: none
- Tomorrow: Sprint 2 planning, start M6 Checkout (LQ-17)

## D10 · 11/12/2026
- Done: Sprint 2 Planning – scope (M6, M8, API in Postman, traceability; M9 moved to Sprint 3), 23 story points, sprint goal; planning record docs/reports/S2-planning.md
- Learned: carry-over needs re-planning, not stacking; story points to measure velocity; sprint goal over ticket list
- Tomorrow: M6 Checkout step 0 (risk table + 45' exploratory charter)

## D11 · 12/12/2026
- Done: M6 step 0 risk table (code review), 45' exploratory charter, story LQ-45 (7 AC), bugs LQ-46/LQ-47, 11 P1 cases LINEA-150..160, Run #4 M6 P1: 8 passed / 3 failed
- Learned: exploratory testing finds what code reading cannot (UI message "Validation failed"); trim-then-check rule; BVA 9/10/11 digits; keep test data, compare before/after with SQL
- Tomorrow: classify 157, PR test/LQ-17-m6-run4, start M8 voucher decision table

## D12 · 13/12/2026
- Done: classified case 157 (no trim, LQ-48); exploratory session #2 (E1–E4): bugs LQ-49 (sale price cannot be removed), LQ-50 (deleting a variant orphans cart rows and unlinks orders), LQ-51 ("Tạm tính" shows total), LQ-52 (out-of-stock size looks available); LQ-47 widened to every required field (sev-major); 5 regression cases LINEA-161..165; full Qase repository export (103 cases); Day plan v2 (5 h/day)
- Learned: data testing – ask "where did this row come from?" (cuid ids hold a timestamp); a workaround (delete + re-create variant) can hide a second bug; bugs have no parent epic, label = module where the bug lives; Qase CSV steps must be JSON strings
- Tomorrow: M8 Voucher – risk table, questions, story, decision table, P1 cases

## D13 · 14/12/2026
- Done: PR #19 (playbook, LQ-53); M8 Voucher (LQ-18): risk table from code, exploratory charter (2 real orders), story LQ-54 (7 AC), decisions D17–D22, 15 P1 cases LINEA-181..195, Run #5 M8 P1: 11 passed / 4 failed; bugs LQ-55..60 (2 critical: % cap ignored, fixed voucher > subtotal); Qase repository export (118 cases); PR #20 merged; Sprint 2 at 14/24 points
- Learned: expected result = the behaviour the app must have, not its current behaviour (case 194); UI and DB can agree and still both be wrong, the oracle is what the customer was promised; read Payload/Response in DevTools to split FE from BE; a bug seen again = link the existing bug + comment, not a new ticket; test data and full SQL belong inside the case; severity (impact) vs priority (urgency)
- Tomorrow: LQ-42 API tests part 1 in Postman (M1/M5, M8 per-user limit and scope)

## D14 · 15/12/2026
- Done: LQ-42 API part 1 in Postman (collections "Linea API – Auth" 12 requests, "Linea API – Cart" 9 requests, environment Line_local; Postman connected to Git, files in `api/`). Confirmed the layer of 9 Sprint 1 bugs: BE = LQ-25, LQ-27, LQ-28, LQ-30 (old access token valid up to 15 min after reset), LQ-38 (addToCart checks only the new quantity); FE = LQ-26, LQ-32, LQ-36, LQ-37. Cart run: 13 tests, 10 passed / 3 failed (all real bugs). "Confirmed by API" comments on the 9 bugs
- Learned: REST + parts of an HTTP request/response; 401 vs 403; assert the reason (code/message), not only the status (false pass on a malformed body); check the API contract before calling a 404 a bug; never let AI "fix" a test expectation to match a bug; status colour is not the test result; one bug can turn several tests red (cascading failure); API returns a code ("White Gold"), the UI must show the label
- Observations (not logged yet): error bodies include `stack` with local paths (NODE_ENV=development); unverified sign-in returns the full email in `meta`
- Tomorrow: LQ-42 part 2 – M6 (shippingFee sent by client, guest without email, stack trace), M8 per-user limit and category scope, RBAC/IDOR, Newman HTML report, PR

## D15 · 16/12/2026
- Done: LQ-42 API part 2. New Postman collections "Linea API – Checkout" (9 requests) and "Linea API – Voucher" (15 requests). Newman HTML reports in `evidence/LQ-42/` (Cart 13 assertions / 3 failed, Checkout 17 / 6, Voucher 23 / 8, all as predicted). Layer found: BE = LQ-46, LQ-47, LQ-48, LQ-55, LQ-56, LQ-57; FE = LQ-60 (BE refuses the code below the minimum). Security checks passed: IDOR (another user's order gives 404), RBAC (customer gets 403 on the order list and on voucher create). New bugs: LQ-61 shipping fee taken from the request (critical), LQ-62 guest order without email (major), LQ-63 guest bypasses the per-customer voucher limit (major), LQ-64 voucher category/product limits never checked (major). "Confirmed by API" comments on LQ-46/47/48 and LQ-55/56/57/60; LQ-60 retitled [Voucher][FE]. CLAUDE.md rule 12 (test data readiness). Script `tools/postman-yaml-to-v21.py` (Postman v12 Git YAML to v2.1 JSON for Newman)
- Learned: parameter tampering (the client sends the shipping fee); IDOR and RBAC checks; a control test (green) proves the BE is right, so the bug is in the FE; a green test is valid only with the right reason (read the message); check test data before every run and keep extra for a retest (need × 2 + 1); never edit data to fit a test, log every data change; stop the run when setup fails; errored (request not sent) is not failed; hide passwords and tokens in reports
- Environment changes today (test DB, local): product "Bông tai Vàng Trắng Ý 75% 18K" price/sale changed to 890,000/800,000 by mistake, restored to 8,900,000/8,000,000; variant BT-Piper-Hoop-WHIT stock refilled to 5 several times; VTB-001-36-SILV stock 1 → 9 (now 5); test orders ORD-20261216-011..015, 022..025, 026..034; test vouchers QA_API_PCT_* / QA_API_FIX_* switched off by V12. One Voucher run got 401 on admin calls; not reproduced
- Tomorrow: LQ-43 traceability (M1 + M5), LQ-44 Sprint Review 2 (update Test Plan, S2 summary)

## D16 · 17/12/2026
- Done: LQ-43 traceability matrices for M1, M5, M6, M8 generated from the Qase exports (`tools/build-traceability.py`, PR #23): AC coverage M1 20/20, M5 20/21 (LQ-31 AC7 has no case), M6 7/7, M8 7/7; defect matrix 31 bugs, 10 found outside Qase cases. LQ-44 Sprint Review 2: Jira bug export with Labels, 10 bug labels fixed in Jira first (module labels, LQ-39/40/41 back to sev-minor), S2 Test Summary (26 run, 19 passed / 7 failed; 17 new bugs: 3 critical, 10 major, 4 minor), S2-planning §8 + D23–D25, Test Plan v1.3 section by section + .docx, playbook, PR template; Sprint 2 closed 24/24 points, tag v0.2.0
- Learned: traceability matrix forward (AC → case → result → bug) and backward (bug → source); 100% AC coverage is not enough testing (critical LQ-30 traced to a business rule only); Sprint Review (product, numbers, Go/No-Go) vs retrospective (way of working); report figures are only as good as the Jira data, so check labels when a bug is created; a filter chooses rows, a column chooses fields
- Done (evening, Dev role, decision D26): fixed LQ-61, LQ-55, LQ-56 in the app repo (server-side shipping fee, one voucher discount function; app PR #1) and confirmed them with Postman Checkout 10/7 and Voucher 19/4 (all remaining reds are open bugs) plus the UI (QA_PCT50 total 780,000; QA_FIX1M total 30,000). Started LQ-35 (cart kept after sign-out)
- Learned: confirmation testing (the fixed bug) vs regression testing (nothing else broke); a red test can be a test-data problem (O07 sent an empty `otherOrderId`), so a guard script now stops it; Dev role kept to a hard limit (5 bugs, half a day each)
- Tomorrow: finish LQ-35, then LQ-30, then Sprint 3 planning (M9 Order status, regression after fixes, Playwright + CI), record in `docs/reports/S3-planning.md`

## D17 · 18/12/2026
- Done: LQ-35 fixed and verified (app PR #2): the local cart is cleared on every sign-out path, the server cart is kept. The retest found three bugs that the old behaviour had hidden, all fixed under LQ-65: GET /cart returned an array but the FE read `.items` (cart never restored, error swallowed); restoring the cart echoed back as POST /cart (+1 per sign-in); every reload pushed the user's own cart again (server quantity doubled 1 → 2 → 4 → 8). Fix tracks the cart owner; unit test `useCartSync.test.ts`. Multi-tab exploratory test found LQ-66 (placing an order empties the whole server cart, including items added in another tab; reproduced with Network + SQL, sev-minor). LQ-30 fixed and verified (app PR #3): new column `users.passwordChangedAt` (migration on local `linea_test` only), old access tokens get 401 after a password reset or change (Postman A10 200 → A11 401 → A12 401), field hidden from API responses. D26 done: 5 critical bugs + LQ-65 fixed
- Learned: a fix can expose a masked defect, so retest across layers (UI + Network + DB); test sync features repeatedly (reload ×3, sign in twice) to prove they are idempotent; a green check after a red setup step proves nothing (A10 400 made A11 200 meaningless); JWT access tokens are stateless, so blocking them needs a server-side check (iat vs password change time); a DB error must not look like "session expired"; a new schema column is a deploy step for every other database
- Environment changes (test DB, local): qa_a password reset again (new value kept by Thong, Postman env updated); qa_a cart quantity grew to 8 during the LQ-65 retest, set back to 1 in the UI; order ORD-20261218-001 (qa_05, LQ-66 repro) reduced stock of the ordered item; migration `20261218070929_add_password_changed_at` applied to `linea_test` only (not Neon)
- Tomorrow: Sprint 3 planning record, Run #6 confirmation + regression, then Playwright setup
- Done (evening, LQ-68 Run #6 start): decisions D34 (Run #6 scope: confirmation 7 + regression picked by impact analysis + "still open" checks for LINEA-161, 164, 165; 162, 163 skipped) and D35 (an admin lock must work at the customer's next action); readiness SQL `sql/S3-run6-readiness.sql`; new cases LINEA-196 (LQ-65: cart restored once, no growth after reloads) and LINEA-197 (LQ-31 AC7 at API level, Postman C09); merged branches deleted (6 local, 8 remote); Newman Cart 15/3, Checkout 18/5, Voucher 23/4 (`evidence/LQ-68/`): fixed bugs LQ-61, LQ-55, LQ-56 stay green, every red is a known open bug (LQ-38, 46, 47, 48, 57, 62, 63, 64), no regression; Qase Run 6 created (18 cases): LINEA-197 Passed, 162 and 163 Skipped
- Learned: confirmation testing vs regression testing vs impact analysis (ISTQB 2.2.3); cases of unfixed bugs are not regression; known failures are the baseline for the next run; code that exists is not a feature until the UI calls it (the wishlist page and API exist, but no button adds to it); a Newman setup request that empties the cart changes the preconditions of the next UI case
- Environment changes (test DB, local, by Thong 18/12 20:10): stock BT-Piper-Hoop-WHIT 10 → 11, VTB-001-36-SILV 4 → 21 (readiness for Run #6); Newman orders ORD-20261218-002..010 then left BT 6, VTB 17; qa_a cart emptied by C08; test vouchers QA_API_PCT_/FIX_1797600718* switched off by V12
- Tomorrow (19/12, Qase down 15:00–18:00): Run 6 blocks A (146, 147, 144, 141, 196), B (154, 181, 182, 184, 185, 186), C (161, 164, 165), D (123 last), account lock check, export, Jira comments, playbook update, PR

## D18 · 19/12/2026
- Done: LQ-68 Run #6 finished. Qase Run 6 (18 cases): 13 Passed, 3 Failed (LINEA-161 → LQ-47, 164 → LQ-51, 165 → LQ-52, bugs not fixed yet, as expected), 2 Skipped (162, 163, D34). All cases of the fixed bugs passed (LQ-61, 55, 56, 35, 30, 65), new cases LINEA-196 and 197 passed. Exports: `evidence/qase-export/S3-regression_run6_qase-export.csv` + repository export 19/12. Jira: "Confirmed fixed in Run 6" on LQ-61/55/56/35/30/65, "Still reproduces" on LQ-47/51/52, LQ-60 Done (fixed as a side effect of the LQ-55 fix, manual check with QA_MIN1M). New bugs: LQ-72 (voucher-removed warning after a successful order, regression caused by the LQ-55 fix, sev-minor), LQ-73 (a locked customer keeps using the old access token up to 15 min, sev-major, PO rule D35). Decision D36: Vietnamese tester notes in committed run exports are translated with `tools/translate-qase-notes.py` + `tools/data/qase-notes-glossary.csv` (183 notes in 6 exports).
- Learned: grade a case against its own Expected; an anomaly outside it is a separate bug linked to the case (LQ-72). A correct fix can wake dormant code (the API now returns `minOrderValue`), so regression belongs around the changed code. A "blocked" result needs a control step right before (first lock check was inconclusive: the token had already expired; second check 201 → lock → 200 proved LQ-73). Read the message: "expired" is not "locked".
- Environment changes (test DB, local, 19/12): orders ORD-20261219-001..011 created by Run 6 (stock of VTB-001-36-SILV and BT-Piper-Hoop-WHIT used); LINEA-123 changed the qa_a password (new value kept by Thong; Postman and newman env to update); qa_05 locked at 08:32:20 UTC for the LQ-73 check, then unlocked by Thong, and its cart item (VTB-001-36-SILV x2) removed.
- Tomorrow: 20/12 M9 Order status step 0 (LQ-19, P1 only); extend the QA_* vouchers (they expire 21/12 00:00 VN) before Playwright on 22/12.

## D19 · 20–21/12/2026
- Done: LQ-19 M9 Order status. Charter (6 qa_a orders, branches A–E) → PO decisions D37–D44 in `docs/reports/S3-planning.md` → bugs LQ-74..79 → story LQ-80 (7 AC) → 17 P1 cases LINEA-215..231 (first import 198..214 deleted: test data rewritten per step, D-rule in CLAUDE.md rule 12). Qase Run 7: 13 Passed / 4 Failed after the LINEA-222 retest (216 → LQ-74, 221 → new LQ-81 guest gets no delivered email, 226 → LQ-76 + LQ-79, 228 → LQ-78). Exports `evidence/qase-export/M9-order_qase-export.csv` + `M9-order_run7_qase-export.csv`; traceability: LQ-80 AC 7/7 covered, 5 AC failed. "Reproduced in Run #7" comments on LQ-74, 76, 77, 78, 79.
- Learned: state transition testing finds bugs on the arrows nobody walks (FE menu offers a transition the BE forbids, LQ-74). Expected results must come from the screen under test and the FE limit (customer page has no cancel banner; note limit is 200, not the BE 300). Keep running steps after a non-blocking failure. A race test that passes 5/5 only shows the risky order was not seen (confirm and cancel landed ~20 ms apart, confirm first every time).
- Environment changes (test DB, local, 20–21/12): qa_a orders moved/cancelled by the charter (ORD-20261219-004, 008–012) and Run 7 (ORD-20261214-001..010, ORD-20261216-016/018/021/022/025/031/034, ORD-20261217-017/020, ORD-20261218-007/010, ORD-20261219-001); ORD-20261219-011 left in "Yêu cầu đổi trả" with a pending return request (for M10); new guest order ORD-20261220-001 (delivered) and qa_a order ORD-20261221-001 (cancelled, QA_ONCE); voucher QA_ONCE created via Postman (fixed 10,000, 1 use per customer, until 31/12); VTB-001-36-SILV stock 8 → 27 after all restocks.
- Tomorrow: 22–23/12 Playwright (LQ-69); extend or recreate the QA_* vouchers first (they expired 21/12 00:00 VN).

## D20 · 21/12/2026
- Done: LQ-69 Playwright (TypeScript) in `e2e/`: Page Object Model (Login, Header, Product, Cart, Checkout), fixtures, sign-in once and reuse the saved session (`storageState`), API helpers for setup and for the database truth (admin order API), network mock for the outside province service, README. Five critical flows from D26 = 8 tests: 1a sign in, 2 cart sign-out/restore (LQ-35, LQ-65), 3 guest COD shipping 30,000 (LQ-61), 4 percent voucher cap (LQ-55), 5 fixed voucher above subtotal (LQ-56), 1b old session ends after a password change (LQ-30, own project that runs last). 8/8 green, then flows repeated ×3: 19/19 green, 0 flaky (`evidence/LQ-69/README.md`). Decisions 1A (own account qa_pw), 2A (tests create and switch off their own vouchers), 3B (stock refilled by SQL), 4A (LQ-72 noted, not asserted), 5A (Chromium only). Finding: the order API has no `subtotal` field and both order detail pages print `totalAmount` as "Tạm tính" → root cause of LQ-51 in BE + FE (Jira comment).
- Learned: many red tests on one line = one cause (read `error-context.md` before touching code); strict mode is a guard, so make a locator precise (cart line by SKU) instead of `.first()`; test order is test data (a password change kills every saved session); `try/finally` cleanup keeps the DB clean even when a test fails; `--repeat-each` does not repeat dependency projects; an automated test can also discover a bug (NaN led to LQ-51's root cause); the HTML report shows typed values, so it is not committed.
- Environment changes (test DB, local, 21/12): new customer account `qa_pw` (signed up in the UI, email verified, password kept by Thong in `e2e/.env`); 18 orders by Playwright since 14:50 VN (guest + qa_pw, all PENDING); VTB-001-36-SILV stock 27 → 9; 16 vouchers `PW_PCT_*`/`PW_FIX_*` created and switched off by the tests; qa_pw password changed and restored by every LQ-30 run.
- Evening (LQ-70, pulled forward from 24/12): GitHub Actions workflow `.github/workflows/e2e.yml` runs the Playwright suite on every push/PR against a new Postgres 16; app repo checked out with a fine-grained read-only token (secret `APP_REPO_TOKEN`, expires 20/01/2027). Run 1 failed at frontend `npm ci` (app lock file out of sync) → `npm install` for frontend; run 2 green in ~2 min (PR #29).
- Decision D45: CI = Playwright only; Newman stays out (red by design on open bugs) → Sprint 4.
- Learned: CI is a clean machine every time; test data must be created by code (`ci/e2e-fixture.sql`) with a readiness check that stops the run; an install-step failure is an environment problem, not an app bug.
- Environment changes: CI database only (throwaway, per run). Local `linea_test` unchanged by CI.
- Evening (LQ-71, Sprint Review 3): sprint closed 4 days early (D46), 20/20 points. `docs/reports/S3-summary.md` + `S3_test-summary.csv` + `S3_defect-severity.csv`, Sprint Review in `S3-planning.md` §8, Test Plan v1.4 (+ .docx), Jira export `bug-reports/jira-export_S3.csv` (42 bugs, 35 open, 0 critical). Tag `v0.3.0`.
- Learned: a sprint can close early when the goal is met; the review still checks the plan section by section (Test Plan §13.4) and the Jira labels before the export.
- Tomorrow: Sprint 4 planning (22–31/12): portfolio + public repo, Newman in CI, performance smoke, M10 exploratory; refill VTB-001-36-SILV local stock (9) via admin Kho hàng.

## D21 · 22/12/2026
- Done: Sprint 4 planning (`docs/reports/S4-planning.md`): full M10 + portfolio (D47), M10 rules D48–D50 (return within 7 days, refund never above what was paid, shipping fee not refunded), 23 points; Test Plan v1.4.1; playbook checked from 13/12 to today, missing S3 case studies added (LQ-69, LQ-70, LQ-71)
- Learned: a planning needs a cut order and a checkpoint, not only a task list; two pages of the same site can promise different things (7 vs 30 days for returns), so the PO decides first, then the wrong page becomes the bug
- M10 step 0 (LQ-82): PO rules D52–D56; charter branch A done on ORD-20261219-011: the approve form proposes 830,000 (shipping included, against D50); approved with 500,000, refunded 800,000 by bank transfer, order "Đã trả hàng", 2 emails with the right amounts. The over-limit check moved to branch B: 500,000 was typed instead of 5,000,000
- Charter branch B done on ORD-20261214-005 (customer paid 430,000): approved with 5,000,000 and refunded 600,000, never blocked (against D49); a second request after the rejection was accepted (against D54); the customer page does not show the rejection reason (only the email does). Stock 27 → 29 after both refunds, so the damaged item of ORD-20261219-011 went back on sale (against D55).
- Charter branch C done on ORD-20261214-001: empty and spaces-only reason blocked with "Vui lòng nhập lý do đổi trả."; after a sent request the customer page keeps "Đã giao" and the "Yêu cầu đổi trả" button until a reload; refund from an old admin tab after the cancel was refused, but only with "Có lỗi xảy ra, vui lòng thử lại"; order back to "Đã giao"; no notification for the customer on the site, only email (customer notifications are not built yet, says Thong: known limit, not a bug); the cancel sends the "không được chấp nhận" email right after the "đã được chấp nhận" one (both 15:08)
- Charter branch D on ORD-20261214-002 (voucher covered everything, customer paid 0): the "Yêu cầu đổi trả" button is there and the request is accepted (201), against D53; the admin approve form proposes 0 and its button is disabled, so the admin can only reject. Page still "Đã giao" after sending, same as branch C
- Charter branch E: Thong (PO) confirms 7 days is right; the 4 policy pages still have old text (30 days, and the Terms page says the customer pays the return shipping) → FE bug. 9 bugs logged: LQ-90..98 (LQ-90 refund above what was paid = critical); story LQ-99 (8 AC)
- Final SQL after the charter: stock 29 as expected (cancel and reject do not move stock), refund from the old tab really refused (ORD-20261214-001 still DELIVERED, PAID), voucher QA_PCT50 of ORD-20261214-005 still used (D56 passed). The cancelled request is stored as REJECTED. Decision D57: no new request after an admin cancel
- Run #8 prepared: 16 P1 cases for LQ-99 in `qase-import/M10-return_qase-import.csv`, one order per flow (ORD-20261212-002, -015, -016, -018, -019, -020, ORD-20261213-005, ORD-20261219-005; paid 0 = ORD-20261214-007). Agreed for M10-13 (D59): `deliveredAt` of ORD-20261212-020 and ORD-20261213-005 will be changed by SQL during the run; old and new values to be added here after the run
- Environment changes (test DB, local, 22/12): VTB-001-36-SILV stock 9 → 27 (+18 by Thong, before the M10 session); ORD-20261219-011 and ORD-20261214-005 refunded and closed; VTB-001-36-SILV 27 → 29. For Run #8: 8 orders moved to delivered; `deliveredAt` changed by SQL as agreed (D59): ORD-20261212-020 → 2026-12-15 15:28:07 UTC, ORD-20261213-005 from 2026-12-22 12:07:43 → 2026-12-15 14:57:07 UTC
- Run #8 (Qase, 19:09–22:32): 16 cases executed, 7 Passed / 9 Failed at first; 237, 238, 241 and 245 did not match the prediction, so they were checked against the export and the DB before any bug was logged

## D22 · 24/12/2026
- Done: Run #8 retest of LINEA-235, 237, 238, 241, 245 with new orders (ORD-20261219-002, -006, -007; ORD-20261213-005 for the API check). Final Run #8: 16 cases, 5 Passed / 11 Failed, the same as predicted before the run. One new bug: a STAFF user can refund money (LINEA-246 → LQ-100). LINEA-245 with a fresh token: another customer gets 404 on the return of an order that is not theirs, then 403 on the admin approve address (values confirmed by Thong)
- Done (evening): LQ-90 and LQ-91 fixed in the app repo (branch bugfix/LQ-90-refund-limit, Claude Code from a mentor prompt, plan and diff reviewed before the test): the API and both forms refuse any amount above "paid for the goods", D61 added for free-shipping vouchers. 8 manual checks passed (T1–T8, reported by Thong), API calls with 6 wrong amounts included. Two new bugs found on the way: LQ-101 (refunded amount missing on the request page), LQ-102 ("Hoàn tiền" on the order list says success but sends no refund)
- Learned: 401 means "who are you", 403 means "you are not allowed": a role test with an expired token has not tested the role yet; a result that does not match the prediction is checked first, a surprise Passed as much as a surprise Failed
- Learned (evening): a green message is only what the app says; the Network tab and the database show what it did
- Environment changes (test DB, local, 24/12): ORD-20261219-002 refunded 720,000 and ORD-20261219-007 refunded 750,001 (1 above the maximum, on purpose), ORD-20261219-006 return cancelled; VTB-001-36-SILV stock 30 → 32; ORD-20261212-014 delivered, returned and refunded 3,200,000; ORD-20261214-007 has a new pending request (paid 0); ORD-20261212-002 still approved at 1,600,001
- Tomorrow: merge the fix, README and 3 bug stories (LQ-83)

## D23 · 25/12/2026
- Done: LQ-85 performance + accessibility smoke. Plan built on the ISTQB CT-PT syllabus, 7 criteria approved before the run (D63). 5 of 7 passed: CLS, TBT, API p95 (about 15 ms with 10 virtual users), bad requests (0 of 1,800) and add to cart with the keyboard only. Failed: LCP on 3 pages (47.3 / 11.8 / 11.5 s, simulated slow 4G) and the accessibility score on 2 of 3 pages (86 and 83, 90 needed). Report: `perf/performance-report.md`. 5 bugs: LQ-103 (public API returns the cost price), LQ-104 (slow pages), LQ-105 (buttons without a name), LQ-106 (footer contrast), LQ-107 (public API lists hidden products)
- Learned: first check that a number can be trusted, then read pass or fail (k6 shows a green p95 even when the server is down); a fast API does not mean a fast page, because images decide what the customer waits for; read the content of a response, not only the status code
- Done: LQ-86 Newman in CI (PR #34). A GitHub job runs the Cart, Checkout and Voucher collections on a new database and is red only for a failure that is not a known open bug (D64). First run green in 1m 6s: 34 requests, 56 checks, 12 failed, all known. The log then showed 4 false green checks (O02, O03, O04, V10): they passed although the API answered 201. After the fix: 40 passed / 16 failed, the same 8 open bugs, no new bug
- Decided: LQ-103 and LQ-107 are fixed on 26/12 (D65); the sprint ends on 30/12 (D66)
- Learned (LQ-86): a green job does not prove that every check is right; check the status code first, then the error text
- Done (afternoon, Dev role, one day early): LQ-103 and LQ-107 fixed in the app repo (app PR #5, Claude Code; plan and code reviewed before the test). The same leak was in more places than the report said (product detail, related products, variants, materials, sizes, the customer's own orders), so the cost price is now hidden by default and only ADMIN and STAFF receive it. Manual checks T1–T4 passed. API (Newman) and E2E (Playwright) run again on the new app: both green
- Found in the retest: LQ-108 (public materials API shows data of hidden products, sev-major) and LQ-109 (customer can read the internal note of the shop, sev-minor). Both stay in the Backlog
- Done: first version of the README and 3 bug stories (LQ-83); final numbers on 28/12
- Learned (fix): confirmation test = the broken place works now; regression test = the other places still work. A merge in the app repo does not start the QA workflows: use Run workflow
- Environment changes (test DB, local): order ORD-20261225-001 placed and cancelled by qa_a, 1 item, stock goes back. k6 only reads the product list, and the CI jobs use their own database
- Decided (D67): the remaining work goes LQ-87 → LQ-89 → LQ-83 → LQ-84 → LQ-88
- Run #9 preparation: the data check found no usable delivered order and 2 expired vouchers. Thong moved the end date of QA_PCT50 and QA_SHIP to 31/12/2026 in the admin page and placed 6 COD orders as qa_a (ORD-20261225-002 to -007). Bracelet stock 32 → 23 (9 pieces ordered). 5 new cases written (LQ-58, LQ-59, LQ-103, LQ-107, refund of a free-shipping order)
- Done: Run #9, 14 cases, 12 passed / 2 failed (LQ-58 and LQ-59, open bugs, failure expected). LQ-90, LQ-91, LQ-103 and LQ-107 passed the retest and are Done in Jira. 7 old cases still had old order codes and were corrected in Qase before the run
- Environment changes (Run #9): 3 more orders, ORD-20261225-008 to -010. Orders -003, -004 and -010 refunded, -005 cancelled, -006 delivered with its return rejected, -002 left approved with 160,000 (typing error, case repeated on -010). Bracelet stock at the end: 23
- Done: final Test Summary `docs/reports/S4-summary.md`, traceability rebuilt (it now reads the regression runs too: AC 70/70 covered, 66 run)
- Learned (Run #9): a reused case needs new data inside the case itself; an expected failure is still a result to report; a pass rate says little without the list of open risks
- Corrected by Thong: the report called 69% a result of the whole project, but it only covers the cases we wrote. Counted from the app code: 6 of 13 modules have test cases, 23 of 55 pages were used in a test. A report must say what was not tested
- Decided (D68): No-Go for a real release, Go for a local portfolio demo
- Next: Sprint Review and retrospective (LQ-89)

## D24 · 26/12/2026
- Done: Sprint Review 4 and retrospective (LQ-89), `docs/reports/S4-planning.md` §8 and §9. The testing part of the sprint is finished one day early (13 of 23 points). Test Plan v1.5
- Retrospective (Thong): most time was lost on unclear test data and on test cases that missed edge cases. Next time: explore the web app and make every requirement clear before designing test cases
- Checked with the data: only 23 of 61 bugs were found by a planned case; exploring, API and performance checks and retests found the rest
- Decided (D69): explore first, then a feature map (FE, BE, DB, gaps, edge cases) that both agree on, then test cases
- Done (LQ-83): README and 3 bug stories with the final numbers; test case files rebuilt for readers (11 files instead of 27, one row per step); documents in English only, learning notes moved to a private folder (D70 to D72)
- Learned (LQ-83): GitHub ignores line breaks inside a CSV cell, so each step needs its own row; a file made for a tool is not a file made for a reader
- Done (LQ-83): handover set in `deliverables/`: Test Closure Report in Word, and Test Cases (158), Bug Report (61 bugs), Test Summary Report and GUI Checklist in Excel (D73, D74)
- Learned (format): reports are read from top to bottom, so Word or PDF fits. Test cases and bugs are lists that people filter, sort and update, so they are handed over in Excel
- Learned (handover): a project with a No-Go decision still hands over a result: what was tested, what is broken, what was not tested and what to do next. Published templates give the headings; the project data gives the content
- Next: publish both repositories (LQ-84)

## D25 · 27/12/2026
- Done (LQ-83): all 61 bugs of the handover Bug Report compared with the full Jira export. Title, severity, status and report date match. 36 missing priorities filled in (LQ-51 and LQ-52 set to P2 by Thong today), 9 descriptions corrected (LQ-25, 27, 35, 38, 46, 47, 51, 57, 64)
- GUI checklist 1.4.2 and 1.4.3 (image size) changed from Yes to No on Home, Category and Product detail: the check of 10/12 did not measure the images, LQ-104 did
- The handover shows the result of 25/12/2026. LQ-110 and LQ-111 were found on 27/12, so they are in Jira only
- Learned (LQ-83): a bug text written from memory of a run can differ from the ticket; compare it with the ticket before the report is handed over
- Found (product form, by Thong): the variant table has no price field, so gold and silver have the same price. A new base price (1,900,000 to 2,100,000) appears in the admin list, but the product page keeps the old one. Reported as LQ-112 and LQ-113, accepted for the demo (D75)
- Test data changed for this check: base price of "Nhẫn 09123123" set to 2,100,000, then back to 1,900,000
- Done (LQ-84, first check): text files in the history of all 48 commits searched for tokens, keys and database passwords, and the 5 screenshots in `evidence/d0` opened: no real secret found. gitleaks reports 1 finding, `Wrong-Pass-123`: an invented wrong password in the Postman request A02
- Test Plan: tool versions filled in, approved; no header, footer and page number on the table of contents pages
- Learned: ask what changes with each option of a product (price, sale price, weight, cost) before writing cases for it
- Next: publish both repositories (LQ-84)
