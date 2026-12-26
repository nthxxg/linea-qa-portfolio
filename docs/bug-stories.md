# 3 bug stories

Each story has the same parts: situation, how it was found, result, and what I learned. Amounts are in VND.

## 1. A refund larger than the payment

**LQ-90 · Returns · Critical · fixed 24/12/2026, confirmed in Run 9**

**Situation.** A customer returns an order and the admin gives the money back. The app had no written rule for the highest refund. Before testing I decided on one: never more than the customer paid, and the shipping fee is not refunded.

**How it was found.** I used an order of 430,000 (goods 800,000, voucher −400,000, shipping 30,000). The highest refund was 400,000.

1. The approve form accepted 5,000,000.
2. The refund form accepted 600,000.
3. In the database, the refund was saved as 600,000 for an order of 430,000.

The form only checked that the amount was above 0. The API did not check it at all.

**Result.** Test case LINEA-235 checks the exact limit. In Run 8 the app accepted 750,001 when the maximum was 750,000. After the fix, the API and both forms refuse any amount above the maximum. I retested with 8 checks, including API calls with 6 wrong amounts.

**What I learned.** Agree on the rule first. Without a rule, "600,000 accepted" is only a strange number, not a bug.

## 2. The shop's cost price in a public API

**LQ-103 and LQ-107 · Product · Major, fix first · fixed 25/12/2026, confirmed in Run 9**

**Situation.** I was measuring the speed of the public product list. The API was fast (95% of requests under 16 ms) and always answered 200.

**How it was found.** A code review done with AI suggested that the response had too many fields. I opened the API in a private browser window, without signing in, and found `costPrice`: a bracelet sold for 800,000 had a cost of 400,000. Changing the address to `?status=INACTIVE` also showed 2 products that the shop had hidden.

**Result.** The first report named one address. Before the fix, a search for the same problem found the cost price in more places, such as product detail, variants and the customer's own orders. The fix hides it by default, so a new API is safe too. In the retest:

- 6 public addresses no longer contain `costPrice`
- the admin still sees it
- new orders still save it for the profit report

The retest also found 2 new bugs: LQ-108 (hidden products in the materials API) and LQ-109 (an internal note sent to the customer).

**What I learned.** A fast 200 is not proof that a response is right. Read what is inside it. When one place leaks, look for the others before the fix.

## 3. One cart bug hiding three more

**LQ-35 (critical) and LQ-65 (major) · Cart · fixed 18/12/2026, confirmed in Run 6**

**Situation.** After sign-out, the cart of the customer stayed on the screen. On a shared computer, the next person could see it.

**How it was found.** The fix for LQ-35 cleared the cart at sign-out. The screen looked right, but the retest also checked the network requests and the database, and repeated each step. Three more problems appeared:

1. The cart did not come back after signing in again.
2. Each sign-in added 1 to the quantity.
3. Each page reload doubled the quantity on the server: 1, 2, 4, 8.

The old bug had hidden them, because the cart never left the browser.

**Result.** All three were fixed under LQ-65 and confirmed in Run 6. A Playwright test now signs out, signs in and reloads 3 times on every push. The quantity must stay at 1.

**What I learned.** One retest on the screen is not enough for data that is synchronised. Repeat the action, and check the server too.
