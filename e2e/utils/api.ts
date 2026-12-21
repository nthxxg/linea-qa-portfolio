import { APIRequestContext, expect } from '@playwright/test';
import { env } from './env';

// API helpers: prepare, check or clean data fast, without clicking through the UI.
// The UI is what the spec tests; the API only sets the stage and reads the database truth.

const auth = (token: string) => ({ Authorization: `Bearer ${token}` });

export async function apiSignIn(request: APIRequestContext, username: string, password: string): Promise<string> {
  const res = await request.post(`${env.apiUrl}/auth/signin`, { data: { username, password } });
  expect(res.status(), `sign in ${username}: ${await res.text()}`).toBe(200);
  return (await res.json()).data.accessToken;
}

export async function apiChangePassword(
  request: APIRequestContext, token: string, currentPassword: string, newPassword: string,
): Promise<void> {
  const res = await request.put(`${env.apiUrl}/users/me/password`, {
    headers: auth(token), data: { currentPassword, newPassword },
  });
  expect(res.status(), `change password: ${await res.text()}`).toBe(200);
}

// ── Cart (customer) ──
export async function apiGetCart(request: APIRequestContext, token: string) {
  const res = await request.get(`${env.apiUrl}/cart`, { headers: auth(token) });
  expect(res.status()).toBe(200);
  return (await res.json()).data as Array<{ quantity: number; variant?: { sku: string } }>;
}

export async function apiClearCart(request: APIRequestContext, token: string) {
  const res = await request.delete(`${env.apiUrl}/cart`, { headers: auth(token) });
  expect(res.ok(), `clear cart: ${await res.text()}`).toBeTruthy();
}

// ── Vouchers (admin) · decision 2A: each run creates its own voucher and switches it off after ──
export type VoucherInput = {
  type: 'PERCENTAGE' | 'FIXED_AMOUNT';
  value: number;
  maxDiscount?: number;
  minOrderValue?: number;
};

export async function apiCreateVoucher(request: APIRequestContext, adminToken: string, prefix: string, v: VoucherInput) {
  const now = Date.now();
  const code = `${prefix}_${now}`;                    // unique code: a rerun never collides with an old one
  const res = await request.post(`${env.apiUrl}/vouchers`, {
    headers: auth(adminToken),
    data: {
      code, ...v, isActive: true,
      validFrom: new Date(now - 60_000).toISOString(),
      validTo: new Date(now + 24 * 3600_000).toISOString(), // lives 1 day: no "expired voucher" surprise (21/12 lesson)
    },
  });
  expect(res.status(), `create voucher: ${await res.text()}`).toBe(201);
  return { code, id: (await res.json()).data.id as string };
}

export async function apiDeactivateVoucher(request: APIRequestContext, adminToken: string, id: string) {
  const res = await request.put(`${env.apiUrl}/vouchers/${id}`, { headers: auth(adminToken), data: { isActive: false } });
  expect(res.ok(), `deactivate voucher: ${await res.text()}`).toBeTruthy();
}

// ── Orders (admin): read what was really saved, the oracle behind the UI ──
export async function apiFindOrder(request: APIRequestContext, adminToken: string, orderCode: string) {
  const res = await request.get(`${env.apiUrl}/orders`, { headers: auth(adminToken), params: { search: orderCode } });
  expect(res.status()).toBe(200);
  const order = (await res.json()).data.find((o: { orderCode: string }) => o.orderCode === orderCode);
  expect(order, `order ${orderCode} not found by admin API`).toBeTruthy();
  return {
    // The order API drops "subtotal" from its response (serializeOrder in the app), so it is rebuilt
    // from the order lines. Probably the same root cause as LQ-51 (UI shows "Tạm tính" = total).
    subtotal: (order.items ?? []).reduce((sum: number, i: { totalPrice: number }) => sum + Number(i.totalPrice), 0),
    shippingFee: Number(order.shippingFee),
    discountAmount: Number(order.discountAmount),
    totalAmount: Number(order.totalAmount),
    guestEmail: order.guestEmail as string | null,
  };
}
