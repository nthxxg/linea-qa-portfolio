# M5 Cart: user stories and acceptance criteria

**Jira:** LQ-31, LQ-33, LQ-34

Every product has variants (material and size). A guest cart is stored in the browser, a signed-in cart is stored on the account.

A criterion is "Failed" when the last result of at least one of its cases is Failed. The case numbers are in [traceability.csv](../../test-cases/traceability.csv).

---

## LQ-31: Add a product to the cart

> As a shopper (signed in or guest), I want to add a product with the right material and size to my cart, so that I can collect everything I want before checkout.

**Tested in:** Runs 2 and 3, Sprint 1

**Context.** The product page selects the first variant in stock, from left to right.

**AC1: new item**
- Given I am on a product page with a material and a size selected
- When I click "Thêm vào giỏ hàng"
- Then a toast "Đã thêm vào giỏ" shows the quantity and the product name, the cart icon count goes up by that quantity, and the cart has a new line with name, variant and price

**AC2: same variant**
- Given the cart already has this product with the same material and size
- When I add it again
- Then the quantity of that line goes up and no new line is created

**AC3: different variant**
- Given the cart already has this product
- When I add it with a different material or size
- Then it is added as a separate line

**AC4: stock limit**
- The quantity of a line can never be higher than the stock of the variant
- At the limit, the "+" button is disabled. Clicking "Thêm vào giỏ hàng" adds nothing and shows a message that explains why

**AC5: guest**
- A guest can add to the cart, and the cart is still there after a page reload

**AC6: out of stock**
- An out-of-stock size is crossed out and cannot be selected
- If a product without sizes is out of stock, the button shows "Hết hàng" and nothing can be added

**AC7: missing variant**
- If material and size are not both selected, nothing is added and a message is shown

**Out of scope:** changing the quantity or removing an item (LQ-33), the cart at sign-in (LQ-34), voucher and shipping fee (M6, M8).

**Test result per criterion**

| AC | Test cases | Last result | Bugs found |
|---|---|---|---|
| AC1 | 1 | Passed | - |
| AC2 | 1 | Passed | - |
| AC3 | 1 | Passed | - |
| AC4 | 3 | Failed | LQ-36 (open) |
| AC5 | 1 | Passed | - |
| AC6 | 2 | Passed | - |
| AC7 | 1 | Passed | - |

---

## LQ-33: Change the quantity or remove an item

> As a shopper, I want to change the quantity of an item or remove it from my cart, so that my cart only has what I really want to buy.

**Tested in:** Runs 2 and 3, Sprint 1

**Context.** The quantity can only be changed with the "−" and "+" buttons. They are in the cart drawer and on the cart page.

**AC1: increase**
- Given a cart line below its stock limit
- When I click "+"
- Then its quantity goes up by 1, and the line total, the cart total and the cart icon count are updated

**AC2: decrease**
- Given a cart line with quantity 2 or more
- When I click "−"
- Then its quantity goes down by 1 and all totals are updated

**AC3: stock limit**
- When a line reaches the stock of the variant, the "+" button is disabled

**AC4: remove**
- When I click the trash icon (drawer) or "Xóa" (cart page)
- Then the line is removed right away and all totals are updated

**AC5: decrease at 1**
- Given a line with quantity 1
- When I click "−"
- Then the line is removed, the same result as AC4

**AC6: stay in sync**
- A change in the drawer shows the same on the cart page and the cart icon, and is still there after a page reload

**AC7: empty cart**
- When I remove the last line, the cart shows "Giỏ hàng của bạn đang trống" (page) or "Giỏ hàng trống" (drawer), and a "Tiếp tục mua sắm" button

**Out of scope:** the cart at sign-in and sign-out (LQ-34), voucher (M8), checkout (M6).

**Test result per criterion**

| AC | Test cases | Last result | Bugs found |
|---|---|---|---|
| AC1 | 1 | Passed | - |
| AC2 | 1 | Passed | - |
| AC3 | 1 | Passed | - |
| AC4 | 1 | Passed | - |
| AC5 | 1 | Passed | - |
| AC6 | 1 | Passed | - |
| AC7 | 1 | Passed | - |

---

## LQ-34: Keep the cart with the account

> As a shopper, I want my cart to follow my account when I sign in and to be cleared from the browser when I sign out, so that I can continue on any device and nobody else on the same computer sees or gets my items.

**Tested in:** Runs 2 and 3, Sprint 1. LQ-35 and LQ-65 were retested in Run 6

**AC1: guest, then sign in**
- Given I added items as a guest
- When I sign in
- Then those items are added to my account cart once, together with what was already there

**AC2: same variant**
- If my account cart already has the same variant, the quantities are added, but never above the stock. If the quantity is limited, a message tells me

**AC3: other device**
- Given I have items while signed in
- When I sign in with the same account in another browser
- Then I see the same items and quantities

**AC4: sign in again**
- Signing out and in again does not change any quantity

**AC5: sign out**
- When I sign out, the cart icon and the cart page on this browser are empty. My items stay saved on my account

**AC6: another user**
- After user A signs out, user B signs in on the same browser and sees none of A's items, and A's items are not added to B's account

**AC7: unavailable item**
- If a guest item is no longer available when I sign in, it is removed and a message names it

**Out of scope:** price or stock changes while items wait in the cart, checkout (M6).

**Test result per criterion**

| AC | Test cases | Last result | Bugs found |
|---|---|---|---|
| AC1 | 1 | Passed | - |
| AC2 | 2 | Failed | LQ-37 (open) |
| AC3 | 1 | Passed | LQ-37 (open) |
| AC4 | 3 | Failed | LQ-37 (open), LQ-38 (open) |
| AC5 | 1 | Passed | LQ-35 (fixed) |
| AC6 | 1 | Passed | LQ-35 (fixed) |
| AC7 | 1 | Passed | - |
