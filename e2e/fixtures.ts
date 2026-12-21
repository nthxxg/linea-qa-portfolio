import { test as base } from '@playwright/test';
import { LoginPage } from './pages/LoginPage';
import { Header } from './pages/Header';
import { ProductPage } from './pages/ProductPage';
import { CartPage } from './pages/CartPage';
import { CheckoutPage } from './pages/CheckoutPage';
import { apiSignIn } from './utils/api';
import { env } from './utils/env';

// Fixtures: a test lists what it needs ({ cartPage, adminToken }) and Playwright builds it.
type Fixtures = {
  loginPage: LoginPage;
  header: Header;
  productPage: ProductPage;
  cartPage: CartPage;
  checkoutPage: CheckoutPage;
  adminToken: string;     // fresh admin token for setup/oracle calls
  customerToken: string;  // fresh qa_pw token for API checks
};

export const test = base.extend<Fixtures>({
  loginPage: async ({ page }, use) => { await use(new LoginPage(page)); },
  header: async ({ page }, use) => { await use(new Header(page)); },
  productPage: async ({ page }, use) => { await use(new ProductPage(page)); },
  cartPage: async ({ page }, use) => { await use(new CartPage(page)); },
  checkoutPage: async ({ page }, use) => { await use(new CheckoutPage(page)); },
  adminToken: async ({ request }, use) => {
    await use(await apiSignIn(request, env.admin.username, env.admin.password));
  },
  customerToken: async ({ request }, use) => {
    await use(await apiSignIn(request, env.customer.username, env.customer.password));
  },
});
export { expect } from '@playwright/test';
