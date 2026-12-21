import { Page, expect } from '@playwright/test';
import { RECIPIENT } from '../utils/test-data';

// /thanh-toan · fields have ids, so getByLabel works; amounts are read from the order summary.
export class CheckoutPage {
  constructor(private readonly page: Page) {}

  async goto() {
    await this.page.goto('/thanh-toan');
    await expect(this.page.locator('#firstName')).toBeVisible();   // one clear anchor: .or() matched 2 elements (strict mode)
  }

  async fillRecipient(email?: string) {
    if (email) await this.page.locator('#email').fill(email);
    await this.page.locator('#firstName').fill(RECIPIENT.firstName);
    await this.page.locator('#lastName').fill(RECIPIENT.lastName);
    await this.page.locator('#phone').fill(RECIPIENT.phone);
    await this.page.locator('#shippingProvince').selectOption({ label: RECIPIENT.province });
    await this.page.locator('#shippingDistrict').selectOption({ label: RECIPIENT.district });
    await this.page.locator('#shippingWard').selectOption({ label: RECIPIENT.ward });
    await this.page.locator('#shippingAddress').fill(RECIPIENT.address);
    await this.page.getByLabel('Thanh toán khi nhận hàng (COD)').check();
  }

  async applyVoucher(code: string) {
    await this.page.getByRole('button', { name: 'Mã giảm giá' }).click();
    await this.page.getByPlaceholder('Nhập mã giảm giá').fill(code);
    await this.page.getByRole('button', { name: 'Áp dụng' }).click();
    await expect(this.page.getByText('Đã áp dụng voucher!')).toBeVisible();
  }

  // The place-order button carries the total: "Hoàn tất đơn hàng - ₫830,000"
  placeOrderButton() {
    return this.page.getByRole('button', { name: /Hoàn tất đơn hàng/ });
  }

  async placeOrder(asGuest = false) {
    await this.placeOrderButton().click();
    if (asGuest) {
      await this.page.getByRole('button', { name: /Tiếp tục đặt hàng không cần đăng nhập/ }).click();
    }
    await expect(this.page.getByRole('heading', { name: 'Đặt hàng thành công!' })).toBeVisible({ timeout: 15_000 });
    const text = await this.page.getByText(/Mã đơn hàng: ORD-/).innerText();
    return text.replace('Mã đơn hàng:', '').trim();   // e.g. ORD-20261222-003
  }
}
