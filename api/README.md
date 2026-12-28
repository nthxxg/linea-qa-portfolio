# API tests (Postman and Newman)

Four Postman collections that call the backend directly. They show whether a bug is in the page or in the API, and they check rules that the page cannot reach.

| Collection | Requests | What it checks |
|---|---|---|
| Linea API – Auth | 13 | Error codes at sign-in and sign-up, old sessions after a password reset. Run by hand: it needs a link from an email |
| Linea API – Cart | 10 | Stock limit, quantity on the server, access without a token |
| Linea API – Checkout | 9 | Shipping fee, guest orders, required fields, another user's order (IDOR), admin list as a customer (RBAC) |
| Linea API – Voucher | 15 | Discount limits, minimum order, limit per user, category scope, who can create a voucher |

**A good first example:** `O01 [Ship fee]` in the Checkout collection sends a shipping fee of 0 and checks that the server still charges 30,000. This check found the critical bug LQ-61.

## Results

- [Actions tab](https://github.com/nthxxg/linea-qa-portfolio/actions/workflows/api.yml): Cart, Checkout and Voucher run on every push, on a new database.
- [evidence/LQ-68/](../evidence/LQ-68/): HTML reports of a local run on 18/12/2026. Download a file and open it in a browser.
- Some checks fail on purpose, because their bugs are still open. [How the job handles them](../e2e/README.md#api-tests-in-ci-lq-86).

## Run on your machine

The web app must run locally on a test database. Needs Node.js and Python 3 with `pyyaml`.

```bash
python3 tools/postman-yaml-to-v21.py
npx newman run "newman/Linea API – Cart.postman_collection.json" -e newman/Line_local.postman_environment.json
```

The first command turns the YAML files of Postman into the JSON files that Newman reads. It also creates the environment file from `environments/`. Fill in your own test accounts there before the second command.
