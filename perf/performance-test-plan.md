# Performance test plan (LQ-85)

**Status:** the 7 criteria in section 3 were approved on 24/12/2026, before any measurement (D63). Measured on 25/12/2026: [report](performance-report.md).

**Sources:** ISTQB CT-PT Syllabus 2018 (**PT**, with page numbers) · *Full Stack Testing*, chapter 8 (**FST**) · Google, k6 and W3C documentation (links at the end) · the code of the app. **[Project]** marks a limit chosen for this project, not an industry standard.

## 1. Approach

| Question | Answer for Linea | Source |
|---|---|---|
| Why measure? | Find large problems and get a baseline to compare with after a fix | PT p. 34 |
| Where? | Web pages and API. A fast API does not mean a fast page, because the browser still loads images and runs JavaScript | FST ch. 8 |
| With what? | Lighthouse for pages, k6 for the API | Section 6 |
| Which test type? | A small load test, often called a performance smoke test | PT p. 12 |
| When is a number trusted? | When all 5 checks in section 4 pass | PT p. 11, own trial with k6 |
| What can it not tell? | How many customers a production server can handle | PT p. 48 |

## 2. What to measure first, by risk

| Layer | Flow | Risk for the shop | When |
|---|---|---|---|
| 1 | Home, product list, product detail | Slow pages, customers leave before they buy | Now (LQ-85) |
| 2 | Several customers use the last voucher or buy the last item at the same time | Wrong money, wrong stock | Later, as a separate task. Judged by right or wrong, not by speed |
| 3 | Search, cart and checkout under load | Slow or failed orders at busy times | Later, needs test accounts and a way to restore the data |
| 4 | Stress, spike and endurance tests | The shop goes down during a sale | When there is a separate server |

Layer 2, seen in the code but not reproduced, so not a bug yet:
- **Stock:** the database refuses negative stock, so overselling is unlikely. The message for the second customer must be checked.
- **Voucher:** the API checks the usage count first and adds to it later, with no lock in between. Two orders at the same time might both use the last one.

## 3. Pass criteria (D63)

| # | What | Pass when | How | Limit from |
|---|---|---|---|---|
| 1 | LCP: the largest content is shown | ≤ 2.5 s | Lighthouse mobile, 5 runs per page, median | Google |
| 2 | CLS: the layout moves while loading | ≤ 0.1 | Same | Google |
| 3 | TBT: the page is blocked while loading | ≤ 200 ms | Same | Google |
| 4 | Accessibility score | ≥ 90 of 100 | Same | [Project] |
| 5 | p95 of `GET /api/products?limit=24` | < 500 ms | 10 virtual users, 1 s pause between calls, 3 runs, all 3 must pass | [Project], Test Plan §5.2.5 |
| 6 | Bad requests | < 1% | Bad = not HTTP 200, or HTTP 200 with an empty list | [Project] |
| 7 | Add to cart with the keyboard only | Possible | By hand: focus is always visible, no trap, logical Tab order | WCAG 2.2 |

- Pages for criteria 1 to 4: `/`, `/danh-muc/cua-hang`, `/san-pham/lac-tay-bac-dinh-da-060275`.
- Google sets its limits for real users. Using them for Lighthouse on a local computer is a project choice.
- The limits do not change after the numbers are known. A failed criterion becomes a bug report.

**Terms**
- **p95:** 95% of the requests are faster than this value. An average would hide a few very slow requests.
- **Think time:** the pause of a customer between two actions.
- **Throughput:** requests handled per second.
- **Steady state:** the period when all 10 users are active and the load is stable. Only this period is judged.

## 4. Are the numbers valid?

During preparation, k6 was run against a mock server that was switched off. The p95 line was still green, with the value 0. So validity is checked before pass or fail.

| | Check | If not |
|---|---|---|
| A | The Lighthouse screenshots show real products | Drop the run, fix the environment |
| B | Each k6 run has more than 400 requests in the steady state [Project] | The server is off, the script is wrong, or the API is too slow |
| C | The CPU stays below 80% | Close other apps, run again |
| D | The p95 of the 3 runs differs from the median by at most 20%, or at most 20 ms [Project] | Report "not stable" and look for the cause |
| E | Every accessibility issue is recorded, even with a score of 90 or more | Add it to the report |

An invalid run is repeated and the reason is written down. It is never removed silently.

## 5. Load design for k6

- **One customer** (operational profile): a guest opens the product list (at most 24 items per page, 8 active products in `linea_test`), looks at it for about 1 second, then changes the sort order.
- **All customers** (load profile): 10 s to reach 10 users (not judged), then 60 s steady state (judged). Repeated 3 times.
- **Expected throughput** (PT p. 44): users ÷ (response time + think time). With 0.1 s per response: 10 ÷ (0.1 + 1) ≈ 9 requests per second, about 540 per run.
- **Sort orders used in turn:** default, `newest`, `price_asc`, `price_desc`. Calling one address again and again would mostly measure the cache (PT p. 47).

## 6. Tools (selection criteria: PT p. 56–57)

| | Lighthouse (with Lighthouse CI) | k6 |
|---|---|---|
| Good for | Web pages in Chrome | REST API |
| Strong points | Runs 5 times, finds the median run, also checks accessibility | Short JavaScript script, judges the limits by itself |
| Weak points | The slow network is simulated, only some accessibility issues are found | Does not measure the page or the CPU |
| Covered by | Criterion 7, by hand | Lighthouse and the system monitor |
| Easy mistake | The default is 3 runs and the best value: set 5 runs and the median | A `check` only records, a `threshold` decides pass or fail |

## 7. Process

| Step | Source | Work | Output |
|---|---|---|---|
| 1. Plan | PT p. 33–37 | Agree on section 3 | D63 |
| 2. Design the load | PT p. 40–45 | Section 5 | Load profile |
| 3. Prepare | PT p. 45–49 | Install the tools, build the app, check the data, try with 1 user | Environment and scripts |
| 4. Run | PT p. 50–51 | k6 3 times, then Lighthouse on 3 pages 5 times, never together. Keyboard check by hand | Raw results |
| 5. Analyse and report | PT p. 51–54 | Read in this order: valid, errors, p95, maximum | One-page report, bugs |

The maximum is always read too. In a trial with a mock server that froze for 5 seconds, the p95 was only 23 ms. Only the maximum (4.3 s) showed the problem.

## 8. Risks seen in the code before the run (static testing, PT p. 13)

These were predictions. They became bugs only after the measurement.

| Risk | Sign | Criterion |
|---|---|---|
| Slow home page on mobile | The banner image is 2.8 MB, about 14 s on the simulated network (1.6 Mbps) | 1 |
| Every page is heavy | All JavaScript is in one file of about 2 MB | 1, 3 |
| The API gets slower as the shop grows | The list reads all images and ratings of every product | 5, may not show with little data |

## 9. Environment and limits

- **Frontend:** production build on port 8080, the only port the API accepts. Not the development server.
- **Database:** local `linea_test`. Never the hosted database.
- **Backend:** development mode, logs every SQL query, so it may be slower than in production.
- k6, the app and the database share one computer and its CPU.
- **Little data:** 8 active products. No fake products were added, so criterion 5 is only true for this amount of data.
- **No real network:** the report says "10 virtual users, about 10 requests per second", not "the system handles 10 customers".
- **INP** (delay after a click) is not measured.

---
**References:** ISTQB CT-PT Syllabus 2018, © ISTQB · Gayathri Mohan, *Full Stack Testing*, ch. 8 · [Core Web Vitals](https://web.dev/articles/vitals) · [TBT](https://web.dev/articles/tbt) · [Lighthouse variability](https://github.com/GoogleChrome/lighthouse/blob/main/docs/variability.md) · [Lighthouse throttling](https://github.com/GoogleChrome/lighthouse/blob/main/docs/throttling.md) · [k6 checks](https://grafana.com/docs/k6/latest/using-k6/checks/) · [k6 CPU limits](https://grafana.com/docs/k6/latest/testing-guides/running-large-tests/) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
