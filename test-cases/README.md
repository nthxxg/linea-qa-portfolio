# Test cases and results

Test cases and runs live in Qase, bugs in Jira. The files here are generated from their exports, so please do not edit them by hand.

| File | One row is | Use it to see |
|---|---|---|
| [M1-auth_cases.csv](M1-auth_cases.csv) | one step of a test case | Sign-up, sign-in, password reset (62 cases) |
| [M5-cart_cases.csv](M5-cart_cases.csv) | same | Cart (27 cases) |
| [M6-checkout_cases.csv](M6-checkout_cases.csv) | same | Checkout (11 cases) |
| [M8-voucher_cases.csv](M8-voucher_cases.csv) | same | Vouchers (15 cases) |
| [M9-order_cases.csv](M9-order_cases.csv) | same | Order status and cancellation (17 cases) |
| [M10-return_cases.csv](M10-return_cases.csv) | same | Returns and refunds (16 cases) |
| [regression_cases.csv](regression_cases.csv) | same | Cases written for fixed or known bugs |
| [test-results.csv](test-results.csv) | one case in one run | What passed or failed in Runs 1 to 9, with the actual result and the bug |
| [traceability.csv](traceability.csv) | one acceptance criterion | Which cases cover it and their last result |
| [bugs-to-cases.csv](bugs-to-cases.csv) | one bug | Severity, status, how it was found, its test cases |
| [gui-checklist.csv](gui-checklist.csv) | one check | Web GUI checklist for 4 page types |

**Short on time?** Open [test-results.csv](test-results.csv) and search for `Failed`.

## How to read a test case

- Rows with the same Case ID belong together. The title, requirement, technique and priority are on the first row.
- `Setup` rows describe the starting state. The numbered rows are the steps.
- An empty expected result means that the step only prepares the next one.
- Texts in Vietnamese are the real labels of the app, for example "Đăng ký" (sign up).

## Names used in the cases

The older cases (M1, M5, M6) use names in braces instead of fixed values.

| Name | Value in the test database |
|---|---|
| `{customer_a}`, `{customer_b}` | Test customers `qa_a` and `qa_05` |
| `{customer_a_email}`, `{existing_username}`, `{existing_email}` | Username and email of `qa_a` |
| `{new_username}`, `{new_email}` | A username and email that were never used, new for each case |
| `{unverified_user}` | A new account whose verification link was not opened |
| `{disabled_user}` | `qa_locked`, disabled by an admin |
| `{unknown_username}`, `{unknown_email}` | Values without an account |
| `{valid_form}`, `{valid_phone}` | A complete valid checkout form, phone `0912345678` |
| `{guest_email}` | Email of a guest, new for each case |
| `{variant_a}`, `{variant_low}` | Earrings, SKU `BT-Piper-Hoop-WHIT` (stock 5 in the cart cases) |
| `{variant_b}` | Ring, SKU `NV-001-6-YELL` |
| `{product_multi}` | The same ring in two materials, stock 1 each |
| `{variant_oos_size}`, `{product_oos}` | A size and a product that are out of stock |
| `{product_temp}` | A product that an admin switches off during the case |
| `{{token}}`, `{{adminToken}}`, `{{baseUrl}}` | Postman variables |

In the M6 cases, `SQL-1` and `SQL-2` are these queries. In the other cases the query is in the Test data column.

```sql
-- SQL-1: newest orders
SELECT "orderCode", ("userId" IS NOT NULL) AS member, "recipientName", "recipientPhone",
       subtotal, "shippingFee", "discountAmount", "totalAmount", "createdAt"
FROM orders ORDER BY "createdAt" DESC LIMIT 5;

-- SQL-2: stock of the test products
SELECT sku, "stockQuantity", "isActive" FROM product_variants
WHERE sku IN ('BT-Piper-Hoop-WHIT', 'NV-001-6-YELL');
```

## How the files are made

```
python3 tools/build-test-cases.py
python3 tools/build-traceability.py
```

The raw Qase exports are in [evidence/qase-export/](../evidence/qase-export/). Tester notes first written in Vietnamese were translated with a reviewed word list ([tools/data/](../tools/data/)).
