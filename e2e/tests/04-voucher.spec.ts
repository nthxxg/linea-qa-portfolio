import { test, expect } from '../fixtures';
import { CUSTOMER_STATE, env } from '../utils/env';
import { PRODUCT, SHIPPING_FEE, vnd } from '../utils/test-data';
import { mockProvinces } from '../utils/provinces-mock';
import { apiClearCart, apiCreateVoucher, apiDeactivateVoucher, apiFindOrder, VoucherInput } from '../utils/api';

// Flows 4 + 5 · Member order with a voucher (LQ-55 percent cap, LQ-56 fixed amount above subtotal).
// Each test creates its own voucher through the admin API and switches it off at the end (decision 2A).
test.use({ storageState: CUSTOMER_STATE });   // start signed in as qa_pw (saved by auth.setup.ts)

const cases: Array<{ title: string; prefix: string; voucher: VoucherInput; expectedDiscount: number }> = [
  {
    title: 'Flow 4 · LQ-55: 50% voucher is capped at 50,000',
    prefix: 'PW_PCT',
    voucher: { type: 'PERCENTAGE', value: 50, maxDiscount: 50000, minOrderValue: 100000 },
    expectedDiscount: 50000,                       // 50% of the price is more than the cap
  },
  {
    title: 'Flow 5 · LQ-56: fixed 1,000,000 voucher never makes the goods cost less than 0; shipping is still paid',
    prefix: 'PW_FIX',
    voucher: { type: 'FIXED_AMOUNT', value: 1000000 },
    expectedDiscount: PRODUCT.unitPrice,           // discount stops at the subtotal
  },
];

for (const c of cases) {
  test(c.title, async ({ page, productPage, checkoutPage, request, adminToken, customerToken }) => {
    test.info().annotations.push({ type: 'known bug', description: 'LQ-72: a "voucher removed" toast may show after the order; not asserted (decision 4A)' });
    await apiClearCart(request, customerToken);
    const voucher = await apiCreateVoucher(request, adminToken, c.prefix, c.voucher);
    try {
      await mockProvinces(page);
      await productPage.goto(PRODUCT.slug);
      await productPage.addToCart(PRODUCT.material, PRODUCT.size);
      await checkoutPage.goto();
      const email = page.locator('#email');
      await checkoutPage.fillRecipient((await email.inputValue()) ? undefined : env.guestEmail);
      await checkoutPage.applyVoucher(voucher.code);

      const expectedTotal = PRODUCT.unitPrice + SHIPPING_FEE - c.expectedDiscount;
      await expect(checkoutPage.placeOrderButton()).toHaveText(new RegExp(vnd(expectedTotal)));

      const orderCode = await checkoutPage.placeOrder();
      const order = await apiFindOrder(request, adminToken, orderCode);
      expect(order.discountAmount).toBe(c.expectedDiscount);
      expect(order.shippingFee).toBe(SHIPPING_FEE);
      expect(order.totalAmount).toBe(expectedTotal);
    } finally {
      await apiDeactivateVoucher(request, adminToken, voucher.id);   // cleanup even when the test fails
    }
  });
}
