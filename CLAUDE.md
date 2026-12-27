# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A **QA portfolio** (public) for black-box testing of the Linea Jewelry e-commerce app, which lives in a separate repo: `nthxxg/linea-accessorize-jewelry` (React+Vite `frontend/` on :8080 · Express+Prisma `backend/` on :3001/api · PostgreSQL). To work with the app from here: `/add-dir ../linea-accessorize-jewelry`.

It is a 30-day learning project (01–31/12/2026): Claude acts as **Senior Test Manager + PO (Mentor)**, the user (Thong) is the **Intern Tester**. Test assets: `test-cases/` (readable CSV files generated from Qase, see its README), `evidence/qase-export/` (raw Qase exports), `bug-reports/` (Jira exports), `api/` (Postman), `e2e/` (Playwright), `perf/` (k6, Lighthouse), `sql/`; CI in `.github/workflows/` (`e2e.yml`, `api.yml`). Commands: `e2e/README.md`, `perf/performance-test-plan.md`.

## Source-of-truth docs (read before acting)

**Public documents in this repo (English only, rule set 26/12, Thong, D71):** `docs/01-test-plan.md`, `docs/reports/`, `docs/stories/`, `docs/clarifications/`, `docs/learning-log.md` (daily log), `docs/bug-stories.md`, `perf/`. UI labels of the app stay in Vietnamese inside quotes.

**Private learning notes (Vietnamese), in `../linea-private-archive/linea-qa/docs/`, never commit them here:**

- `TESTING-COMPASS.md`: master guide. §3 module and risk map, §5 naming and severity, §6 test environment, §8 Definition of Done, §12 templates (daily report, bug report, charter), §13 Git workflow.
- `FULLSTACK-TESTER-ROADMAP.md`: working model (§0) and the loop every module follows.
- `TEMPLATES.md`: column sets of the CSV files. `02-e2e-testing-playbook.md`: real process, mistakes, interview questions.
- `PROJECT-PLAN.md`, `MENTOR-HANDOFF.md`, `knowledge/`, `walkthroughs/`: history of the first weeks.

`docs/references/` is gitignored (copyrighted books): read only the specific chapter needed.

## Rules (from Compass §11 and roadmap v4)

1. One session = one Dx task from Compass §7.
2. **Working model v4 (AI-first, Roadmap §0):** Claude produces the artifacts (stories, clarifications, test cases as Qase-import CSV, Postman, SQL, Playwright, reports). The intern reviews, runs tests on the real app, confirms bugs and decides severity. A new technique gets a private walkthrough `W<n>-<topic>.md`: context → steps (commands/prompts) → why → real-project insight → what the intern must check → one interview question. Never log a bug the intern has not reproduced.
3. Tasks marked [Claude Code]: explain *why* before writing code, comment each block, end with 3 things to remember.
4. Always name the matching ISTQB CTFL v4.0.1 chapter. Reply in Vietnamese; write terms as `English (Tiếng Việt)`. Test cases and bug reports themselves are written in **English**. **No emoji or decorative icons in `.md` files (rule set 25/12, Thong):** write the word instead (Pass, Fail, Done). Plain arrows are allowed only for a real flow.
5. **Gray-box, multi-oracle (since 06/12, Test Plan §1.2):** app docs match only ~40% of real behaviour. Claude may read the app code to find risks and test data; the intern explores the real app and checks UI against DB with SQL. Expected results come from the PO decision and user expectations, never copied from code. A code/docs mismatch is a clarifying question, not a bug.
6. Found a bug: **never fix app code**. Log it using the Compass §12.2 template.
7. Never run tests (especially automation/perf/security) against Neon. Use local Postgres DB `linea_test` (`cp .env.test.local .env` in the app's `backend/`); reset with `npx prisma migrate reset` + seed. Test accounts are `qa_*` with one Gmail + `+alias`; mask real emails before every commit.
8. End of session: tick `[x]`, remind the intern to update the learning log and send the daily report (§12.1).
9. **End of sprint (rule set 10/12):** the Sprint Review PR must update `docs/01-test-plan.md` section by section to match what really happened (checklist in Test Plan §13.4), rebuild the `.docx`, and include `docs/reports/S<n>_*` + `bug-reports/jira-export_S<n>.csv`. Updating only the dates is not enough.
10. **Sprint record (rule set 11/12):** every sprint has `docs/reports/S<n>-planning.md`: inputs, gaps, discussions and decisions (who decided), goal, backlog with points, day plan, risks; decisions made during the sprint are added to it, and its Sprint Review section is filled at the end and linked from the Test Plan.
11. **E2E playbook (rule set 13/12):** The private `02-e2e-testing-playbook.md` records the real process per STLC phase (slide 02), with real examples, mistakes and interview questions. The last PR of every module updates it (case study row, new mistakes, new technique) and adds a line to its §6 change log. Every claim must point to a source (Jira key, Qase ID, PR, file). **Extended 14/12 (Thong):** do not wait for the module's last PR. Whenever any task teaches the intern something important (a technique, a tool trick, a mistake, a process lesson), add it to the playbook in that same task (the matching §2 phase, §4 or §5) with a §6 change-log line, and tell the intern what was added.

12. **Test data readiness (rule set 16/12, Thong):** before any run that uses input data (UI, API, SQL, automation), Claude prepares and agrees the test data with the intern first:
    - **Inventory:** read the code and schema, then give ONE SQL that shows every data item the run needs and its current value (stock per variant SKU, the price the customer is really charged, account state, vouchers, ids for env vars). Check that the data exists before writing a step that needs it.
    - **Enough for a retest:** needed amount = what one run uses × 2 + 1 (one retest plus a spare). State what one run uses (e.g. Checkout folder = 5 units of stock).
    - **Fits every precondition** (price range, category, active, stock per variant, not per product). If it does not fit, pick other data. Never ask the intern to edit data to fit a condition. Any data change is agreed first and logged in the learning log (who, what, before → after).
    - **Agree before running:** post a short readiness table (item · needed · current · OK?) and wait for the intern's OK. After the run, re-check and restore what was used.
    - **Test data per step, in the step's Data field (added 20/12, corrected 20/12, Thong):** every step's Data says exactly what to use in that step: real order code, product + size + quantity, voucher code, reason text, account, URL + body, or the full SQL. Pick concrete records from the DB before writing the cases (one record per case, plus spares) and write their codes in. Preconditions = only the starting state in 1–3 lines (app, who is signed in, setup that already exists). No long data block in Preconditions; no placeholders like {order} unless the value is created during the run (then the step says "order code from step N").
    - **Reused cases (added 25/12, Thong):** before an old case goes into a new run, update the case itself in the test tool: order codes, SQL and expected values must be the current ones. Never leave old codes in the case and put the right ones in a separate guide. Order of work: readiness SQL → intern agrees → cases updated → run created → execution.
    - **Step 1 of every case is a data check (added 20/12, Thong):** run the SQL in Input data and compare with the expected values written in the step result (e.g. status PENDING, stock ≥ 1, voucher active). If anything does not match: mark the case Blocked, tell Claude, do not change data to make it fit.

13. **Explore first, then the feature map, then test cases (rule set 26/12, Thong, D69):** before writing test cases for any module:
    - The intern explores the real app first (45 minutes, charter). Claude gives the goal and the accounts, not the expected findings.
    - Claude reads the FE, BE and DB and fills one **feature map** table per function: what the FE shows and limits · what the BE checks · what the DB stores · gaps between them · edge cases (template: playbook §2.1).
    - Both go through the map together. A gap is a question for the PO, not yet a bug.
    - Every edge case gets a test case or a written reason why not. No CSV is written before the intern agrees on the map.

## File formats (rule, set 02/12/2026)

1. **Tabular data = `.csv` only. Exception (D74, 26/12, Thong): test cases, bug reports and summaries that are handed over to other people are `.xlsx`, in `deliverables/` only.** Never create a new `.xlsx` / `.xls` / `.ods` file in this repo, even when a template is Excel. Convert the template to one CSV per sheet instead (e.g. test cases, traceability, bug list, sprint summary, GUI checklist). If an Excel file is truly unavoidable, ask the intern first.
2. CSV format: UTF-8, **LF line endings** (not CRLF), comma separator, first row = header, one record per row, quote any field containing commas, quotes or line breaks (`"..."`, inner quote doubled `""`). Keep the column sets defined in `TEMPLATES.md` §2; do not rename or reorder columns without updating that file.
3. CSV has no formulas: when a value is derived (Tested, Total, coverage %), compute it from the documented rule in `TEMPLATES.md` §2.4 and state the rule you used.
4. **Single source of truth:** test cases and test runs live in **Qase**, defects in **Jira**. Never hand-maintain a parallel CSV copy of them in this repo. The repo stores their exports and files generated from them (D70, 26/12):
   - **Raw exports, evidence:** `evidence/qase-export/<module>_qase-export.csv` (when a module is done), `evidence/qase-export/<module>_run<n>_qase-export.csv` (every run, emails masked), `bug-reports/jira-export_S<n>.csv` (Sprint Review, without the columns Issue id, Assignee Id and Reporter Id).
   - **For readers, generated:** `test-cases/*_cases.csv` and `test-results.csv` by `python3 tools/build-test-cases.py`; `traceability.csv` and `bugs-to-cases.csv` by `python3 tools/build-traceability.py`. Run both after every new export. One row per step, because GitHub ignores line breaks inside a cell.
   - Never edit an export or a generated file by hand; fix the data in Qase or Jira and export again. **Exception (D36, 19/12):** run exports go through `tools/normalize-qase-csv.py` and then `tools/translate-qase-notes.py` (glossary `tools/data/qase-notes-glossary.csv`), which turns Vietnamese tester notes into English; raw files in the gitignored `/qase-export/` stay as Qase wrote them. If the script lists a missing note, add a glossary row (Thong reviews it).
   - **Writing notes in Qase:** leave the step comment of a Passed step empty; write a Failed Actual in English (Thong may send the Vietnamese sentence to the mentor to translate first). Files with no tool behind them (e.g. `test-cases/gui-checklist.csv`, `docs/reports/S<n>_*.csv`) are edited directly.
5. **Documents are out of scope of this rule:** `.md` stays the primary format; a `.docx` copy is allowed for formal documents (e.g. `docs/01-test-plan.docx`). **Hard rule:** any change to `docs/01-test-plan.md` (or any `.md` that has a `.docx` twin) MUST be followed, in the same commit, by rebuilding the `.docx` (`python3 tools/build-test-plan-docx.py`) and passing `python3 tools/build-test-plan-docx.py --check`. A PR that changes the `.md` without the rebuilt `.docx` is not Done. The `.claude/settings.json` PostToolUse hook runs both automatically after an edit to `docs/01-test-plan.md`.
   **Handover files (D73, D74):** `01_Linea_Test-Closure-Report.docx` is edited by hand in Word and exported to PDF. The four `.xlsx` files use the sheets and columns of the course templates (Test Cases, Test Report, Test Summary Report, Web GUI Checklist) and are also edited by hand: change them in place, never generate them again. All five show the result of 25/12/2026 (158 cases, 61 bugs). Bugs found later are in Jira only. Style of the report: numbered headings, one purpose sentence under each main heading, full sentences of 25 words or less, one term per concept, a number or an ID for each claim, no slogans, no number tiles, no colour boxes.
6. Editing CSV: the intern uses VS Code extensions **Edit CSV** (`janisdd.vscode-edit-csv`) and **Rainbow CSV** (`mechatroner.rainbow-csv`), recommended in `.vscode/extensions.json`. After editing a CSV yourself, check that every row has the same number of columns as the header.

## Git workflow

GitHub Flow, squash merge, `main` is protected (no direct pushes). Explain each git command before running it; ask before destructive ones (`reset --hard`, `push --force`, `clean -f`, `branch -D`).

- Branch: `<type>/LQ-<n>-<short-desc>`, types `docs` · `test` · `ci` · `fix` · `chore` (e.g. `test/LQ-21-m1-login-e2e`).
- Commit: Conventional Commits with Jira key, lowercase, ≤72 chars, no trailing period, body explains why: `test(e2e): add login negative cases (LQ-21)`.
- One Dx = one branch + one PR (`gh pr create --fill` uses `.github/pull_request_template.md`); `gh pr merge --squash --delete-branch`; after merge `git switch main && git pull --ff-only`.
- One annotated SemVer tag per sprint (`v0.1.0` … `v1.0.0`), pushed explicitly, plus `gh release create <tag> --notes-from-tag`.

## Naming

Test case ID = Qase auto ID (e.g. `LINEA-12`), with tags `tech-<technique>` and `<story>-AC<n>` (e.g. `US-M1-02-AC2`), see `TEMPLATES.md` §2.1 · bug title `[Module] wrong behavior when condition` · Qase project `LINEA` (one suite per module) · Postman collection `Linea API – <module>`. Severity S1–S4 / Priority P1–P4 as defined in Compass §5.3. Screenshots go in `evidence/d<x>/`; raw Qase exports in `evidence/qase-export/`.
