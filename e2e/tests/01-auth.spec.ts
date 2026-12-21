import { test, expect } from '../fixtures';
import { env } from '../utils/env';

// Flow 1a · Sign in through the UI. Needs a signed-out browser, so no saved session.
// Flow 1b (LQ-30, password change) is in 99-password-change.spec.ts: it must run last.
test.describe('Flow 1a · Sign in', () => {

  test('customer signs in with valid credentials', async ({ loginPage, page }) => {
    await loginPage.goto();
    await loginPage.signIn(env.customer.username, env.customer.password);
    await loginPage.expectSignedIn();
    // The session really exists: the app stored an access token
    expect(await page.evaluate(() => localStorage.getItem('accessToken'))).toBeTruthy();
  });

  test('wrong password shows an error and stays on the sign-in page', async ({ loginPage, page }) => {
    await loginPage.goto();
    await loginPage.signIn(env.customer.username, 'Wrong-Password-1');
    await expect(loginPage.error).toBeVisible();
    await expect(page).toHaveURL(/\/dang-nhap/);
    expect(await page.evaluate(() => localStorage.getItem('accessToken'))).toBeNull();
  });
});
