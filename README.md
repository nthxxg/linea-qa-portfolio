# Linea Jewelry: QA Portfolio

[![E2E (Playwright)](https://github.com/nthxxg/linea-qa-portfolio/actions/workflows/e2e.yml/badge.svg?branch=main)](https://github.com/nthxxg/linea-qa-portfolio/actions/workflows/e2e.yml)
[![API (Newman)](https://github.com/nthxxg/linea-qa-portfolio/actions/workflows/api.yml/badge.svg?branch=main)](https://github.com/nthxxg/linea-qa-portfolio/actions/workflows/api.yml)

I am Thong, an intern tester. In December 2026 I tested [**Linea Jewelry**](https://github.com/nthxxg/linea-accessorize-jewelry), a full-stack online jewelry shop (React, Express, PostgreSQL), from requirements to a test report: manual, API, SQL, automation and CI.

**[Open the landing page](https://nthxxg.github.io/linea-qa-portfolio/)** for a one-page summary, where you can try the refund bug yourself.

> **Final result (25/12/2026):** No-Go for a real release, Go for a local demo. No critical bug is open, but 23 major bugs are, and a large part of the app was not tested. [Read the Test Closure Report (PDF)](deliverables/01_Linea_Test-Closure-Report.pdf).

![Bug LQ-90: an order of 430,000 VND was refunded 600,000 VND](docs/images/lq-90-refund.svg)

One of the 6 critical bugs, all fixed. [Read how it was found, fixed and retested](docs/bug-stories.md#1-a-refund-larger-than-the-payment).

## Handover documents

| Document | Content |
|---|---|
| [Test Closure Report (PDF)](deliverables/01_Linea_Test-Closure-Report.pdf) | Release decision, results by module, exit criteria, risks and next steps |
| [Bug Report (Excel)](deliverables/02_Linea_Bug-Report.xlsx) | 61 bugs with steps, expected result, actual result, severity and status |
| [Test Cases (Excel)](deliverables/03_Linea_Test-Cases.xlsx) | 158 test cases with steps, test data and last result |
| [Test Summary Report (Excel)](deliverables/04_Linea_Test-Summary-Report.xlsx) | Results and bug severity by function |
| [GUI Checklist (Excel)](deliverables/05_Linea_GUI-Checklist.xlsx) | 100 checks on 4 page types |
| [Test Plan (PDF)](deliverables/06_Linea_Test-Plan.pdf) | Scope, risks, test approach, entry and exit criteria, schedule |

GitHub does not show Excel files in the browser. [Open them on Google Drive](https://drive.google.com/drive/folders/1m7610NxAglcF6TmIIHtEUuVRA5An9vbN), or read the test cases and results as CSV in [test-cases/](test-cases/README.md).

## Start here

| If you have | Open |
|---|---|
| 1 minute | Section 1 of the [Test Closure Report](deliverables/01_Linea_Test-Closure-Report.pdf) |
| 5 minutes | [3 bug stories](docs/bug-stories.md): how each bug was found, fixed and retested |
| 10 minutes | [Final test summary](docs/reports/S4-summary.md) and [performance report](perf/performance-report.md) |

| Looking for | Where |
|---|---|
| Test plan, readable on GitHub | [docs/01-test-plan.md](docs/01-test-plan.md) |
| Requirements: user stories and acceptance criteria | [docs/stories/](docs/stories/), one file per module |
| Test cases, results, traceability | [test-cases/](test-cases/README.md) |
| Raw evidence: Jira and Qase exports, SQL checks, API reports | [evidence/](evidence/README.md) |
| Playwright tests | [e2e/](e2e/README.md) |
| API tests (Postman, Newman) | [api/](api/README.md) |
| Decisions, sprint by sprint | [docs/reports/](docs/reports/) |

## Results

| What | Number |
|---|---|
| Modules with test cases | 6 of 13: sign-in, cart, checkout, voucher, order status, returns |
| Test cases | 158 written, 117 run in 9 test runs |
| Last result of each case | 80 passed, 37 failed (68% of the cases run, not of the whole app) |
| Acceptance criteria | 70 of 70 have a test case, 66 were run |
| Bugs reported until 25/12/2026 | 61: 6 critical, 27 major, 27 minor, 1 cosmetic |
| Bugs fixed and retested | 11, including all 6 critical ones. 50 are open: 23 major, 26 minor, 1 cosmetic |
| Automated tests in CI | 8 Playwright tests, and 56 API checks with Newman |
| Performance and accessibility | 5 of 7 criteria passed |

**The API job is green, but 16 of its 56 checks fail.** They all belong to 8 bugs that are already reported and still open. The job turns red only for a new problem ([how it works](e2e/README.md#api-tests-in-ci-lq-86)).

## 3 bugs worth reading

| Bug | Why it matters |
|---|---|
| [An admin could refund more than the customer paid](docs/bug-stories.md#1-a-refund-larger-than-the-payment) | An order of 430,000 VND was refunded 600,000 VND |
| [The public API showed the shop's cost price](docs/bug-stories.md#2-the-shops-cost-price-in-a-public-api) | Anyone could see the shop's margin without signing in |
| [One cart bug was hiding three more](docs/bug-stories.md#3-one-cart-bug-hiding-three-more) | After the first fix, each page reload doubled the quantity |

## One rule, from requirement to retest

| Step | Evidence |
|---|---|
| 1. Rule | The highest refund is the amount paid minus the shipping fee ([decisions D49, D50](docs/reports/S4-planning.md#3-discussion-and-decisions)) |
| 2. Requirement | [Story LQ-99](docs/stories/M10-return.md), acceptance criteria AC3 and AC5 |
| 3. Test case | LINEA-235: try 1 VND above the maximum ([M10 cases](test-cases/M10-return_cases.csv)) |
| 4. Run | Run 8: failed, 750,001 was accepted when the maximum was 750,000 ([all results](test-cases/test-results.csv)) |
| 5. Bug | LQ-90, critical |
| 6. Fix and retest | Fixed on 24/12, 8 manual checks passed ([bug story 1](docs/bug-stories.md#1-a-refund-larger-than-the-payment)). Run 9: passed ([all results](test-cases/test-results.csv)) |

## Tools

Qase · Jira · Postman and Newman · Playwright (TypeScript) · SQL on PostgreSQL · k6 · Lighthouse · GitHub Actions

## How I worked, and how AI was used

This was a learning project. Claude (AI) acted as my mentor. It proposed business rules and drafted most of the documents, test cases and test scripts.

My part: I ran the manual tests on the real app, checked the results in the database, confirmed each bug before reporting it, and decided the business rules and the final Go/No-Go. I also fixed some bugs with Claude Code, then retested them.

AI made mistakes too. For example, 4 API checks were green although the API gave the wrong answer. They were found by reading the log of the first CI run.

## Limits

- **Not tested:** VNPay payment, stock and goods receipt, reports, the low-risk modules, and 32 of the 55 pages. The full list is in the [final report](docs/reports/S4-summary.md#3-what-was-tested-and-what-was-not).
- The final results are for the app version `e943cb8` (tag `qa-tested-2026-12-25` in the app repository).
- Everything ran on a local or CI database with a small amount of data, never on production.
- Performance was a small check with 10 virtual users, not a full load test.
- Playwright covers 5 critical flows in Chromium only.
- Known limitation: one product in two materials cannot have a separate price and weight in the admin form (LQ-112, [decision D75](docs/reports/S4-planning.md#3-discussion-and-decisions)).
- Jira and Qase are private. Their exports are in this repository.

