import { defineConfig, devices } from '@playwright/test';

// Read e2e/.env (Node 22 built-in, no dotenv package needed). Missing file = use defaults.
try { process.loadEnvFile('.env'); } catch { /* no .env: CI passes env vars instead */ }

export default defineConfig({
  testDir: './tests',
  // Tests share one database (stock, carts, vouchers), so run them one at a time.
  fullyParallel: false,
  workers: 1,
  // Locally: no retry, so a flaky test shows up instead of hiding. CI: 1 retry, recorded as "flaky".
  retries: process.env.CI ? 1 : 0,
  reporter: [['list'], ['html', { open: 'never' }]],
  use: {
    baseURL: process.env.BASE_URL ?? 'http://localhost:8080',
    locale: 'vi-VN',
    timezoneId: 'Asia/Ho_Chi_Minh',
    trace: 'retain-on-failure',        // full replay of a failed test
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },
  projects: [
    // 1. "setup" signs in once and saves the session to .auth/customer.json
    { name: 'setup', testMatch: /.*\.setup\.ts/ },
    // 2. Main flows (decision 5A: Chromium only). Specs opt in to the saved session with test.use().
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
      dependencies: ['setup'],
      testIgnore: /99-.*\.spec\.ts/,
    },
    // 3. Runs LAST: changing the password kills every saved session (LQ-30 fix),
    //    so it must not run before the flows that reuse .auth/customer.json.
    {
      name: 'session-killers',
      use: { ...devices['Desktop Chrome'] },
      dependencies: ['chromium'],
      testMatch: /99-.*\.spec\.ts/,
    },
  ],
});
