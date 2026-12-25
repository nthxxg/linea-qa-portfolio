# Performance + Accessibility Smoke: Report (LQ-85)

**Date:** 25/12/2026 · **Tester:** Thong · **Plan and criteria:** [performance-test-plan.md](performance-test-plan.md) (D63, set before the run)

## 1. Conclusion

**5 of 7 criteria passed.** The product API is fast and stable at a small load. The pages are too heavy for mobile: LCP fails on all 3 pages. Accessibility fails on 2 of 3 pages, but a customer can add a product to the cart with the keyboard only.

## 2. Results

| # | Criterion | Limit | Home | Product list | Product detail | Result |
|---|---|---|---|---|---|---|
| 1 | LCP (largest content shown) | ≤ 2.5 s | 47.3 s | 11.8 s | 11.5 s | ❌ Fail |
| 2 | CLS (layout moves while loading) | ≤ 0.1 | 0 | 0 | 0 | ✅ Pass |
| 3 | TBT (page blocked while loading) | ≤ 200 ms | 35 ms | 30 ms | 23 ms | ✅ Pass |
| 4 | Accessibility score | ≥ 90 | 91 | 86 | 83 | ❌ Fail (2 of 3 pages) |

Each value is the median of 5 Lighthouse runs (mobile, simulated slow 4G).

| # | Criterion | Limit | Run 1 | Run 2 | Run 3 | Result |
|---|---|---|---|---|---|---|
| 5 | p95 of `GET /api/products` | < 500 ms | 14.6 ms | 14.5 ms | 15.6 ms | ✅ Pass |
| 6 | Bad requests | < 1% | 0 of 600 | 0 of 600 | 0 of 600 | ✅ Pass |

| # | Criterion | Result |
|---|---|---|
| 7 | Add to cart with the keyboard only | ✅ Pass. Size, quantity and "Thêm vào giỏ" all work with Enter; focus is visible, no trap, logical order |

**The numbers are valid** (plan §4): real products in the Lighthouse screenshots, 600 requests per k6 run (more than 400 needed), CPU about 3% used, the three p95 values within 8%. Slowest API request: 41 ms.

## 3. Issues found

| Jira | Issue | Evidence |
|---|---|---|
| LQ-104 | Pages load too slowly on mobile | Page weight 18.5 / 10.4 / 4.8 MB. A 2.8 MB banner PNG, a 3.5 MB product photo, two menu images (2.8 MB) loaded on every page, about 70% of the JavaScript unused on first load |
| LQ-105 | Buttons without a name for screen readers | 5 buttons: quantity `−` and `+`, 2 image dots, sort box |
| LQ-106 | Footer text too light | Contrast 3.66:1 on 21 texts, 4.5:1 needed |
| LQ-103 | Public API returns the cost price | `costPrice` has a value for all 8 products, without sign-in |
| LQ-107 | Public API lists hidden products | `?status=INACTIVE` (one of the values tried) returns 2 hidden products, without sign-in |

LQ-103 and LQ-107 are security issues, found by reading the code and the API response during this check.

Recorded, no bug: colour buttons are 22 px and image dots 8 px (24 px recommended), and one heading level is skipped on each page.

## 4. Environment

Mac (Apple chip) · app commit `1d71503`, production build on port 8080 · backend in development mode · local `linea_test`, 8 active products · Node 24.9.0 · k6 2.4.0 · Lighthouse 13.9.0 (Lighthouse CI 0.18.0) · k6 load: 10 virtual users, 1 s pause, about 10 requests per second, 3 runs of 60 s.

## 5. Limits and next steps

- This is a smoke check on one computer. It does not show how many customers a production server can handle.
- The API result is only true for 8 products. Measure again with more data.
- LCP is simulated, so use it to compare before and after a fix, not as the real waiting time of a customer.
- Not measured: INP (delay after a click), checkout under load, screen reader use.
- **Fix first:** resize and compress the images, load the menu images only when the menu opens, then run `bash perf/run-lighthouse.sh` again.
