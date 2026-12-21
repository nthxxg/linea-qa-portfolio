import { test, expect } from '../fixtures';
import { env } from '../utils/env';
import { PRODUCT, SHIPPING_FEE, vnd } from '../utils/test-data';
import { mockProvinces } from '../utils/provinces-mock';
import { apiFindOrder } from '../utils/api';

// Flow 3 · Guest places a COD order; shipping is the flat 30,000 (LQ-61, fixed in D26).
// The UI total is checked first, then the saved order through the admin API (the database truth).
test.describe('Flow 3 · Guest COD order with 30,000 shipping (LQ-61)', () => {

  test('guest order is saved with shipping 30,000 and the right total', async (
    { page, productPage, checkoutPage, request, adminToken },
  ) => {
    test.info().annotations.push({ type: 'known bug', description: 'LQ-72: a "voucher removed" toast may show after the order; not asserted (decision 4A)' });
    await mockProvinces(page);

    await productPage.goto(PRODUCT.slug);
    await productPage.addToCart(PRODUCT.material, PRODUCT.size);
    await checkoutPage.goto();
    await checkoutPage.fillRecipient(env.guestEmail);

    // UI promise before paying: price + 30,000
    await expect(checkoutPage.placeOrderButton()).toHaveText(new RegExp(vnd(PRODUCT.unitPrice + SHIPPING_FEE)));

    const orderCode = await checkoutPage.placeOrder(true);
    await expect(page.getByText(env.guestEmail)).toBeVisible();

    // Database truth
    const order = await apiFindOrder(request, adminToken, orderCode);
    expect(order.shippingFee).toBe(SHIPPING_FEE);
    expect(order.subtotal).toBe(PRODUCT.unitPrice);
    expect(order.totalAmount).toBe(PRODUCT.unitPrice + SHIPPING_FEE);
    expect(order.guestEmail).toBe(env.guestEmail);
  });
});
