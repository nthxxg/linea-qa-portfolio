// Test data agreed with the intern before running (CLAUDE.md rule 12). Values come from the readiness SQL
// in e2e/README.md. One product is used by flows 2–5: one variant, price 110,000–990,000 so that
//  - 50% voucher (cap 50,000) is capped: 50% of the price > 50,000
//  - fixed 1,000,000 voucher is larger than the subtotal
// Each full run takes 3 units of stock (flows 3, 4, 5). Decision 3B: stock is refilled by SQL, not by cancelling.
export const PRODUCT = {
  slug: 'lac-tay-bac-dinh-da-060275', // products.slug (SQL 21/12 14:54: stock 27, price 800,000, no discountPrice)
  name: 'Lắc tay Bạc đính đá 060275', // products.name, as shown in the cart
  material: 'Bạc',                // UI label of attribute Material = Silver
  size: '36',                     // attribute Size
  sku: 'VTB-001-36-SILV',
  unitPrice: 800000,              // price the customer pays (discountPrice if set, else price)
};

export const SHIPPING_FEE = 30000; // PO rule: flat 30,000 VND (LQ-61)

// Checkout form values (valid by PO rules D9–D11: names required, phone = 10 digits starting with 0)
export const RECIPIENT = {
  firstName: 'Playwright',
  lastName: 'Tester',
  phone: '0901234567',
  address: '12 Test Street',
  province: 'Thành phố Hồ Chí Minh',
  district: 'Quận 1',
  ward: 'Phường Bến Nghé',
};

// "₫800,000" exactly as the app's formatVND() prints it
export const vnd = (n: number) => `₫${n.toLocaleString('en-US')}`;
