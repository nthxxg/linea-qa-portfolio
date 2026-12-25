// LQ-85: small load test for the product list API (perf/performance-test-plan.md, sections 3-5).
// Try-out, 1 request:  k6 run -e TRY=1 perf/products-list.k6.js
// Real run:            k6 run perf/products-list.k6.js      (repeat 3 times)
// Local only: never point this at Neon or a public site.
import http from 'k6/http';
import { check, sleep } from 'k6';

const URL = 'http://localhost:3001/api/products?limit=24';
// The 4 sort options a customer can pick on the list page ('' = featured, the default)
const SORTS = ['', '&sort=newest', '&sort=price_asc', '&sort=price_desc'];

const tryOut = { scenarios: { steady: { executor: 'shared-iterations', vus: 1, iterations: 1 } } };

const realRun = {
  scenarios: {
    // 0 -> 10 virtual users in 10 s, not judged
    warmup: {
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [{ duration: '10s', target: 10 }],
      gracefulStop: '5s',
    },
    // 10 virtual users for 60 s, this part is judged
    steady: { executor: 'constant-vus', vus: 10, duration: '60s', startTime: '15s' },
  },
  thresholds: {
    'http_req_duration{scenario:steady}': ['p(95)<500'], // criterion 5, in ms
    'checks{scenario:steady}': ['rate>0.99'], // criterion 6, less than 1% bad answers
    'http_reqs{scenario:steady}': ['count>400'], // validity B: "no data" must not look like a pass
  },
};

export const options = {
  summaryTrendStats: ['med', 'p(95)', 'max', 'count'],
  ...(__ENV.TRY ? tryOut : realRun),
};

export default function () {
  const res = http.get(URL + SORTS[__ITER % SORTS.length], { tags: { name: 'GET /api/products' } });
  check(res, {
    'status 200 and the list has products': (r) => r.status === 200 && r.json('data').length > 0,
  });
  sleep(1); // think time: the customer looks at the list
}
