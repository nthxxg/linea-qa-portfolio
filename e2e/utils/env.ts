// One place to read test settings, so a missing value fails loudly instead of typing "undefined".
function required(name: string): string {
  const value = process.env[name];
  if (!value) throw new Error(`Missing ${name} in e2e/.env (copy e2e/.env.example)`);
  return value;
}

export const env = {
  apiUrl: process.env.API_URL ?? 'http://localhost:3001/api',
  customer: { username: required('PW_USER'), password: required('PW_PASSWORD') },
  guestEmail: required('GUEST_EMAIL'),
  admin: { username: required('ADMIN_USER'), password: required('ADMIN_PASSWORD') },
};

export const CUSTOMER_STATE = '.auth/customer.json';
