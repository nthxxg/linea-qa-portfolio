import { Page, Locator, expect } from '@playwright/test';

// Page Object for /dang-nhap. Tests call signIn(); they never touch the selectors.
// The app has no data-testid, so we find elements the way a user does: by label and role.
export class LoginPage {
  readonly username: Locator;
  readonly password: Locator;
  readonly submit: Locator;
  readonly error: Locator;

  constructor(private readonly page: Page) {
    this.username = page.getByLabel('Tên đăng nhập');
    this.password = page.getByLabel('Mật khẩu', { exact: true });
    this.submit = page.getByRole('button', { name: 'Đăng nhập', exact: true });
    this.error = page.getByText('Thông tin tài khoản không chính xác');
  }

  async goto() {
    await this.page.goto('/dang-nhap');
    await expect(this.username).toBeVisible();
  }

  async signIn(username: string, password: string) {
    await this.username.fill(username);
    await this.password.fill(password);
    await this.submit.click();
  }

  async expectSignedIn() {
    await expect(this.page.getByText('Đăng nhập thành công')).toBeVisible();
    await expect(this.page).not.toHaveURL(/\/dang-nhap/);
  }
}
