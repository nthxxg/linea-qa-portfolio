# e2e · Playwright tests (LQ-69)

Five critical flows from Sprint 3 Planning (D27–D33), one per bug fixed in D26.

| Spec | Flow | Bug |
|---|---|---|
| `auth.setup.ts` | sign in once, save session to `.auth/` (gitignored) | — |
| `01-auth.spec.ts` | 1a sign in: valid, wrong password | — |
| `02-cart-sync.spec.ts` | 2 cart: sign out empties, sign in restores, reload ×3 keeps qty 1 | LQ-35, LQ-65 |
| `03-guest-cod.spec.ts` | 3 guest COD order, shipping 30,000 | LQ-61 |
| `04-voucher.spec.ts` | 4 percent voucher cap · 5 fixed voucher above subtotal | LQ-55, LQ-56 |
| `99-password-change.spec.ts` | 1b old session ends after password change (runs last) | LQ-30 |

## Run
```bash
cd e2e
npm install && npx playwright install chromium   # first time
cp .env.example .env                              # fill passwords + GUEST_EMAIL
npx playwright test                               # all flows
npx playwright test tests/02-cart-sync.spec.ts    # one flow
npx playwright show-report                        # HTML report
```
App must run locally on `linea_test` (never Neon). Layout: `pages/` Page Objects · `fixtures.ts` · `utils/` API helpers, test data, network mock.

## Test data (CLAUDE.md rule 12)
One full run uses 3 units of the variant in `utils/test-data.ts` (orders in flows 3, 4, 5) and 2 vouchers it creates and switches off itself. Readiness SQL:
```sql
SELECT p.slug, p.name, pv.sku, pv."stockQuantity", pv.price, pv."discountPrice", pv."isActive",
       string_agg(a.name || '=' || a.value, ', ') AS attrs
FROM product_variants pv
JOIN products p ON p.id = pv."productId"
LEFT JOIN product_variant_attributes a ON a."variantId" = pv.id
WHERE pv.sku = 'VTB-001-36-SILV'
GROUP BY p.slug, p.name, pv.sku, pv."stockQuantity", pv.price, pv."discountPrice", pv."isActive";
```
Needed: stock ≥ 7 (3 per run × 2 + 1), price between 110,000 and 990,000. Refill stock by SQL when low (decision 3B) and log it in the learning log.
