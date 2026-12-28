# M9 Order status: user story and acceptance criteria

**Jira:** LQ-80

The rules D37 to D43 were decided before the test design: [Sprint 3 decisions](../reports/S3-planning.md).

A criterion is "Failed" when the last result of at least one of its cases is Failed. The case numbers are in [traceability.csv](../../test-cases/traceability.csv).

---

## LQ-80: Move an order through its statuses and cancel it safely

> As a shop admin, I want to move each order step by step from "Chờ xử lý" to "Đã giao hàng", and let the customer or the admin cancel it while it is not yet shipped, so that the customer always sees the true status and the stock, vouchers and payments of the shop stay correct.

**Tested in:** Run 7, Sprint 3

**AC1: one step at a time**
- Given an order in "Chờ xử lý"
- When the admin opens the status menu
- Then only the next status is offered: "Đã xác nhận", "Đang đóng gói", "Đang giao hàng", "Đã giao hàng". An ADMIN also sees "Đã hủy" while the order can still be cancelled
- And each change adds one history line with who made it and when
- And the customer sees the new status on "Đơn hàng của tôi"

**AC2: forbidden moves (D37, D38)**
- Given any order
- When someone tries to skip a step, go back a step, or change an order that is "Đã giao hàng" or "Đã hủy"
- Then nothing changes and a clear Vietnamese message is shown
- And if another person changed the order first, the user is told to reload the page

**AC3: delivered (D42)**
- Given an order in "Đang giao hàng"
- When the admin sets "Đã giao hàng"
- Then the delivery date is saved and a COD payment becomes "Đã thanh toán"
- And the customer gets the delivery email and a notification. A guest gets the email at the address typed at checkout

**AC4: customer cancels (D37)**
- Given my own order in "Chờ xử lý", "Đã xác nhận" or "Đang đóng gói"
- When I click "Hủy đơn", pick a reason (required, up to 300 characters) and confirm
- Then the order becomes "Đã hủy"
- And from "Đang giao hàng" on, the cancel button is not shown and an attempt from an old page is refused

**AC5: admin cancels**
- Given an order that is not yet shipped
- When an ADMIN chooses "Đã hủy"
- Then the order becomes "Đã hủy". A STAFF user cannot cancel orders

**AC6: what a cancellation must undo (D40, D41, D43)**
- Given an order is cancelled by the customer or the admin
- Then the stock of every item goes back by the exact quantity
- And a used voucher is given back, so the customer can use the code again
- And the customer gets a cancellation email that does not ask for any payment
- And the payment no longer shows "Chờ thanh toán"
- And the admin gets a notification when the customer cancels an order that is already confirmed or being packed
- And an order cancelled while being packed gets a note for the warehouse

**AC7: two actions at the same time (D39)**
- Given the customer cancels and the admin moves the same order at the same moment
- Then only the first action counts, and a cancelled order never comes back to another status

**Out of scope:** return and refund (M10), VNPay and bank transfer orders, the tracking number, emails at "Đã xác nhận" and "Đang giao hàng", revenue reports.

**Test result per criterion**

| AC | Test cases | Last result | Bugs found |
|---|---|---|---|
| AC1 | 2 | Failed | LQ-74 (open) |
| AC2 | 4 | Failed | LQ-74 (open) |
| AC3 | 2 | Failed | LQ-81 (open) |
| AC4 | 5 | Passed | - |
| AC5 | 2 | Failed | LQ-76 (open), LQ-79 (open) |
| AC6 | 5 | Failed | LQ-76 (open), LQ-78 (open), LQ-79 (open) |
| AC7 | 1 | Passed | - |
