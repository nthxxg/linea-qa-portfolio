| **Linea Jewelry** | Version: **1.6** |
|---|---|
| **Master Test Plan** | Date: **28/Dec/26** |
| Document ID: `LQ-TP-001` · Jira: LQ-15 | Status: v1.6 (release `v1.0.0`), final |

# Linea Jewelry — Master Test Plan

> Built on **Test Plan Template.docx** (RUP Iteration/Master Test Plan).
> Section numbering follows the template exactly. Sections that do not apply are kept and marked **N/A + reason**: a reviewer can see they were considered, not forgotten.
> **Living document:** updated at every Sprint Review (see §13.4). History in *Revision History*.

## Revision History

| Date | Version | Description | Author |
|---|---|---|---|
| 02/Dec/26 | 1.0 | First baseline for roadmap v3 (4 sprints, 02–31/12/2026) | Test Manager / PO (Mentor) |
| 02/Dec/26 | 1.0.1 | Tabular artefacts in .csv only; Qase (test cases, runs) and Jira (defects) are the masters, the repo keeps their CSV exports | Test Manager / PO (Mentor) |
| 04/Dec/26 | 1.1 | Mid-sprint change (LQ-23, PR #7): working model v4 AI-first – AI drafts artefacts, tester verifies, executes, decides; .docx sync rule | Test Manager / PO (Mentor) |
| 10/Dec/26 | 1.2 | Sprint Review 1 (LQ-21), plan aligned with how Sprint 1 was really run: gray-box multi-oracle from M5 (§1.2, §5); stories in Jira (§1.5); exploratory charter before test design (§5, §8); test-data sheet (§5.1); Qase run per module × priority and run exports in `test-cases/` (§6.2, §7.6.1); GUI checklist 3 pages + M1 forms, severity rule (§5.2.4); Chrome + Safari (§5.2.11); M6/M8/M9 moved to Sprint 2 (§4.1); actual dates (§11); risks, assumptions, constraints (§12); sprint-end plan update checklist (§13.4) | Test Manager / PO (Mentor) |
| 14/Dec/26 | 1.2.1 | Field glossary in §1.4 (severity, defect priority, test-case priority, tags); severity names aligned with Jira labels: S1 Critical, S2 Major, S3 Minor, S4 Cosmetic (decision D22) | Test Manager / PO (Mentor) |
| 17/Dec/26 | 1.3 | Sprint Review 2 (LQ-44), plan aligned with how Sprint 2 was really run: API layer check with Postman + Newman and test-data readiness in the approach and module loop (§1.2, §5); S2 results and S3 scope, M9 moved to S3 (§4.1); results of data, function, business cycle and security testing (§5.2.1–§5.2.3, §5.2.9); Run #4/#5 and S3 run numbering (§6.2); S2 export files, API assets, traceability matrices (§7.6.1, §7.6.2, §7.6.4); Qase on Free plan, Postman v12 Git + Newman, accounts (§9.3, §9.4); tester capacity 5 h/day (§10.1); actual S2 dates (§11); risks that happened and new risks (§12); S2 results reference (§1.5) | Test Manager / PO (Mentor) |
| 21/Dec/26 | 1.4 | Sprint Review 3 (LQ-71), sprint closed 4 days early (D46): automation of fixed flows in the approach and module loop (§1.2, §5); S3 results, S4 scope incl. Newman in CI (D45) and M10 (§4.1, §4.2); S3 results of function and business cycle testing (§5.2.2, §5.2.3); Run #6/#7 and S4 run numbering, CI runs (§6.2); S3 exports, Playwright `e2e/`, CI workflow and fixture, M9 traceability (§7.6.1, §7.6.2, §7.6.4); Node 22, Playwright 1.57, GitHub Actions, ci environment (§9.2–§9.4); actual S3 dates and S4 start 22/12 (§11); risks that happened and new risks (§12); S3 results reference (§1.5) | Test Manager / PO (Mentor) |
| 22/Dec/26 | 1.4.1 | Sprint 4 planning: M10 Returns P1 moves from candidate to S4 scope (D47), rules D48–D50 (§4.1, §4.2) | Test Manager / PO (Mentor) |
| 26/Dec/26 | 1.5 | Sprint Review 4 (LQ-89), plan aligned with how Sprint 4 was really run: feature map agreed before test design (D69; §1.2, §5, §8, §13.2); S4 results and the parts never tested (§4.1, §4.2); results per test type, performance and accessibility (§5.2); exit criteria result, Run #8/#9 and API runs in CI (§6); no separate smoke suite (§7.5), S4 exports, Newman and performance assets, traceability with M10 (§7.4, §7.6); tool versions, CI jobs (§9); actual S4 dates (§11); risks that happened and new risks (§12); S4 references (§1.5) | Test Manager / PO (Mentor) |
| 26/Dec/26 | 1.5.1 | Repository prepared for readers (LQ-83, D70, D71): readable CSV files in `test-cases/`, raw Qase exports in `evidence/qase-export/` (§1.4, §7.6.1, §7.6.4); the Vietnamese learning notes are no longer in this repository (§1.4, §1.5); API documents of the app repository (§1.5) | Test Manager / PO (Mentor) |
| 28/Dec/26 | 1.6 | Final version for the release `v1.0.0` (LQ-84, LQ-89, D76): both repositories public and CI without a token (§8, §12), evidence folders in one place (§7), end dates of Sprint 4 (§11) | Test Manager / PO (Mentor) |

## Table of Contents
1. Introduction · 2. Evaluation Mission and Test Motivation · 3. Target Test Items · 4. Outline of Planned Tests · 5. Test Approach · 6. Entry and Exit Criteria · 7. Deliverables · 8. Testing Workflow · 9. Environmental Needs · 10. Responsibilities, Staffing and Training Needs · 11. Iteration Milestones · 12. Risks, Dependencies, Assumptions and Constraints · 13. Management Process and Procedures

---

# 1. Introduction

## 1.1 Purpose
This Master Test Plan gathers the information needed to plan and control testing of **Linea Jewelry v1.0** from 02/12 to 30/12/2026. It:
- identifies the items and features targeted by the tests (§3, §4);
- explains why these areas are tested first, based on business risk (§2.3);
- describes the test approach, techniques and tools (§5, §9);
- defines entry/exit criteria and the deliverables used to measure success (§6, §7).

## 1.2 Scope
| Dimension | In scope |
|---|---|
| **Test levels** | System testing (UI + API), system integration with database; acceptance testing against user story AC |
| **Test types** | Functional (main focus) · Data integrity (SQL) · Security/access control (RBAC, IDOR) · UI/usability checklist · Regression (manual + automated) · Performance and accessibility (**smoke demo only**) |
| **Approach** | **Gray-box, multi-oracle** (since M5, 06/12): test basis = user stories + AC (PO), the real app (exploratory), the database (SQL), app docs and code read by the Test Lead, and PO decisions. App docs match only ~40% of real behaviour (written after the code), so no single source is trusted alone. A code/docs mismatch is a clarifying question, not a bug, and expected results are never copied from code. M1 was designed black-box (before 06/12). **From Sprint 2:** API tests (Postman + Newman) call the backend directly to tell whether a defect lives in the FE or the BE, and every run starts with a test-data readiness check. **From Sprint 3:** a bug fix is confirmed in a Qase run first, then its flow is automated with Playwright (POM) and runs in GitHub Actions on every push/PR against a new database, so each fixed critical bug has a regression test. **From Sprint 4:** Newman also runs in CI and is red only for a failure that is not a known open bug (D64). **For the next module (D69):** the tester explores the app first, then a feature map (what the FE, the BE and the DB really do) is agreed before any test case is written |
| **Not in scope** (summary) | Unit testing, mobile apps, load/stress at scale, payment gateway production. Details in §4.3 |

## 1.3 Intended Audience
- **Test Manager / PO** (Mentor): approve scope, priorities, exit criteria.
- **Tester** (Thong): daily reference for what to test, how, and when.
- **Recruiters / interviewers** (portfolio readers): evidence of how the tester plans work in a real Agile project.

## 1.4 Document Terminology and Acronyms
| Term | Meaning |
|---|---|
| AC | Acceptance Criteria (Given/When/Then) of a user story |
| BR | Business Rule inside a user story |
| M1…M13 | Module IDs (Compass §3), e.g. M1 Auth, M6 Checkout |
| Severity (S1–S4) | **How much harm** a defect does. S1 Critical (`sev-critical`): cannot order or sign in, wrong money or stock, data leak · S2 Major (`sev-major`): main function wrong, no workaround · S3 Minor (`sev-minor`): wrong but has a workaround, or slows the user · S4 Cosmetic (`sev-cosmetic`): visual only. Jira label; Compass §5.3 |
| Priority (P1–P4) of a defect | **How urgently** to fix it. P1 before release · P2 this sprint · P3 backlog · P4 when free. Written in the Jira Description (the space has no Priority field) |
| Priority of a test case | Qase field High / Medium / Low = P1 / P2 / P3–P4: **which cases run first**. "P1 cases" = cases with Priority High |
| Tags on a test case | `LQ-<story>-AC<n>` (traceability), `tech-*` (design technique), `edge-*` (edge-case sweep), `positive` / `negative` |
| EP, BVA, DT, ST, UC | Equivalence Partitioning, Boundary Value Analysis, Decision Table, State Transition, Use Case testing |
| RBAC, IDOR | Role-Based Access Control; Insecure Direct Object Reference |
| Test Run | One execution cycle of a set of test cases in Qase |
| AI-first working model | Working model v4 (Roadmap §0): the AI (Claude Code + skills) drafts the artefacts; the tester verifies them, executes tests on the real app, confirms defects and takes the decisions |
| Private learning notes | The tester's notes in Vietnamese: Learning log, Testing Compass, Roadmap, PROJECT-PLAN, TEMPLATES, E2E playbook, knowledge guides (K) and walkthroughs (W). They were removed from this repository on 26/12 (D71) and 28/12 (D76). Where this plan names one of them, it is background, not needed to read the plan |
| Walkthrough | Private learning note that explains one AI-produced artefact (context → steps → why → real-project insight → what the tester must check → one interview question) |
| Qase import CSV | Test cases drafted by the AI in Qase CSV import format; **transport only**, kept in the gitignored `qase-import/` folder and never committed |
| Qase export CSV | CSV exported from Qase after a module or run is done; **evidence**, committed to `evidence/qase-export/`. The readable files in `test-cases/` are generated from it |

## 1.5 References
| # | Document | Location |
|---|---|---|
| R1 | User stories + AC per module (PO) | M1: `docs/stories/M1-auth.md` · from M5: Jira Story issues (e.g. LQ-31, LQ-33, LQ-34, label `M5-cart`) |
| R2 | API documents (endpoint index, `ERROR-CODES.md`); from 25/12 the full API specification is the Swagger page of the app | App repo `docs/api-specification/` |
| R3 | Auth design document (removed from the app repo in its clean-up on 25/12) | App repo, tag `qa-tested-2026-12-25`, `docs/auth-system.md` |
| R4 | Thesis requirement brief A08 | App repo `requirement/A08_VuVanVinh.pdf` |
| R5 | Testing Compass v3 (risk map, conventions, DoD); working model per Roadmap v4 §0 | Private learning notes |
| R6 | Full-stack tester roadmap v4 (§0 working model) | Private learning notes |
| R7 | Project plan (Gantt, Plan vs Actual) | Private learning notes |
| R8 | ISTQB CTFL Syllabus v4.0.1 · *Full Stack Testing* (O'Reilly 2022) | Project "Software Testing" |
| R9 | Walkthroughs, one per AI-produced artefact | Private learning notes |
| R10 | Claude Code skill `testcase-design-from-ac` (test design from reviewed stories, AC and API spec) | Claude Code skill, used in W1 |
| R11 | Sprint 1 results: Test Summary, defect severity, short summary | `docs/reports/S1_*.csv`, `docs/reports/S1-summary.md` |
| R12 | Sprint 2 planning record, decisions D1–D25, Sprint Review 2; results | `docs/reports/S2-planning.md`, `docs/reports/S2_*.csv`, `docs/reports/S2-summary.md` |
| R13 | E2E testing playbook (living process doc, 6 STLC phases, lessons) | Private learning notes |
| R14 | Sprint 3 planning record, decisions D27–D46, Sprint Review 3; results | `docs/reports/S3-planning.md`, `docs/reports/S3_*.csv`, `docs/reports/S3-summary.md` |
| R15 | Sprint 4 planning record, decisions D47–D69, Sprint Review 4, retrospective; final Test Summary | `docs/reports/S4-planning.md`, `docs/reports/S4_*.csv`, `docs/reports/S4-summary.md` |
| R16 | Performance and accessibility plan and report | `perf/performance-test-plan.md`, `perf/performance-report.md` |

## 1.6 Document Structure
Same as the Table of Contents above (template numbering kept).

---

# 2. Evaluation Mission and Test Motivation

## 2.1 Background
Linea is a B2C web store selling jewelry (React + Vite frontend, Express + Prisma API, PostgreSQL). It supports guest and registered customers, COD and VNPay payment, vouchers, order tracking, returns, and an admin back-office (products, inventory, GRN, reports). The product is preparing for **v1.0**. Before this plan only one placeholder automated test existed and no structured test design had been done.

## 2.2 Evaluation Mission
1. **Find important problems** in the flows where a failure means **lost money, lost stock or lost trust**.
2. **Verify the specification**: user story AC and API spec. Report every gap or contradiction found during review.
3. **Advise about product quality**: deliver a Go/No-Go recommendation backed by data (§7.1).

## 2.3 Test Motivators
| Motivator | Example in Linea |
|---|---|
| **Business risk** (primary) | Wrong total, stock going negative, voucher reused beyond limit, customer seeing another customer's order |
| Functional requirements | User story AC per module |
| Ambiguous / contradictory specs | Several documents describe the same feature (story, API spec, design doc); every story is reviewed before test design. Sprint 1 showed app docs match only ~40% of real behaviour |
| Security | Authentication, role permissions, user enumeration |
| Change risk | Code changes between builds → regression |

---

# 3. Target Test Items

| Category | Item | Importance |
|---|---|---|
| Web application | Storefront UI `localhost:8080` (Chrome latest; Safari for cross-browser checks) | High |
| Web application | Admin UI (orders, products, vouchers) | High |
| Service | REST API `localhost:3001/api` (~159 endpoints) | High |
| Data | PostgreSQL database `linea_test` (orders, inventory, vouchers) | High |
| Third-party | VNPay **sandbox** (return URL + IPN) | Medium, exploratory only |
| Third-party | Email delivery (verification, reset password, order) | Medium |
| Build/CI | GitHub Actions pipeline of the QA repo | Medium (Sprint 3) |

---

# 4. Outline of Planned Tests

## 4.1 Outline of Test Inclusions
Ordered by risk (Compass §3). **Sprint 1 actual (10/12):** M1 Auth (P1 run), M5 Cart (P1 + P2 run) and the GUI checklist were done. M6, M8, M9 (LQ-17/18/19) moved to Sprint 2 at the 08/12 re-plan, because M1 took 4 days and M5 took 3. Sprint 2 runs **P1 cases only** for M6/M8/M9; P2 only if time allows. **Sprint 2 actual (17/12):** M6 Checkout (Run #4) and M8 Voucher (Run #5) P1 done, API tests for M1/M5/M6/M8 with RBAC/IDOR done, traceability for M1/M5/M6/M8 done; M9 Order status moved to Sprint 3 at planning (D1), because the API work and the moved modules did not fit in one sprint. Sprint 3 scope was planned on 18/12: `docs/reports/S3-planning.md` (Run #6 confirmation + regression after the D26 fixes, M9 P1, Playwright on the 5 fixed flows, CI in GitHub Actions; performance smoke moved to S4, D29). **Sprint 3 actual (21/12, closed 4 days early, D46):** 5 critical bugs fixed in the Dev role (D26), Run #6 confirmation + regression, M9 Order status P1 (Run #7), Playwright on the 5 fixed flows and CI in GitHub Actions all done; Newman in CI moved to S4 (D45, the collections are red by design while their bugs are open). **Sprint 4 actual, testing part (26/12):** M10 Returns P1 (Run #8), performance and accessibility smoke, Newman in CI, 4 more bugs fixed in the Dev role, final regression (Run #9) and the Go/No-Go (D68) are done. The portfolio work (README, public repo, CV) runs until 30/12. In total 6 of 13 modules have test cases; the parts never tested are listed in `docs/reports/S4-summary.md` §3.

| Sprint | Module / area | Test types | Main technique |
|---|---|---|---|
| S1 | **M1 Auth** (register, login/logout, forgot/reset password) | Functional, security (enumeration, rate limit) | EP, BVA, Error guessing |
| S1 | **M5 Cart** | Functional, gray-box (UI vs DB) | Exploratory charter, BVA quantity vs stock, State (signed-in / signed-out) |
| S1 | Home, Category, Product detail pages + M1 forms | UI / usability | Web GUI Checklist |
| S2 | **M6 Checkout** (guest + member, COD), moved from S1 | Functional, business cycle, data | Use Case, EP, BVA (9/10/11 digits), exploratory charter ×2 |
| S2 | **M8 Voucher**, moved from S1 | Functional, data | Decision Table, BVA, EP, SQL money check |
| ~~S2~~ S3 | **M9 Order status** (admin), moved to S3 (D1), done 21/12 (Run #7) | Functional | State Transition (valid + invalid), exploratory charter, race check |
| S2 | API for M1, M5, M6, M8 + RBAC/IDOR | API functional, security | EP/BVA on payloads, parameter tampering, RBAC and IDOR spot checks |
| S2 | Data integrity after order / voucher use | Data & DB integrity | SQL reconciliation |
| S3 | 5 critical E2E flows (one per fixed critical bug), done 21/12: 8 tests | Automated regression (Playwright) + CI (GitHub Actions) | Derived from the fixed bugs and their Run #6 cases |
| S4 | **M10 Returns & refunds**, P1 only (D47); 7-day window, refund capped at the goods paid, shipping fee not refunded (D48–D50) | Functional, data integrity | Exploratory charter, State Transition, BVA, SQL reconciliation |
| ~~S3~~ S4 | API suite (Newman: Cart, Checkout, Voucher) in CI, red only for new failures (D64), done 25/12 | Automated API regression | Existing Postman collections |
| ~~S3~~ S4 | Home, product list and product detail pages, product list API; done 25/12 | Performance + accessibility **smoke** (moved to S4, D29) | Lighthouse, k6 smoke with 7 pre-set KPIs (D63), keyboard check |
| S4 | 14 cases chosen by risk: fixed bugs, main path, open bugs; Run #9, done 25/12 | Confirmation + final regression | Reused and new cases |

## 4.2 Outline of Other Candidates for Potential Inclusion
Not reached in this project. Order if testing continues:
- **M7 VNPay callbacks** (sandbox): high risk.
- **M2 Roles and permissions**: full role × endpoint matrix; only spot checks were done.
- **M11 Inventory / GRN**, **M3 Products** (admin forms), **M12 Reports**.
- Search, account pages, and the low-risk group (M13).
- Cross-browser check (Firefox, Safari) on checkout.

## 4.3 Outline of Test Exclusions
| Excluded | Justification |
|---|---|
| Unit testing (Vitest) | Done by developers; not part of the tester's mission in this plan |
| Load, stress, volume, race-condition testing | Insufficient resources and time; only a smoke performance check is done |
| Full security penetration testing (OWASP ZAP) | Out of skill scope for this phase; RBAC/IDOR checks cover the main access risks |
| Mobile app / native testing | Product has no mobile app; responsive check only via GUI checklist |
| VNPay production, real payments | Forbidden by environment policy (§9.4) |
| Low-risk modules (M13: blog, banner, wishlist, reviews…) | Smoke only if time allows; low business impact |

---

# 5. Test Approach

Gray-box (multi-oracle, §1.2), risk-based, **AI-first** (working model v4, Roadmap §0). Each module follows the module loop below (Roadmap §0.3). From M5, two steps were added because they found the most important bugs early: a **risk table from docs + code** and a **45-minute exploratory charter** on the real app, both **before** test cases are written (shift-left):

| # | Step | Who | Output |
|---|---|---|---|
| 0 | Exploratory charter on the real app, UI checked against DB with SQL; then the **feature map** (D69): for each function, what the FE shows and limits, what the BE checks, what the DB stores, and the gaps between them. No test case is written before both agree on the map | **Tester explores**, AI fills the map from code and DB | Feature map, edge-case list, bug candidates, questions for the PO |
| 1 | Story + AC + clarifying questions (≤ 5 A/B questions per function) + PO answers → story baseline | AI (Claude) | Jira Story (from M5); `docs/stories/` for M1 |
| 2 | Test cases with technique + traceability | AI (Claude) | Qase import CSV |
| 3 | Review of the test cases against the checklist | **Tester** | ≥ 3 findings recorded in the walkthrough |
| 4 | Test-data readiness check (SQL inventory, need × 2 + 1 for retests, agreed before the run), then execution on the real app, one Qase run per module × priority | **Tester** | Qase run; result read from the run **CSV export** (status, step status, Actual) |
| 4a | API check of failed cases and of risks the UI cannot reach (from S2): Postman requests, Newman HTML report | AI drafts the collection, **Tester runs** | Layer FE / BE in a Jira "Confirmed by API" comment; report in `evidence/` |
| 4b | Automation (from S3): a flow is automated only after its fix is confirmed in a Qase run; Playwright test in `e2e/`, stability check × 3, then it runs in CI on every push/PR | AI drafts the test, **Tester runs and reviews** | `e2e/` test, green CI run |
| 5 | Defects: AI drafts → tester reproduces and decides severity | Both | Jira |
| 6 | Lessons of the module | AI explains in the chat, **tester writes the learning log** | Private learning log; a walkthrough only for a new technique (rule "less but solid", 04/12) |

**Verifying AI output is a test activity** (static testing of a test work product, ISTQB 3.2), not an admin step. For every AI-drafted test suite the tester:
- reviews it with the review checklist of the walkthrough (W1 §7.1);
- samples **≥ 10 high-risk cases** and checks each against the story, AC and API spec;
- records **≥ 3 findings** (missing case, wrong expected result, invented data…) before importing into Qase.

**Hands-on practice:** 20% of the tester's day stays without AI (e.g. writing 5 test cases on the spot), because interviews in Vietnam still test manual skills.

## 5.1 Initial Test-Idea Catalogs and Other Reference Sources
- **Web GUI Checklist** (Project template) → `test-cases/gui-checklist.csv`
- **Test-data sheet:** test cases use variables (`{customer_a}`, `{variant_low}`…); one table per module maps each variable to real data (account, SKU, stock). Dirty data is cleaned **before** a run, never during it
- **Exploratory charters** (45 min, one risk each) → findings become bug candidates and, for bugs found outside a case, one **regression case** (e.g. LINEA-149 for LQ-38)
- K1 review checklist (7 defect types in requirements) (private learning notes)
- `ERROR-CODES.md` (expected error codes and frontend handling)
- Error-guessing ideas from *Full Stack Testing* Ch2 (exploratory heuristics)
- Claude Code skill `testcase-design-from-ac` (R10): designs black-box test cases from reviewed stories, AC and API spec, with techniques, traceability, priority and a quality gate; its output is a draft that the tester reviews (§5)

## 5.2 Testing Techniques and Types

### 5.2.1 Data and Database Integrity Testing
| | |
|---|---|
| **Technique Objective** | Verify that business actions leave the database consistent, independently of the UI |
| **Technique** | After each key action (place order, apply voucher, cancel, return), run SQL queries on `linea_test` to compare expected vs stored data |
| **Oracles** | Business rules: order total = Σ(item price × qty) − discount + shipping · stock never negative · voucher `usedCount` = number of usage rows |
| **Required Tools** | DBeaver / psql, PostgreSQL 16, `npx prisma migrate reset` for a known state |
| **Success Criteria** | Every SQL check has a comment naming the rule it verifies; all S2 checks executed |
| **Special Considerations** | Local DB only. Sprint 1 used targeted clean-up SQL (e.g. empty the test accounts' carts) before each run instead of a full reset, to keep seed data and IDs stable. **UI vs DB check** (gray-box): UI empty but DB has data → FE defect; DB wrong → BE defect (used for LQ-37, LQ-38). **S2 result:** money and stock checked with SQL after every M6/M8 order (orders, order_items, product_variants); found stored discount larger than the subtotal (LQ-56), shipping fee 0 accepted (LQ-61), names and phones saved untrimmed (LQ-48), orphan cart rows after a variant delete (LQ-50). Test data changes are logged in the learning log (rule 12). **S4 result:** stock, voucher use and refund amounts checked with SQL in M10 and Run #9; found damaged goods put back in stock (LQ-92) |

### 5.2.2 Function Testing
| | |
|---|---|
| **Technique Objective** | Verify each user story AC and business rule through the UI and API |
| **Technique** | Test cases designed with EP, BVA, DT, ST, UC, Pairwise and Error guessing; positive cases first, then negative and boundary (ISTQB 4.5.3) |
| **Oracles** | AC + PO decisions (`docs/clarifications/` for M1, the Jira Story for M5+); API spec status codes and error codes; real app and DB behaviour; user expectations and comparable shops (Shopee, Tiki) |
| **Required Tools** | Qase (test cases, runs), Chrome DevTools, Postman (S2) |
| **Success Criteria** | Every AC covered by ≥ 1 test case (traceability §13.5); each case names its technique |
| **Special Considerations** | Test cases and defects written in **English**. Test cases are delivered as a **Qase CSV import** (v2 format) with tags for technique (`tech-<technique>`), AC (`<story>-AC<n>`) and business rule (BR), reviewed by the tester before import. **S2 result:** 26 P1 cases run (M6 + M8), 19 passed, 7 failed; AC coverage M6 7/7, M8 7/7 (§7.6.4). **S3 result:** Run #6 (18 cases) 13 passed, 3 failed (bugs not fixed yet), 2 skipped on purpose; Run #7 M9 (17 cases) 13 passed, 4 failed; M9 AC 7/7 covered, 5 failed. **S4 result:** Run #8 M10 (16 cases) 5 passed, 11 failed; Run #9 (14 cases) 12 passed, 2 failed (open bugs LQ-58, LQ-59); M10 AC 8/8 covered, 7 failed |

### 5.2.3 Business Cycle Testing
| | |
|---|---|
| **Technique Objective** | Exercise end-to-end business flows across roles |
| **Technique** | Customer registers → buys with voucher → admin moves order through statuses → (S3) return/refund; one full "order life" case study through UI ↔ API ↔ DB in S2 |
| **Oracles** | Order state machine (Compass §3), stock and voucher counters |
| **Required Tools** | Qase, DBeaver |
| **Success Criteria** | All 5 critical business flows (Compass §1.1) executed at least once |
| **Special Considerations** | Time-based rules (voucher validity dates, token expiry) tested by preparing data, not by waiting. **S2 result:** customer side done (register → cart → voucher → COD order, member and guest); the admin part of the order life moves to S3 with M9. **S3 result:** admin part done (PENDING → … → DELIVERED, cancel at each allowed status, stock and voucher returned, race check); return/refund (M10) not reached. **S4 result:** return and refund done (request → approve or reject → refund, stock and payment checked), so the COD order life is complete; VNPay payment was never executed |

### 5.2.4 User Interface Testing
| | |
|---|---|
| **Technique Objective** | Check navigation, layout, forms and messages on key pages |
| **Technique** | Web GUI Checklist on Home, Category, Product detail + a column for the M1 sign-in / sign-up forms (M6 forms in S2). Fonts checked with DevTools CSS overview and Computed → Rendered Fonts |
| **Oracles** | Checklist items; consistency between pages |
| **Required Tools** | Chrome, DevTools device toolbar (responsive) |
| **Success Criteria** | Checklist completed for 3 pages + M1 forms; each "No" either linked to a defect or explained in Remarks; each N/A has a reason. Questions of the form "… allowed?" are facts, not pass/fail. **S1 result:** done 10/12, bugs LQ-39, LQ-40, LQ-41 |
| **Special Considerations** | Purely visual issues are S4 (cosmetic). Issues that slow the user down (missing required marks, no autofocus, link not clickable) are S3 (`sev-minor`). Priority decided by PO |

### 5.2.5 Performance Profiling (and accessibility smoke)
| | |
|---|---|
| **Technique Objective** | Get a baseline for the main pages and the product list API |
| **Technique** | Lighthouse on 3 pages (5 runs each, median); k6 smoke on `GET /api/products` (10 virtual users, 3 runs of 60 s); add to cart with the keyboard only |
| **Oracles** | 7 KPIs approved **before** the run (D63), for example p95 < 500 ms at 10 virtual users; list in `perf/performance-test-plan.md` §3 |
| **Required Tools** | Lighthouse, k6 |
| **Success Criteria** | Report compares results with KPI |
| **Special Considerations** | Local environment only. **S4 result (25/12):** 5 of 7 KPIs passed. API p95 about 15 ms; failed: page loading (LCP) on 3 pages (LQ-104) and the accessibility score on 2 of 3 pages (LQ-105, LQ-106). Reading the responses also showed the cost price (LQ-103) and hidden products (LQ-107) in public APIs; both fixed. Report: `perf/performance-report.md` |

### 5.2.6 Load Testing — **N/A**
Excluded (§4.3): no resources for realistic workload modelling in this phase.

### 5.2.7 Stress Testing — **N/A**
Excluded (§4.3).

### 5.2.8 Volume Testing — **N/A**
Excluded (§4.3). Seed data is small by design (fast reset).

### 5.2.9 Security and Access Control Testing
| | |
|---|---|
| **Technique Objective** | Each role can only use its own functions and data |
| **Technique** | **Application level:** matrix role (Guest, CUSTOMER, STAFF, ADMIN) × endpoint; IDOR (customer A requests order of B). **Auth:** no user enumeration, rate limits, token expiry |
| **Oracles** | Expected 401/403/404 per spec; identical error message for wrong username vs wrong password |
| **Required Tools** | Postman (environments per role), DevTools |
| **Success Criteria** | Every cell of the RBAC matrix tested for M5, M6, M9 endpoints |
| **Special Considerations** | Rate-limit cases need `RATE_LIMIT_ENABLED=true`; never run against Neon. **S2 result:** RBAC spot checks passed (customer → admin order list 403, customer → create voucher 403), IDOR passed (another user's order → 404); parameter tampering found LQ-61 (shipping fee from the client, critical); guest checkout bypasses the per-customer voucher limit (LQ-63). The full role × endpoint matrix for M5/M6/M9 was never done; only spot checks (success criterion **not met**). Observation not logged yet: error bodies include `stack` with local paths (NODE_ENV=development). **S3–S4 result:** a locked customer keeps access for up to 15 minutes (LQ-73, open); a STAFF user can refund (LQ-100, open); public APIs showed the cost price and hidden products (LQ-103, LQ-107, fixed), one still shows hidden products (LQ-108, open) |

### 5.2.10 Failover and Recovery Testing — **N/A**
Single local environment, no infrastructure redundancy to test. One related check is kept as an exploratory idea: VNPay callback arriving twice.

### 5.2.11 Configuration Testing
Limited: Chrome latest (primary) and Safari (used in S1 to reproduce LQ-37 and for GUI checklist 3.1); responsive check with DevTools device toolbar (iPhone 12, 390 px) and desktop width. Firefox stays a candidate (§4.2).

### 5.2.12 Installation Testing — **N/A**
Web application, no installation by end users. Environment setup is described in the README of the app repository.

---

# 6. Entry and Exit Criteria

## 6.1 Test Plan

### 6.1.1 Test Plan Entry Criteria
- Test environment runs locally (FE 8080, API 3001, DB `linea_test` seeded) — met 01/12.
- Jira project `LQ`, Qase project `LINEA`, QA repo with branch protection — met 01/12.
- This plan reviewed by the Tester and approved by the PO.

### 6.1.2 Test Plan Exit Criteria
- 100% of **P1** test cases executed; pass rate ≥ 95%.
- **0 open S1/S2 defects** in the 5 critical flows.
- API collection and E2E suite green on CI.
- Test Summary Report with Go/No-Go recommendation, decided by the Tester (26/12).

**Result (25/12):** the first two criteria are not met (P1 pass rate 69% of the written cases; 23 major bugs open), the other two are met. Decision D68: No-Go for a real release, Go for a local demo. Details: `docs/reports/S4-summary.md` §2.

### 6.1.3 Suspension and Resumption Criteria
| Suspend when | Resume when |
|---|---|
| App cannot start or login/checkout is fully blocked (S1 Critical) | Blocker fixed and smoke test passes |
| Test database corrupted or not resettable | `prisma migrate reset` + seed succeeds |
| > 30% of test cases in a run blocked by the same defect | Defect fixed or workaround agreed with PO |

## 6.2 Test Cycles
One **Test Run** in Qase = one cycle, **one run per module × priority**, numbered in order across sprints: title `Run #<n> – <module> – P<x>`. Sprint 1 actual: Run #1 M1 Auth P1 (23 cases), Run #2 M5 Cart P1 (14), Run #3 M5 Cart P2 (11). Sprint 2 actual: Run #4 M6 Checkout P1 (11 cases), Run #5 M8 Voucher P1 (15). Sprint 3 actual: Run #6 confirmation + regression (18 cases), Run #7 M9 Order status P1 (17). Sprint 4 actual: Run #8 M10 Returns P1 (16 cases), Run #9 final regression (14). Automated runs are GitHub Actions runs of the workflows *E2E (Playwright)* (evidence: Actions tab + `playwright-report` artifact, 14 days) and *API (Newman)*. API runs are not Qase runs: local ones are Newman reports in `evidence/LQ-<n>/`, CI ones are in the Actions tab. A retest is a new result in the same run, never a deleted result. Final status of a case = its latest result.

### 6.2.1 Test Cycle Entry Criteria
- Build identified by app **commit hash**, recorded in the Qase run description.
- Smoke check passes: home page loads, a seeded customer can log in.
- Test cases for the cycle **reviewed by the tester** (AI-output review gate, §5) and **imported into Qase** (status *Ready*).

### 6.2.2 Test Cycle Exit Criteria
- All planned cases have a final status (Passed / Failed / Blocked / Skipped with reason).
- Every *Failed* case is linked to a Jira defect (Qase *Add Defect*, title = Jira link). One root cause = one Jira bug, even when it fails several cases. A precondition broken by the bug under test is *Failed*, not *Blocked*.
- Every logged defect was **reproduced by the tester** before it was logged; the AI never logs a defect that has not been reproduced.
- Every bug found outside a test case (exploratory) has one regression case added to Qase.
- Run exported to CSV (`evidence/qase-export/<module>_run<n>_qase-export.csv`, real emails masked) and summarized in the Test Summary Report.

### 6.2.3 Test Cycle Abnormal Termination
Stop the cycle if the build under test changes mid-run (new commit deployed) or the suspension criteria in §6.1.3 occur. Restart the cycle on the new build.

---

# 7. Deliverables

## 7.1 Test Evaluation Summaries
**Test Summary Report** (template *Test Summary Report*): per module tested/passed/failed/blocked/skipped/not-yet-tested, coverage formulas, defect severity distribution. Produced at each Sprint Review → `docs/reports/S<n>_test-summary.csv` + `docs/reports/S<n>_defect-severity.csv` (one pair per sprint) + short Markdown summary for GitHub readers.

## 7.2 Reporting on Test Coverage
- **Requirements coverage:** % of AC with ≥ 1 test case (traceability matrix §7.6.4).
- **Execution coverage:** Tested / Total, from Qase and the Summary Report formula.
Reported at every Sprint Review.

## 7.3 Perceived Quality Reports
Defect counts by severity and module (defect clustering), open vs closed trend from Jira, at every Sprint Review.

## 7.4 Incident Logs and Change Requests
- **Defects:** Jira project `LQ`, issue type *Bug*, workflow in PROJECT-PLAN §4.2. Mandatory fields follow the extended bug template (TEMPLATES §2.2). The Jira space is team-managed and has no Priority field: severity is a label (`sev-critical` = S1, `sev-major` = S2, `sev-minor` = S3, `sev-cosmetic` = S4; S4 not used in Sprint 1) and priority is written in the Description. Jira is the master; a CSV export is saved to `evidence/jira-export/jira-export_S<n>.csv` at each Sprint Review. Three notable bugs are written up in `docs/bug-stories.md` (LQ-83, portfolio).
- **Change requests:** spec changes decided by PO are recorded in `docs/clarifications/M*.md` and the story version is bumped (v1.0 → v1.1).

## 7.5 Smoke Test Suite and Supporting Test Scripts
The separate smoke suite planned here (≤ 10 cases, tag `smoke` in Qase) was **not built**. The 8 Playwright tests and the Newman collections in CI do this job for sign-in, cart, checkout and voucher; search, registration and the admin order steps have no automated smoke check.

## 7.6 Additional Work Products

### 7.6.1 Detailed Test Results
**For readers:** `test-cases/` holds one CSV of test cases per module (one row per step), `test-results.csv` with every result of Runs 1 to 9, and the matrices of §7.6.4. `test-cases/README.md` explains them. `tools/build-test-cases.py` generates them from the raw exports.

**Raw exports:** Qase test cases are exported to `evidence/qase-export/<module>_qase-export.csv` when a module is done (overwritten on re-export; Git keeps the history). Qase runs are exported right after each run to `evidence/qase-export/<module>_run<n>_qase-export.csv` (S1: `M1-auth_run1`, `M5-cart_run2`, `M5-cart_run3`; S2: `M6-checkout_run4`, `M8-voucher_run5`, repository exports `M6-checkout`, `M8-voucher`, `S2-regression`; S3: `S3-regression_run6`, `M9-order_run7`, repository export `M9-order`; S4: `M10-return_run8`, `S4-regression_run9`, repository exports `M10-return`, `S4-regression`). The raw export first lands in the gitignored `qase-export/` folder; the committed copy has real emails masked and short rows padded (`tools/normalize-qase-csv.py`). Qase moved to the Free plan after the trial (~15/12): runs are deleted about 30 days after creation, so the repo export is the long-term evidence. The AI-drafted **Qase import CSV** lives in `qase-import/`: transport only, gitignored, never a deliverable.

### 7.6.2 Additional Automated Functional Test Scripts
`api/` (Postman v12 collections Auth, Cart, Checkout, Voucher, stored as Git YAML `api/<Collection>/*.request.yaml`; `tools/postman-yaml-to-v21.py` converts them to v2.1 JSON in the gitignored `newman/`; Newman HTML reports with sensitive data hidden in `evidence/LQ-68/`), `e2e/` (Playwright 1.57 TypeScript, POM: 8 tests on the 5 fixed flows; projects setup → chromium → session-killers so the password-change test runs last; evidence `evidence/LQ-69/README.md`, the HTML report is not committed because it shows typed values), `.github/workflows/e2e.yml` + `ci/e2e-fixture.sql` (CI: new Postgres 16, app repo checked out, CI test data + readiness check, Playwright on every push/PR), `.github/workflows/api.yml` + `ci/newman-check.py` + `ci/newman-known-failures.csv` (Newman in CI, compared with the known open bugs, D64), `perf/` (k6 script, Lighthouse CI configuration, plan and report), `evidence/sql/` (readiness and reconciliation queries). **AI QA harness** (optional, D33): not done.

### 7.6.3 Test Guidelines
Knowledge guides (K, short technique guides), Compass §5.2 naming conventions, §8 Definition of Done.
**Walkthroughs**: one per AI-produced artefact (context → steps → why → real-project insight → what the tester must check → one interview question); the tester's review findings are recorded in it.

### 7.6.4 Traceability Matrices
Every Qase case carries an AC tag (e.g. `US-M1-02-AC2`); the AC × test case matrix is generated from the Qase exports by `python3 tools/build-traceability.py` → `test-cases/traceability.csv` (one row per AC of every module: cases, last run result, bugs, *Covered*). Case → bug links come from the Qase defects and live in `tools/data/case-defect-links.csv`; the backward matrix (bug → case, charter or API request that found it) is `test-cases/bugs-to-cases.csv`. Produced 17/12 (LQ-43), rebuilt 25/12 with M9, M10 and the regression runs. "AC failed" = at least one case of the AC failed in its last run.

| Module | AC with ≥ 1 case | AC executed | AC failed |
|---|---|---|---|
| M1 Auth | 20/20 | 16/20 | 6 |
| M5 Cart | 21/21 | 21/21 | 3 |
| M6 Checkout | 7/7 | 7/7 | 2 |
| M8 Voucher | 7/7 | 7/7 | 2 |
| M9 Order status | 7/7 | 7/7 | 5 |
| M10 Returns | 8/8 | 8/8 | 7 |
| **Total** | **70/70** | **66/70** | **25** |

Gaps found: 4 AC of M1 were never executed; 21 of 61 bugs have no Qase case (some of them are checked by Postman or Playwright); only 23 of 61 bugs were found by a planned case in a run, the others by exploring, API and performance checks and retests. 100% AC coverage therefore does not mean that enough was tested: it says nothing about the modules without a story (§4.2).

---

# 8. Testing Workflow

```
[Both]   Exploratory charter (UI vs DB) ─► feature map FE/BE/DB, agreed ─► bug candidates
              │
[AI]     Story + AC + clarifications ─► Story baseline ─► Test cases (Qase import CSV)
                                                                │
[Tester] Review (checklist, ≥10 high-risk, ≥3 findings) ◄───────┘
              │
[Tester] Import into Qase ─► Test Run on real app (commit hash) ─► run CSV export
                                                                │
[AI]     Bug draft ◄────────────────────────────────────────────┘
              │
[Tester] Reproduce + decide severity ─► Jira ─► Retest / regression
              │
[Both]   Sprint Review: Summary Report + plan update (S4: Go/No-Go, signed by tester)
```
Detailed day-by-day tasks live in **Compass §7** and Jira (master source). This plan intentionally holds no daily schedule, to avoid two copies going out of sync.

---

# 9. Environmental Needs

## 9.1 Base System Hardware
| Resource | Quantity | Name and Type |
|---|---|---|
| Test machine (also runs app + DB) | 1 | macOS laptop of the Tester |
| Database server | 1 | Local PostgreSQL, DB `linea_test` |
| Test repository | 1 | GitHub `nthxxg/linea-qa-portfolio` (public since 28/12/2026) |
| CI runner | 1 | GitHub Actions `ubuntu-latest` (S3) |

## 9.2 Base Software Elements in the Test Environment
| Software Element | Version | Notes |
|---|---|---|
| macOS | 27.2.1 (26B131) | Tester OS |
| Google Chrome | 159.0.8154.113 (Official Build) (arm64) | Primary browser |
| Safari | 27.2.1 (26B131) | Second browser |
| Node.js | 22 (local and CI) | Runs FE + API, Playwright |
| PostgreSQL | 16.16 | Local test DB |
| Linea app | commit hash per run | `nthxxg/linea-accessorize-jewelry` |

## 9.3 Productivity and Support Tools
| Tool Category | Tool | Vendor | Version |
|---|---|---|---|
| Test Management | Qase | Qase (Teams trial until ~15/12, now Free: runs kept ~30 days, exports in repo) | SaaS |
| Defect Tracking / Project Management | Jira Software | Atlassian (Free) | SaaS |
| API testing | Postman (v12, connected to the repo with Git) + Newman CLI + newman-reporter-htmlextra | Postman | 12.42.3 |
| Functional automation | Playwright (TypeScript), Chromium only (decision 5A) | Microsoft | 1.57 |
| Performance | k6, Lighthouse (Lighthouse CI 0.18.0) | Grafana Labs, Google | 2.4.0, 13.9.0 |
| DBMS tools | DBeaver, psql | DBeaver / PostgreSQL | 26.3.0 |
| Version control / CI | Git, GitHub, GitHub Actions (workflows *E2E (Playwright)* and *API (Newman)*, no token needed since the app repository is public, 28/12/2026) | GitHub | 2.51.0 |
| AI test engineer | Claude Code + skill `testcase-design-from-ac` | Anthropic | latest |
| CSV editing | VS Code + Edit CSV (`janisdd.vscode-edit-csv`) + Rainbow CSV (`mechatroner.rainbow-csv`) | Microsoft / extension authors | 1.151.1 |

## 9.4 Test Environment Configurations
| Configuration | Description | Implemented in |
|---|---|---|
| **local-test** (default) | FE + API + DB `linea_test`, test accounts `qa_*` with one Gmail + `+alias` addresses (real email needed for verify/reset), cleaned with SQL before each run; from S2 also `qa_a` (customer), `qa_b` (unverified), `qa_05` (disabled only during auth tests) and an admin account for API setup. Real values only in the local Postman environment, never committed | Tester laptop (`.env.test.local`) |
| **demo** | Neon cloud DB, kept clean for demos | **No automation / performance / security runs allowed** |
| **ci** | New Postgres 16 service per run; app `main` migrated + seeded (`admin`/`admin123`) + `ci/e2e-fixture.sql` (`qa_pw`, product VTB-001-36-SILV stock 100); backend :3001 (rate limit off, Ethereal mail), frontend :8080; passwords are throwaway CI values | GitHub Actions (Playwright since 21/12, LQ-70; Newman in its own job and database since 25/12, LQ-86) |
| Responsive | DevTools device toolbar (iPhone 12, 390 px) + desktop | Tester laptop |

---

# 10. Responsibilities, Staffing, and Training Needs

## 10.1 People and Roles
| Role | Resources | Responsibilities |
|---|---|---|
| **Test Lead + Product Owner + AI test engineer** | Mentor (Claude) | Drafts user stories, AC, clarifying questions and PO answers; drafts test cases (Qase import CSV), Postman, SQL, Playwright, CI, bug drafts, this plan and reports; explains every artefact (walkthrough file only for a new technique); guides execution step by step; updates this plan at every Sprint Review (§13.4) |
| **QA orchestrating AI** (Test Analyst / Tester) | Thong, full-time (~6 h/day in S1, 5 h/day Mon–Thu from 13/12) | Reviews AI output against the checklist (≥ 3 findings) and imports it into Qase; executes tests on the real app with evidence; confirms (reproduces) every defect and decides severity before logging in Jira; runs and reads API/SQL/E2E assets and fixes one error per exercise; approves report figures and **signs the Go/No-Go decision** |
| Test System Administrator / DBA | Thong | Keeps local environment and `linea_test` resettable |
| Developer | Thong (in "Dev role", S3 and S4, with Claude Code) | Fixes selected defects in a `bugfix/` branch for confirmation testing practice |

## 10.2 Staffing and Training Needs
Just-in-time training: a ≤ 15-minute knowledge doc before each technique (private learning notes), mapped to ISTQB CTFL v4.0.1, *Full Stack Testing* and course lectures 02–11 (Roadmap §5).
- **Walkthroughs**: the tester reads one per artefact and answers its interview question (~20% of the day).
- **Daily hands-on exercise without AI** (~20% of the day): one small task, e.g. write 5 test cases on the spot (Roadmap §0.4).

---

# 11. Iteration Milestones

| Milestone | Planned Start | Actual Start | Planned End | Actual End |
|---|---|---|---|---|
| Environment ready (Sprint 0) | 01/12 | 01/12 | 01/12 | 01/12 |
| Test Plan v1.0 approved | 02/12 | 02/12 | 04/12 | 03/12 (PR #5) |
| M1 story baselined (v1.1) | 02/12 | 02/12 | 03/12 | 03/12 (PR #6) |
| Test Plan v1.1 (working model v4, LQ-24) | 04/12 | 04/12 | 04/12 | 04/12 (PR #9) |
| Sprint 1 — Manual core · `v0.1.0` | 02/12 | 02/12 | 10/12 | 10/12 (M1 + M5 only) |
| M1 Auth: Run #1 P1 (LQ-14, LQ-20) | 03/12 | 04/12 | 05/12 | 06/12 (PR #10) |
| M5 Cart: stories, Run #2 P1, Run #3 P2 (LQ-16) | 05/12 | 06/12 | 07/12 | 09/12 (PR #12, #14) |
| Web GUI checklist (LQ-20) | 10/12 | 10/12 | 10/12 | 10/12 (PR #15) |
| Sprint Review 1 + Test Summary S1 (LQ-21) | 10/12 | 10/12 | 10/12 | 10/12 |
| Sprint 2 — API + Data · `v0.2.0` | 11/12 | 11/12 | 17/12 | 17/12 (PR #17–#24, 24/24 points) |
| M6 Checkout: story LQ-45, Run #4 P1 (LQ-17) | 11/12 | 12/12 | 13/12 | 13/12 (PR #18) |
| M8 Voucher: story LQ-54, Run #5 P1 (LQ-18) | 14/12 | 14/12 | 15/12 | 14/12 (PR #20) |
| API tests Postman + Newman (LQ-42) | 15/12 | 15/12 | 16/12 | 16/12 (PR #21, #22) |
| Traceability M1, M5, M6, M8 (LQ-43) | 16/12 | 17/12 | 17/12 | 17/12 (PR #23) |
| Sprint Review 2 + Test Summary S2 (LQ-44) | 17/12 | 17/12 | 17/12 | 17/12 (PR #24) |
| Sprint 3 — Playwright + CI · `v0.3.0` | 18/12 | 18/12 | 25/12 | 21/12 (PR #25–#30, 20/20 points, closed early D46) |
| D26 fixes of 5 critical bugs (LQ-67) | 18/12 | 17/12 | 18/12 | 18/12 (app PR #1–#3) |
| Run #6 confirmation + regression (LQ-68) | 19/12 | 18/12 | 19/12 | 19/12 (PR #26) |
| M9 Order status: story LQ-80, Run #7 P1 (LQ-19) | 20/12 | 19/12 | 21/12 | 21/12 (PR #27) |
| Playwright POM + 5 flows (LQ-69) | 22/12 | 21/12 | 23/12 | 21/12 (PR #28) |
| CI GitHub Actions (LQ-70) | 24/12 | 21/12 | 24/12 | 21/12 (PR #29) |
| Sprint Review 3 + Test Summary S3 (LQ-71) | 25/12 | 21/12 | 25/12 | 21/12 (PR #30) |
| Go/No-Go recommendation | ~~26/12~~ 27/12 | 25/12 | 27/12 | 25/12 (No-Go for release, Go for demo, D68) |
| Sprint 4 — Portfolio · `v1.0.0` | ~~26/12~~ 22/12 | 22/12 | ~~31/12~~ 30/12 | 28/12 (without the interview practice, LQ-88) |
| M10 Returns: story LQ-99, Run #8 P1 (LQ-82) | 22/12 | 22/12 | 24/12 | 24/12 (PR #32) |
| Fixes in the Dev role: LQ-90, 91, 103, 107 (D60, D65) | 25/12 | 24/12 | 26/12 | 25/12 (app PR #4, #5) |
| Performance + accessibility smoke (LQ-85) | 25/12 | 24/12 | 25/12 | 25/12 (PR #33) |
| Newman in CI (LQ-86) | 25/12 | 25/12 | 26/12 | 25/12 (PR #34) |
| Final regression Run #9 + Test Summary (LQ-87) | 26/12 | 25/12 | 27/12 | 25/12 (PR #35) |
| Sprint Review 4 + retrospective (LQ-89) | 27/12 | 26/12 | 27/12 | 26/12 (PR #36) |

**Status 04/12:** Sprint 1 is about **1.5 days behind** the day plan (Compass §7). **M10 Returns** is added to S1 only if time allows (Roadmap §0.5).

**Status 10/12 (Sprint Review 1):** Sprint 1 closed with M1 Auth + M5 Cart + Web GUI checklist. M6 Checkout, M8 Voucher, M9 Order status (LQ-17/18/19) moved to Sprint 2 (11–17/12). Results: `docs/reports/S1-summary.md`.

**Status 17/12 (Sprint Review 2):** Sprint 2 closed on time with 24/24 points: M6 Checkout, M8 Voucher, API tests, traceability. M9 Order status (LQ-19) moves to Sprint 3. 31 bugs open (5 critical). Results: `docs/reports/S2-summary.md`.

**Status 21/12 (Sprint Review 3):** Sprint 3 closed 4 days early with 20/20 points: 5 critical bugs fixed and confirmed, M9 Order status, Playwright on the 5 fixed flows running in GitHub Actions. No critical bug open. Sprint 4 starts 22/12 (D46). Results: `docs/reports/S3-summary.md`.

**Status 26/12 (Sprint Review 4):** the testing work of Sprint 4 is finished, one day early: 13 of 23 points. 61 bugs found in the project, 11 fixed, 50 open, none critical. Left until 30/12: README (LQ-83), public repo (LQ-84), CV and mock interviews (LQ-88), release `v1.0.0`. Results: `docs/reports/S4-summary.md`.

**Status 28/12 (release):** both repositories are public, the landing page is online and the project is released as `v1.0.0`. The test results did not change after 25/12. Left: CV and interview practice (LQ-88).

---

# 12. Risks, Dependencies, Assumptions, and Constraints

| Risk | L / I | Mitigation Strategy | Contingency |
|---|---|---|---|
| Specs ambiguous or contradictory | H / H | Review every story before test design; PO decides and records answers | Test against PO decision; log spec defect |
| Single tester, fixed 30 days | H / M | Risk-based order; reduce scope early (PROJECT-PLAN §3) | Drop §4.2 candidates first |
| Test data inadequate or DB dirty | M / M | Test-data sheet per module; clean-up SQL **before** each run, never during; one new private window per case when a cart bug leaks state (LQ-35) | Restore DB, rerun the cycle |
| Email/VNPay sandbox unavailable | M / M | Read tokens from DB for verify/reset flows; VNPay exploratory only | Mark cases *Blocked* with reason |
| Qase trial ends (~15/12) | H / L | **Happened:** exported every run and the repository by 14/12; on Free plan runs are deleted after ~30 days | Repo exports are the evidence |
| Tester forgets steps / context | M / M | Handoff file, daily report, step-by-step guides | Re-read handoff at day start |
| AI hallucinates or misses test cases (invented data, wrong expected result, uncovered AC) | H / H | AI-output review gate (§5): checklist, sample ≥ 10 high-risk cases, ≥ 3 findings; traceability by AC tag | Fix the cases before import; add missing ones; record the miss in the walkthrough |
| Over-reliance on AI → tester weak in manual interview tasks | M / H | 20% of each day hands-on without AI; mock interviews D28–D29 done by hand | Extra manual drills in S4 |
| Qase CSV import header mismatch (rows rejected or fields lost) | M / M | Keep the v2 import format; import a small sample first and check fields in Qase | Fix the header and re-import; never edit the export by hand |
| Mid-sprint scope change (LQ-23, working model v4) disturbs the Sprint 1 plan | M / M | **Happened:** Sprint 1 delivered 2 of 5 modules; re-planned 08/12, M6/M8/M9 moved to S2 (§4.1) | Re-plan S2 at Sprint Review 1; drop §4.2 candidates first |
| App docs match only ~40% of real behaviour (docs written after the code) | H / H | Multi-oracle: real app, DB, code read by Test Lead, PO decision; code/docs mismatch = clarification, not a bug | Record the PO decision in the story; retest |
| Sprint 2 overload: M6, M8, M9 moved in on top of API + Data work | H / M | **Handled:** M9 moved to S3 at planning (D1), P1 only; M6 and M8 finished one day early each | – |
| Test data drifts between runs (stock used up, price edited, token expired) → invalid or falsely green results | H / M | **Happened 16/12** (4 invalid runs): readiness check before every run (rule 12), need × 2 + 1, every data change logged | Restore the data, rerun, record it in the learning log |
| Jira fields inconsistent with decisions (labels, severity) → wrong report figures | M / M | **Happened 17/12** (10 bugs fixed at the review): check module + `sev-*` label when a bug is created | Fix in Jira and export again; never edit the export |
| Regression cases never run while bugs stay unfixed | M / M | **Handled 19/12:** Run #6 ran LINEA-161, 164, 165 as "still open" checks (162, 163 skipped, D34) | Postman collections act as API regression for LQ-61..64 |
| AI/mentor writes a wrong expected result or hands over unfinished data | M / M | **Happened S3:** 2 wrong expected results in M9 (cancel banner, note limit 300 vs 200), Playwright slug not filled before the first run; expected results now come from the screen under test and the FE limit | Retest with spare data; record the miss in the learning log |
| A correct fix wakes dormant code (regression) | M / M | **Happened 19/12:** LQ-55 fix returned `minOrderValue` and caused LQ-72; regression cases are chosen around the changed code (D34) | Log the regression bug, link it to the fix |
| CI depends on the app repository | L / M | **Reduced 28/12:** the app repo is public, so no token can expire; both parts are installed from their lock files | Use the tag `qa-tested-2026-12-25` in the workflow |
| Local E2E runs use up stock of VTB-001-36-SILV (−3 per run) | H / L | CI uses its own database; local stock refilled through admin Kho hàng and logged | Refill, rerun |
| Test cases miss edge cases or do not match the app | H / H | **Happened S1–S4:** only 23 of 61 bugs were found by a planned case. Feature map and edge-case list agreed before test design (D69) | Charter after the run; add a case for each bug found outside the cases |
| Reused cases carry old data (order codes, expired vouchers) | H / M | **Happened 25/12** (Run #9, 7 cases): the case itself is updated in Qase before the run is created (rule 12) | Mark the case Blocked, fix the case, run it again |
| Pass rate read as the quality of the whole app | M / H | **Happened 25/12:** 69% covers only the written cases. Every report lists what was not tested | Correct the report, tell the reader |
| 4 modules and 32 of 55 pages never tested | H / H | Listed in `docs/reports/S4-summary.md` §3; no real release (D68) | Test them in the order of §4.2 |
| Vulnerable packages in the app (`npm audit` 25/12: 1 critical in the backend, 4 in the frontend) | M / H | Reported in the Test Summary; not checked yet whether they can be attacked | Update the packages, run the regression again |
| Fixed end date (30/12) without a buffer day | M / M | Work moved forward, cut order in `S4-planning.md` §7 | Drop the landing page, then the second mock interview |

| Dependency between | Potential Impact | Owners |
|---|---|---|
| Story baseline (v1.1) → test design | Test cases built on unclear AC must be reworked | PO, Tester |
| Test cases S1 → Playwright S3 | E2E scripts reuse S1 cases and data | Tester |
| Seed data → all cycles | Missing roles/products block tests | Tester (DBA role) |

| Assumption to be proven | Impact if incorrect | Owners |
|---|---|---|
| Local environment is representative of production behaviour | Env-specific defects missed | Tester |
| Seed provides ADMIN, STAFF, CUSTOMER accounts and products with stock | Extra data-prep time | Tester |
| Admin changes during a run (e.g. a product set to inactive) do not affect other cases | Wrong precondition, false fail (seen 08/12: Topaz inactive) | Tester |

| Constraint on | Impact on test effort | Owners |
|---|---|---|
| Gray-box: the Test Lead may read code to find risks, but expected results come from the PO and users, not from the code | Risk of accepting buggy behaviour as "intended" if code is copied | PO, Tester |
| No real payments, no production DB | Payment tested in sandbox only | PO |
| Free tool tiers | Limited reports/integrations | Test Manager |

---

# 13. Management Process and Procedures

## 13.1 Measuring and Assessing the Extent of Testing
Metrics: AC coverage, execution coverage, pass rate, defects by severity/module, defect status trend. Source: Qase + Jira, consolidated in the Test Summary Report.

## 13.2 Assessing the Deliverables of this Test Plan
Every deliverable goes through a Pull Request reviewed against **Definition of Done** (Compass §8) before squash merge into `main`.
- **AI-output review gate:** no AI-drafted artefact enters Qase, Jira or `main` before the tester has reviewed it (§5: checklist, ≥ 10 high-risk cases sampled, ≥ 3 findings). From M5 the review is done in the chat, ≤ 10 cases at a time, and findings go to the learning log.
- **Feature map gate (D69):** no test case is written before the tester has explored the function and both have agreed on its feature map (§5 step 0).
- **Document twins:** a change to a `.md` that has a `.docx` twin (this plan) is Done only when the `.docx` is rebuilt and `--check` passes in the same commit.

## 13.3 Problem Reporting, Escalation, and Issue Resolution
- Blocked > 45 minutes → ask the Test Manager immediately.
- Spec unclear → clarifying question to the PO (M1: `docs/clarifications/`; M5+: *Open questions* in the Jira Story), never guess the expected result.
- S1/S2 defect → notify PO the same day; PO sets priority.
- **Reproduced before logged:** the AI drafts a defect from the tester's notes and screenshots; it is logged in Jira only after the tester has reproduced it and decided its severity.

## 13.4 Managing Test Cycles
Each cycle: confirm entry criteria (§6.2.1) → run in Qase → log defects → exit criteria (§6.2.2) → Sprint Review.

**Sprint-end rule (set 10/12, mandatory):** at every Sprint Review this plan is checked **section by section against what really happened** in the sprint, not only the dates. The PR of the Sprint Review is not Done until:
1. §1.2 and §5: approach and module loop match how the sprint was really worked.
2. §4.1: modules done / moved, with the reason; next sprint scope.
3. §5.2: technique, tools and success criteria of each test type used, plus the sprint result.
4. §6.2 and §7: run naming, export paths and file names match the repo.
5. §9: tools, plans (trial / free), environment and accounts are current.
6. §11: actual start and end dates with PR numbers.
7. §12: risks that happened are marked, new risks, assumptions and constraints added.
8. Revision History row lists the sections changed; the `.docx` is rebuilt and `--check` passes.
9. The Test Summary Report (`docs/reports/S<n>_*`) and the Jira bug export are in the same PR.

## 13.5 Traceability Strategies
Story (`US-M1-02`) → AC (`AC2`) → Qase case (`LINEA-12`, tag `US-M1-02-AC2`) → Qase run → Jira bug (links Qase case ID + commit hash). Coverage gaps are visible in the generated `test-cases/traceability.csv` (column *Covered*). From M5 the Story is a Jira key (tag e.g. `LQ-34-AC4`) and the Qase defect title is the Jira link.

## 13.6 Approval and Signoff
| Role | Name | Decision | Date |
|---|---|---|---|
| Test Manager / PO | Mentor | Approved | 27/12/26 |
| Tester (reviewer) | Thong | Reviewed | 27/12/26 |
