import { test, expect } from '../fixtures';
import { env } from '../utils/env';
import { apiSignIn, apiChangePassword } from '../utils/api';

// Flow 1b · LQ-30: old sessions end after a password change.
// Runs in project "session-killers", after every other flow: the password change also kills
// the saved session in .auth/customer.json that flows 2–5 reuse.
test.describe('Flow 1b · Session after password change (LQ-30)', () => {
  test('LQ-30: an old session is signed out after the password changes elsewhere', async ({ loginPage, page, request }) => {
    const { username, password } = env.customer;
    const tempPassword = `${password}_tmp`;

    // Session A: the browser signs in and opens a protected page
    await loginPage.goto();
    await loginPage.signIn(username, password);
    await loginPage.expectSignedIn();
    await page.goto('/tai-khoan/tong-quan');
    await expect(page).toHaveURL(/\/tai-khoan/);

    // The backend compares token time in whole seconds (iat < passwordChangedAt).
    // A token issued in the same second as the change would still pass, so wait past that second on purpose.
    await page.waitForTimeout(1100);

    // Session B: change the password through the API (like another device)
    const tokenB = await apiSignIn(request, username, password);
    await apiChangePassword(request, tokenB, password, tempPassword);

    try {
      // Session A does anything that needs auth: reload the protected page
      await page.reload();
      // Expected (PO rule LQ-30): old session is no longer valid → back to sign-in
      await expect(page).toHaveURL(/\/dang-nhap/, { timeout: 10_000 });
    } finally {
      // Always restore the password, even if the check failed, so the next run has valid data
      const tokenTemp = await apiSignIn(request, username, tempPassword);
      await apiChangePassword(request, tokenTemp, tempPassword, password);
    }
  });
});
