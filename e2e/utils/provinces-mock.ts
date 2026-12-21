import { Page } from '@playwright/test';
import { RECIPIENT } from './test-data';

// The address dropdowns load from an outside service (provinces.open-api.vn).
// If it is slow or down, our test fails for a reason that is not Linea's. So we answer those calls
// ourselves with a tiny fixed list: this is "network mocking". The Linea API itself is NOT mocked.
export async function mockProvinces(page: Page) {
  await page.route('https://provinces.open-api.vn/api/**', async (route) => {
    const url = route.request().url();
    if (/\/p\/?$/.test(new URL(url).pathname)) {
      return route.fulfill({ json: [{ code: 79, name: RECIPIENT.province }] });
    }
    if (url.includes('/p/79')) {
      return route.fulfill({ json: { code: 79, name: RECIPIENT.province, districts: [{ code: 760, name: RECIPIENT.district }] } });
    }
    if (url.includes('/d/760')) {
      return route.fulfill({ json: { code: 760, name: RECIPIENT.district, wards: [{ code: 26734, name: RECIPIENT.ward }] } });
    }
    return route.fulfill({ status: 404, json: {} });
  });
}
