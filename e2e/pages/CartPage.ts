import { Page, Locator, expect } from '@playwright/test';

// /gio-hang · one cart line = image link + name link + "Mã: <SKU>" + quantity stepper.
// A line is found by its SKU text: the product name appears twice (image alt + name link),
// and the same product in another size would share the name but never the SKU.
export class CartPage {
  constructor(private readonly page: Page) {}

  async goto() {
    await this.page.goto('/gio-hang');
  }

  emptyMessage(): Locator {
    return this.page.getByText('Giỏ hàng của bạn đang trống');
  }

  line(sku: string): Locator {
    return this.page.locator('div.flex.gap-5').filter({ hasText: `Mã: ${sku}` });
  }

  // The quantity sits between the "decrease" and "increase" buttons of that line
  quantityOf(sku: string): Locator {
    return this.line(sku).locator('button + span').first();
  }

  async expectOneLine(sku: string, qty: number) {
    await expect(this.line(sku)).toHaveCount(1);
    await expect(this.quantityOf(sku)).toHaveText(String(qty));
  }
}
