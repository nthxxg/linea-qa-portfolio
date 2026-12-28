# M6 Checkout: user story and acceptance criteria

**Jira:** LQ-45

The checkout page ("Thanh toán") opens from the cart. Shipping is a flat 30,000 VND. The page offers COD and VNPay; this story covers COD only.

A criterion is "Failed" when the last result of at least one of its cases is Failed. The case numbers are in [traceability.csv](../../test-cases/traceability.csv).

---

## LQ-45: Place an order with cash on delivery (COD)

> As a shopper (signed in or guest), I want to enter my delivery details and place a COD order, so that I get my jewelry and pay when it arrives.

**Tested in:** Run 4, Sprint 2

**AC1: signed-in order**
- Given I am signed in with items in my cart
- When I fill in all required fields, choose COD and click "Hoàn tất đơn hàng"
- Then the order is created, I see a confirmation page with the order code, I get a confirmation email, and the order is in "Đơn hàng của tôi"

**AC2: guest order**
- Given I am not signed in
- When I click "Hoàn tất đơn hàng"
- Then I am asked to sign in or to continue as a guest
- And if I continue as a guest with a valid email, the order is created and the confirmation email is sent to that email

**AC3: total**
- The total I see is the subtotal + 30,000 VND shipping
- The saved order has exactly the same subtotal, shipping fee and total

**AC4: cart and stock**
- After the order is placed, only the ordered items are removed from my cart
- The stock of each ordered item goes down by the ordered quantity

**AC5: required fields**
- Last name, first name, email, phone, province, district, ward and address are required
- Spaces at both ends are removed before the check and before saving, so a field with only spaces counts as empty
- If a required field is empty, I cannot place the order, and a Vietnamese message tells me which field to fix

**AC6: phone number**
- The phone number must have 10 digits and start with 0. If not, I see a message and the order is not created

**AC7: not enough stock**
- If an item does not have enough stock when I place the order, the order is not created and a message tells me which product is the problem

**Out of scope:** VNPay payment, vouchers (M8), order status changes and cancellation (M9), saved addresses, shipping fee by region.

**Test result per criterion**

| AC | Test cases | Last result | Bugs found |
|---|---|---|---|
| AC1 | 2 | Passed | - |
| AC2 | 2 | Passed | - |
| AC3 | 1 | Passed | - |
| AC4 | 1 | Passed | - |
| AC5 | 2 | Failed | LQ-47 (open), LQ-48 (open) |
| AC6 | 2 | Failed | LQ-46 (open) |
| AC7 | 1 | Passed | - |
