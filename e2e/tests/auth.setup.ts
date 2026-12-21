import { test as setup } from '../fixtures';
import { env, CUSTOMER_STATE } from '../utils/env';

// Runs before the chromium project: sign in through the UI once, save cookies + localStorage.
// Later flows (cart, checkout) start already signed in, which is faster and less flaky.
setup('sign in qa_pw and save the session', async ({ page, loginPage }) => {
  await loginPage.goto();
  await loginPage.signIn(env.customer.username, env.customer.password);
  await loginPage.expectSignedIn();
  await page.context().storageState({ path: CUSTOMER_STATE });
});
