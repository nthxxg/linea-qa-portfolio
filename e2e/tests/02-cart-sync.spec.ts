import { test, expect } from '../fixtures';
import { env } from '../utils/env';
import { PRODUCT } from '../utils/test-data';
import { apiClearCart, apiGetCart } from '../utils/api';

// Flow 2 · Cart after sign-out and sign-in again (LQ-35 + LQ-65, fixed in D26).
// PO rules: signing out empties the cart on this device; signing in brings the saved cart back;
// reloading the page never doubles the quantity (sync must be idempotent: same result every time).
test.describe('Flow 2 · Cart sign-out / restore (LQ-35, LQ-65)', () => {

  test.beforeEach(async ({ request, customerToken }) => {
    await apiClearCart(request, customerToken);   // known start: server cart empty
  });

  test.afterEach(async ({ request, customerToken }) => {
    await apiClearCart(request, customerToken);   // leave no item for the next flow
  });

  test('cart is hidden after sign-out and restored once after sign-in', async (
    { page, loginPage, header, productPage, cartPage, request, customerToken },
  ) => {
    // 1. Signed-in customer adds 1 item
    await loginPage.goto();
    await loginPage.signIn(env.customer.username, env.customer.password);
    await loginPage.expectSignedIn();
    await productPage.goto(PRODUCT.slug);
    await productPage.addToCart(PRODUCT.material, PRODUCT.size);
    await cartPage.goto();
    await cartPage.expectOneLine(PRODUCT.sku, 1);

    // 2. Sign out → the cart on this device is empty (LQ-35)
    await header.signOut();
    await cartPage.goto();
    await expect(cartPage.emptyMessage()).toBeVisible();

    // 3. Sign in again → the item comes back, quantity still 1
    await loginPage.goto();
    await loginPage.signIn(env.customer.username, env.customer.password);
    await loginPage.expectSignedIn();
    await cartPage.goto();
    await cartPage.expectOneLine(PRODUCT.sku, 1);

    // 4. Reload 3 times → still 1 (LQ-65: once it went 1 → 2 → 4 → 8)
    for (let i = 1; i <= 3; i++) {
      await page.reload();
      await cartPage.expectOneLine(PRODUCT.sku, 1);
    }

    // 5. Oracle behind the UI: the server cart also holds exactly 1
    await expect.poll(async () => (await apiGetCart(request, customerToken)).map((i) => i.quantity))
      .toEqual([1]);
  });
});
