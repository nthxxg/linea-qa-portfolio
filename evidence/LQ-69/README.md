# LQ-69 · Playwright run evidence (21/12/2026, local `linea_test`, Chromium)

The HTML report is **not committed**: its step list shows the values typed into fields (`Fill "…"`), including the test password. Results are copied here from the terminal (list reporter).

| Run (VN time) | Command | Result | Note |
|---|---|---|---|
| 14:42 | `npx playwright test` (flow 1 only) | 4 passed | setup + 1a ×2 + LQ-30 |
| 14:56 | `npx playwright test` | 3 passed, 4 failed, 1 did not run | test data: slug still `FILL_FROM_SQL` ("Không tìm thấy sản phẩm") |
| 15:01 | `npx playwright test` | 3 passed, 4 failed, 1 did not run | locators: 2 links per cart line; `.or()` strict mode violation |
| 15:04 | `npx playwright test` | 6 passed, 1 failed, 1 did not run | order API has no `subtotal` field → NaN (root cause of LQ-51) |
| 15:05 | `npx playwright test` | **8 passed** | all 5 flows green |
| 15:07 | `npx playwright test --repeat-each=3` | 10 passed | only LQ-30 repeated: dependency projects are not repeated |
| 15:12 | `npx playwright test --project=chromium --repeat-each=3` | **19 passed, 0 flaky** | flows 1a–5 ×3 |

| Spec | Flow | Bug guarded |
|---|---|---|
| `01-auth.spec.ts` | 1a sign in (valid, wrong password) | — |
| `02-cart-sync.spec.ts` | 2 cart sign-out / restore, reload ×3 | LQ-35, LQ-65 |
| `03-guest-cod.spec.ts` | 3 guest COD, shipping 30,000 | LQ-61 |
| `04-voucher.spec.ts` | 4 percent cap · 5 fixed above subtotal | LQ-55, LQ-56 |
| `99-password-change.spec.ts` | 1b old session ends after password change | LQ-30 |

Data used (rule 12): VTB-001-36-SILV stock 27 → 9 (18 orders since 14:50 VN, 3 per full run); 16 vouchers `PW_*` created and all switched off by the tests; new account `qa_pw`.
