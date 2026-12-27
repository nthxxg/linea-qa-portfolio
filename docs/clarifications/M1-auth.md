# M1 Auth: clarification log

Static review of [the M1 stories](../stories/M1-auth.md) before any test case was written. **Date:** 03/12/2026 · **Jira:** LQ-14.

This first log was written with the AI mentor as a worked example. The mentor also acted as Product Owner (PO).

**How the questions were found.** Each rule in the story was checked against three documents of the app: the API specification, the error code list and the auth design document. A question was written when a number was missing, when two documents disagreed, or when no expected result could be written.

**Rule for conflicts.** The API specification and the error code list win over the design document. If the app behaves differently from a decision below, it is a bug, and the question number is the evidence.

## Questions and decisions

| # | Rule | Type | Question | Decision | Changed |
|---|---|---|---|---|---|
| Q0 | US-M1-01 BR-04 | Missing, boundary | The story gives a minimum password length only. Is there a maximum, and are some character types required? | 6 to 64 characters, not only spaces, no required types | BR-04 |
| Q1 | US-M1-02 BR-09 | Conflict | The sign-in limit is 5 per minute in the API specification but 10 per 15 minutes in the design document. Which one, and which attempts count? | 5 per minute per IP. Every attempt counts. The 6th gets HTTP 429 | BR-09, AC4 |
| Q2 | US-M1-03 BR-13 | Conflict, unclear | Is the reset link valid for 1 hour or 15 minutes? Does an old link still work after a new request? | 15 minutes, one use. A new request cancels the older links. **Changed on 27/12/2026**, see below | BR-13, AC4 |
| Q3 | US-M1-03 BR-14 | Conflict | Is the reset limit 3 per hour or 3 per 15 minutes? | 3 per hour per IP | BR-14, AC5 |
| Q4 | US-M1-01 AC2 | Conflict, unclear | Does a used email or username return 409 or 400? One message, or one per field? | 409, one message per field, shown under that field. Both if both are used | AC2 |
| Q5 | US-M1-01 AC2 and US-M1-03 BR-12 | Security | The reset page hides whether an email has an account, but the sign-up page shows it. Is this accepted? | Accepted risk: customers must know why sign-up failed. A limit of 5 sign-ups per hour per IP was added | AC2, BR-17, Test Plan §12 |
| Q6 | US-M1-02 AC3 | Conflict, security | Does a disabled account return 403 or 401? Is "disabled" shown when the password is wrong? | 403, and only when the password is right. A wrong password gives the normal message | AC3, AC3b |
| Q7 | US-M1-01 AC3 | Conflict, missing | Does an unverified account return 401 or 403? Is the automatic new email a real requirement? | 401. A new email is sent only when no valid link is left, and the page says so | AC3 |
| Q8 | US-M1-02 BR-10 | Flow, missing | Does signing in on a phone sign out the laptop? | Yes, one session per account. The cart is kept | BR-10, BR-16 |
| Q9 | US-M1-01 BR-02, AC6 | Missing, boundary | "Wrong format" is not defined. What are the rules for each field? | A rule for every field: length, allowed characters, upper and lower case, spaces, phone optional | BR-01, BR-02, BR-03, BR-18, AC6 |
| Q10 | US-M1-02 AC1 | Unclear | Is "the previous page" the page that asked for sign-in, or the last page in the browser history? | The page that asked for sign-in. Otherwise the home page | AC1 |
| Q11 | US-M1-01 AC5 | Missing | How many times can the verification email be sent again? Does the old link still work? | 3 times per 15 minutes per IP. A new link cancels the old one | BR-06, BR-19, AC5 |

## Decision changed later

**Q2, 27/12/2026: the reset link is valid for 15 minutes, not 1 hour.** The first decision (03/12/2026) followed the API specification. A test on 27/12 showed that the app refuses the link after 16 minutes, and that the email tells the customer "15 phút". The app and the email agree, a short link is safer, and the customer can ask for a new one. So the story was changed and no bug was logged. The API specification of the app still needs the same correction.

## What this changed in testing

- **Boundary cases** became possible: password length 5, 6, 64, 65 (Q0), the 5th and 6th sign-in (Q1), the 3rd and 4th reset (Q3).
- **New cases** were added: disabled account with a wrong password (Q6), a second browser (Q8), an old link after a new request (Q2, Q11).
- **Bugs found later against these decisions:** LQ-25 (Q7), LQ-26 and LQ-27 (Q6), LQ-28 (Q4), LQ-29 (Q10).

## Lessons

1. If I cannot write the expected result, I have a question, not a test case.
2. Numbers and error codes are where documents disagree most often. After one conflict, look for the same kind elsewhere.
3. Two rules can be fine alone and still contradict each other (Q5).
4. The tester makes a risk visible, the PO decides, and the decision is written down.
