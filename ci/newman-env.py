#!/usr/bin/env python3
"""LQ-86: build the Newman environment for CI from the fresh database.

The local environment holds ids of the local database, so CI makes its own:
ids and stock come from SQL, and customer1 (app seed) places one order for the
IDOR check (O07). Stops with an error if any value is missing (rule 12).
Output: newman/ci.postman_environment.json
"""
import json, os, subprocess, sys, urllib.request
from pathlib import Path

API = os.environ["API_URL"]
OUT = Path(__file__).resolve().parent.parent / "newman" / "ci.postman_environment.json"
SKU = "VTB-001-36-SILV"  # from ci/e2e-fixture.sql


def sql(query):
    r = subprocess.run(["psql", os.environ["DATABASE_URL"], "-v", "ON_ERROR_STOP=1", "-Atc", query],
                       check=True, capture_output=True, text=True)
    return r.stdout.strip()


def post(path, body, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(API + path, json.dumps(body).encode(), headers)
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)["data"]


product, variant = sql(f"""SELECT "productId" || '|' || id FROM product_variants WHERE sku = '{SKU}'""").split("|")

other = post("/auth/signin", {"username": "customer1", "password": "customer123"})["accessToken"]
order = post("/orders", {
    "items": [{"productId": product, "variantId": variant, "quantity": 1}],
    "paymentMethod": "COD", "recipientName": "Van A", "recipientPhone": "0901234567",
    "shippingProvince": "Hồ Chí Minh", "shippingDistrict": "Quận 1",
    "shippingWard": "Phường Bến Nghé", "shippingAddress": "123 Lê Lợi",
}, other)

values = {
    "baseUrl": API,
    "qaUser": os.environ["PW_USER"], "qaPassword": os.environ["PW_PASSWORD"],
    "adminUser": os.environ["ADMIN_USER"], "adminPassword": os.environ["ADMIN_PASSWORD"],
    "productId": product, "variantId": variant,
    "m8ProductId": product, "m8VariantId": variant,
    # Read after the order above, because the order takes 1 from the stock
    "stockQty": sql(f"SELECT \"stockQuantity\" FROM product_variants WHERE sku = '{SKU}'"),
    "otherOrderId": order["id"],
    "otherCategoryId": sql("SELECT id FROM categories WHERE slug = 'bong-tai'"),
}
missing = [k for k, v in values.items() if not v]
if missing:
    sys.exit(f"CI data not ready, empty: {', '.join(missing)}")
if int(values["stockQty"]) < 20:
    sys.exit(f"CI data not ready: {SKU} stock is {values['stockQty']}, 20 needed")

OUT.parent.mkdir(exist_ok=True)
OUT.write_text(json.dumps({"name": "ci", "values": [
    {"key": k, "value": v, "enabled": True} for k, v in values.items()]}, indent=2), encoding="utf-8")
print(f"{OUT.name}: {len(values)} values, stock {values['stockQty']}")
