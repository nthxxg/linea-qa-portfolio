import { Page, expect } from '@playwright/test';

// Top navigation: only what the flows need (sign out).
export class Header {
  constructor(private readonly page: Page) {}

  async signOut() {
    await this.page.getByRole('button', { name: 'Menu người dùng' }).click();
    await this.page.getByRole('button', { name: 'Đăng Xuất' }).click();
    await expect(this.page.getByRole('button', { name: 'Menu người dùng' })).toBeHidden();
  }
}
