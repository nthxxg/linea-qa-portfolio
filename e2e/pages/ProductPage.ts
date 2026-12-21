import { Page, expect } from '@playwright/test';

// /san-pham/:slug · choose material + size, then add to the cart.
export class ProductPage {
  constructor(private readonly page: Page) {}

  async goto(slug: string) {
    await this.page.goto(`/san-pham/${slug}`);
    await expect(this.page.getByRole('button', { name: 'Thêm vào giỏ hàng' })).toBeVisible();
  }

  async addToCart(material: string, size: string) {
    await this.page.getByRole('button', { name: material, exact: true }).click();
    await this.page.getByRole('button', { name: size, exact: true }).click();
    await this.page.getByRole('button', { name: 'Thêm vào giỏ hàng' }).click();
    await expect(this.page.getByText('Đã thêm vào giỏ').first()).toBeVisible();
  }
}
