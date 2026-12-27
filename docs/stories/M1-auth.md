# M1 Auth: user stories and acceptance criteria (v1.3)

**Jira:** LQ-14 · **Status:** baselined 03/12/2026, used for test design. Last change 27/12/2026.
The rules come from the PO answers in [the clarification log](../clarifications/M1-auth.md). `[Q4]` points to question 4 there. `[O1]` to `[O3]` are three questions that came up during test design.

| Version | Date | Change |
|---|---|---|
| 1.0 | 02/12/2026 | Draft, sent for review |
| 1.1 | 03/12/2026 | 12 answers applied (Q0 to Q11): rate limits, link lifetime, error codes, rules per field. Added BR-16 to BR-19 and AC3b |
| 1.2 | 03/12/2026 | 3 more answers (O1 to O3): username case at sign-in, email clean-up at reset, empty sign-in form |
| 1.3 | 27/12/2026 | Q2 changed: the reset link is valid for 15 minutes, not 1 hour (BR-13, US-M1-03 AC4) |

**Business context.** An account holds the order history, the delivery address and the phone number, so losing an account means losing money and trust. Guests can buy without an account (M6), so sign-up must be quick but must not let fake accounts in.

**Out of scope for M1:** changing the password in the profile page, user management by an admin, silent token refresh.

**Rate limits.** All limits count per IP address and count every request, right or wrong. Above the limit the API returns HTTP 429 `RATE_LIMITED`, and the button is disabled with a countdown.

---

## US-M1-01: Register

> As a guest, I want to create an account with my email, so that I can follow my orders and do not have to type my details again.

| Rule | Description |
|---|---|
| BR-01 | Last name, first name, username, email and password are required. Phone is optional [Q9] |
| BR-02 | Username: 3 to 30 characters, only letters without accents, digits and `_`. Unique, upper and lower case are the same [Q9] |
| BR-03 | Email: `name@domain.tld`, at most 254 characters. Unique, upper and lower case are the same. Spaces at both ends are removed [Q9] |
| BR-04 | Password: 6 to 64 characters, not only spaces, no required character types [Q0] |
| BR-05 | A new account has the role CUSTOMER |
| BR-06 | A verification link is sent by email and is valid for 24 hours. A new link cancels the old one [Q11] |
| BR-17 | At most 5 sign-ups per hour per IP [Q5] |
| BR-18 | First and last name: 1 to 50 characters each, accents and spaces allowed, spaces at both ends removed. Phone, if given: 10 digits, starts with `0` [Q9] |
| BR-19 | The verification email can be sent again at most 3 times per 15 minutes per IP [Q11] |

**AC1: successful registration**
- Given I am on the sign-up page and all fields are valid
- When I click "Đăng ký"
- Then the account is created but not active, I am not signed in, I am asked to check my email, and a verification email is sent

**AC2: username or email already used** [Q4, Q5]
- Given the username or the email is already used (upper and lower case are the same)
- When I click "Đăng ký"
- Then no account is created (HTTP 409), and the message is shown under the right field: "Email đã được sử dụng" or "Tên đăng nhập đã tồn tại". If both are used, both messages are shown
- Accepted risk: this message tells a stranger that an email has an account. BR-17 limits the risk

**AC3: sign-in before the email is verified** [Q7]
- Given I registered but did not open the verification link
- When I sign in with the right username and password
- Then I am refused (HTTP 401 `EMAIL_NOT_VERIFIED`) and sent to the email verification page
- And if no valid link is left, a new one is sent and the page says so, with the email address partly hidden

**AC4: verify the email**
- Given my verification link is still valid
- When I open it
- Then my account becomes active and I can sign in

**AC5: expired, used or invalid link** [Q11]
- Given the link is older than 24 hours, already used, replaced by a newer link, or edited
- When I open it
- Then I see that the link is not valid, and I can ask for a new one (limit: BR-19)

**AC6: invalid data** [Q9]
- Given a required field is empty, or a value breaks BR-02, BR-03, BR-04 or BR-18
- When I click "Đăng ký"
- Then the error is shown at that field and no request to create the account is sent

---

## US-M1-02: Sign in and sign out

> As a customer with an account, I want to sign in safely, so that I can see my orders and pay faster.

| Rule | Description |
|---|---|
| BR-07 | Sign-in uses username and password. Upper and lower case in the username are the same [O1] |
| BR-08 | A wrong username and a wrong password give the same message |
| BR-09 | At most 5 sign-in attempts per minute per IP [Q1] |
| BR-10 | The access token lasts 15 minutes and the refresh token 7 days. An active user on the same device does not have to sign in again for 7 days [Q8] |
| BR-16 | One active session per account. Signing in on a new device signs out the old one at its next action. The cart is kept because it belongs to the account [Q8] |

**AC1: successful sign-in** [Q10]
- Given my account is verified and active
- When I enter the right username and password
- Then I am signed in, the header shows my name, and I go back to the page that asked me to sign in. If I opened the sign-in page myself, I go to the home page

**AC2: wrong username or password**
- Given the username or the password is wrong
- When I click "Đăng nhập"
- Then I see "Thông tin đăng nhập không chính xác" and stay on the sign-in page (HTTP 401 `INVALID_CREDENTIALS`)

**AC3: disabled account, right password** [Q6]
- Given an admin disabled my account
- When I sign in with the right username and password
- Then I see the dialog "Tài khoản bị khoá, liên hệ admin" (HTTP 403 `ACCOUNT_DISABLED`)

**AC3b: disabled account, wrong password** [Q6]
- Given an admin disabled my account
- When I sign in with a wrong password
- Then I see the same message as in AC2, so nobody learns that the account is disabled

**AC4: too many attempts** [Q1]
- Given 5 sign-in attempts were sent from my IP within 1 minute
- When I try a 6th time in the same minute
- Then I am blocked (HTTP 429) and the button is disabled with a countdown. After 1 minute I can try again

**AC5: sign out**
- Given I am signed in
- When I click "Đăng xuất"
- Then I am a guest again and cannot open pages that need sign-in

**AC6: protected pages**
- Given I am not signed in
- When I open the URL of a page that needs sign-in
- Then I am sent to the sign-in page, and after sign-in I return to that page

**AC7: sign-in on a second device** [Q8]
- Given I am signed in on browser A
- When I sign in with the same account on browser B, then go back to browser A and do something
- Then browser A is sent to the sign-in page. After I sign in again, my cart is still there

**AC8: empty form** [O3]
- Given I am on the sign-in page
- When I leave the username or the password empty and click "Đăng nhập"
- Then the empty field shows a "required" error and no request is sent, so it does not count for BR-09

---

## US-M1-03: Forgot and reset password

> As a customer who forgot the password, I want to reset it by email, so that I can use my account again without calling the shop.

| Rule | Description |
|---|---|
| BR-11 | The reset is requested by email. The email is cleaned as in BR-03 [O2] |
| BR-12 | The app always says that an email was sent, even if the address has no account |
| BR-13 | The reset link is valid for 15 minutes and works once. A new request cancels all older unused links [Q2] |
| BR-14 | At most 3 reset requests per hour per IP [Q3] |
| BR-15 | After a successful reset, all sessions on all devices are signed out |

**AC1: request a reset**
- Given I am on the "Quên mật khẩu" page
- When I enter my email and send the form
- Then I see that an email was sent. If the address has an account, an email with a reset link is sent

**AC2: unknown email**
- Given the email has no account
- When I send the form
- Then I see the same message as in AC1 (HTTP 200) and no email is sent

**AC3: set a new password**
- Given my reset link is still valid
- When I enter a new password (BR-04), repeat it correctly and save
- Then the password is changed and I go to the sign-in page. The new password works and the old one does not

**AC4: expired, used or replaced link** [Q2]
- Given the link is older than 15 minutes, already used, or I asked for a newer one
- When I open the link or save the form
- Then I see that the link is not valid, and I can ask for a new one

**AC5: too many requests** [Q3]
- Given I sent 3 requests within 1 hour
- When I send a 4th one
- Then I am blocked (HTTP 429) and asked to try again later
