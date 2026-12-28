# Evidence

Raw files behind the numbers in the reports. For readable versions, start with [test-cases/](../test-cases/README.md) and the [handover documents](../README.md#handover-documents).

| Folder | Content | Open first |
|---|---|---|
| [jira-export/](jira-export/) | Bug list from Jira at the end of each sprint | [jira-export_S4.csv](jira-export/jira-export_S4.csv): all 61 bugs until 25/12/2026 |
| [sql/](sql/) | Read-only queries that checked the test data before a run, and orders, payments and stock after it | [S4-run9-stock.sql](sql/S4-run9-stock.sql): rebuilds the stock after every change |
| [LQ-68/](LQ-68/) | Newman reports of the API tests, 18/12/2026 | `newman-Checkout.html`: download it and open it in a browser |
| [LQ-69/](LQ-69/README.md) | Results of the first Playwright runs, with the failed ones | [README](LQ-69/README.md) |
| [qase-export/](qase-export/) | Test cases and run results as exported from Qase | [S4-regression_run9_qase-export.csv](qase-export/S4-regression_run9_qase-export.csv): the final run |

Real email addresses are masked in the exports.
