# M8 Voucher: user story and acceptance criteria

**Jira:** LQ-54

The rules were decided before the test design: [decisions D18 to D20](../reports/S2-planning.md).

A criterion is "Failed" when the last result of at least one of its cases is Failed. The case numbers are in [traceability.csv](../../test-cases/traceability.csv).

---

## LQ-54: Apply a discount voucher at checkout

> As a customer, I want to apply a voucher code at checkout, so that I pay the discounted price that the shop promised.

**Tested in:** Run 5, Sprint 2

**AC1: percentage voucher**
- Given a percentage voucher with a maximum discount
- When I apply it at checkout
- Then the discount is the percentage of the subtotal, but never more than the maximum discount

**AC2: fixed-amount voucher**
- Given a fixed-amount voucher larger than my subtotal
- When I apply it
- Then the discount equals my subtotal and I still pay the shipping fee

**AC3: free-shipping voucher**
- Given a free-shipping voucher
- When I apply it
- Then the shipping fee becomes 0 and the item prices do not change

**AC4: minimum order value**
- Given a voucher with a minimum order value
- When my subtotal is below it, or drops below it after I change quantities
- Then the voucher is refused or removed, with a message that shows the minimum amount

**AC5: code that cannot be used**
- Given a code that does not exist, is inactive, is expired or has reached its usage limit
- When I apply it
- Then I see a clear Vietnamese message and the total does not change

**AC6: code entry**
- Given I type a valid code in lower case or with spaces around it
- When I apply it
- Then the voucher is applied

**AC7: same numbers everywhere**
- Given I place an order with a voucher
- Then the subtotal, shipping fee, discount and total are the same at checkout, in the order detail and in the database
- And the used count of the voucher goes up by 1

**Out of scope:** the limit per user and the category or product scope (no admin page, tested by API), VNPay, giving a voucher back after a cancellation (M9), creating vouchers in the admin page.

**Test result per criterion**

| AC | Test cases | Last result | Bugs found |
|---|---|---|---|
| AC1 | 3 | Passed | LQ-55 (fixed) |
| AC2 | 2 | Passed | LQ-56 (fixed) |
| AC3 | 1 | Passed | - |
| AC4 | 3 | Failed | LQ-60 (fixed) |
| AC5 | 4 | Passed | - |
| AC6 | 1 | Failed | LQ-57 (open) |
| AC7 | 1 | Passed | - |

AC4 still shows "Failed" because its case was not run again after LQ-60 was fixed ([Sprint 3 summary](../reports/S3-summary.md)).
