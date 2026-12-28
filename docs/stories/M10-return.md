# M10 Returns: user story and acceptance criteria

**Jira:** LQ-99

The rules D48 to D50 and D52 to D58 were decided before the test design: [Sprint 4 decisions](../reports/S4-planning.md#3-discussion-and-decisions).

A criterion is "Failed" when the last result of at least one of its cases is Failed. The case numbers are in [traceability.csv](../../test-cases/traceability.csv).

---

## LQ-99: Return a delivered order and get the right refund

> As a customer, I want to ask for a return of a delivered order and get my money back, so that I can buy without risk, while the shop refunds only what I paid and keeps its stock correct.

**Tested in:** Run 8 and Run 9, Sprint 4

**Context.** For an order with a free-shipping voucher, the highest refund is the full amount paid. This was added during the fix (D61).

**AC1: who can ask, and when (D48, D53, D54, D57)**
- Given my own order in "Đã giao", delivered no more than 7 days ago
- When I open the order
- Then the "Yêu cầu đổi trả" button is shown
- And it is not shown, and a request is refused, when the 7 days are over, when the voucher covered all the goods so 0 was paid for them, or when the order already had a return request, also a rejected or cancelled one

**AC2: send the request**
- Given the button is shown
- When I enter a reason (required, not only spaces; photos or a video are optional) and send it
- Then the order becomes "Yêu cầu trả hàng" without a page reload and the button disappears
- And the request is in the admin list as "Chờ duyệt"

**AC3: admin approves (D49, D50)**
- Given a request in "Chờ duyệt"
- When the admin opens "Duyệt yêu cầu"
- Then the proposed amount is the order total minus the shipping fee
- And an amount of 0 or above that maximum is refused with a clear message
- And after the approval the customer gets an email with the amount and how to send the goods back

**AC4: admin rejects or cancels**
- Given a request in "Chờ duyệt" (reject) or "Đã duyệt" (cancel)
- When the admin gives a reason of at least 5 characters and confirms
- Then the order goes back to "Đã giao", and stock and payment do not change
- And the customer gets an email that says what happened and why

**AC5: refund (D56, D58)**
- Given an approved request and the goods received
- When an ADMIN enters an amount up to the maximum of AC3, picks a method and confirms
- Then the request is "Hoàn tất", the order is returned and the payment is "Đã hoàn tiền"
- And the customer gets an email with the real amount and method
- And the used voucher is not given back
- And a STAFF user can approve or reject a request but cannot refund money: no "Hoàn tiền" button, and an attempt is refused

**AC6: stock after a refund (D55)**
- Given a refund is confirmed
- Then the admin chooses if the items go back in stock. Damaged goods are not put back automatically

**AC7: old page, two people**
- Given a request was already handled by another person
- When someone acts on it from a page that was not reloaded
- Then nothing changes, and the message says that the request was already handled and to reload

**AC8: policy texts (D48, D52)**
- All pages say the same: 7 days, and the shop pays the return shipping

**Out of scope:** exchange for another item, return of only some items of an order, guest orders, a real VNPay refund, the customer notification centre (not built).

**Test result per criterion**

| AC | Test cases | Last result | Bugs found |
|---|---|---|---|
| AC1 | 5 | Failed | LQ-93 (open), LQ-94 (open) |
| AC2 | 2 | Failed | LQ-97 (open) |
| AC3 | 5 | Passed | LQ-90 (fixed), LQ-91 (fixed) |
| AC4 | 2 | Failed | LQ-95 (open) |
| AC5 | 4 | Failed | LQ-90 (fixed), LQ-100 (open) |
| AC6 | 1 | Failed | LQ-92 (open) |
| AC7 | 1 | Failed | LQ-98 (open) |
| AC8 | 1 | Failed | LQ-96 (open) |
