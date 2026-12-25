#!/usr/bin/env python3
"""Convert Postman v12 Git (YAML v3) collections and environment to v2.1 JSON for Newman.

Postman v12 Local View has no Export for Git-connected collections, and Newman
only reads v2.1 JSON. This script builds that JSON from the YAML files in the repo.
Output goes to newman/ (gitignored). Needs: pip3 install pyyaml

Usage: python3 tools/postman-yaml-to-v21.py "Linea API – Cart" "Linea API – Checkout" ...
"""
import json, os, sys, uuid
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "newman"


def to_item(path):
    d = yaml.safe_load(path.read_text(encoding="utf-8"))
    name = d.get("name") or path.name.removesuffix(".request.yaml")
    req = {
        "method": d["method"],
        "header": [{"key": k, "value": str(v)} for k, v in (d.get("headers") or {}).items()],
        "url": d["url"],
    }
    body = d.get("body")
    if body:
        if body.get("type") != "json":
            sys.exit(f"Unsupported body type in {path.name}: {body.get('type')}")
        req["body"] = {"mode": "raw", "raw": body["content"], "options": {"raw": {"language": "json"}}}
    auth = d.get("auth") or {"type": "noauth"}
    if auth["type"] == "bearer":
        req["auth"] = {"type": "bearer", "bearer": [{"key": "token", "value": auth["credentials"]["token"], "type": "string"}]}
    elif auth["type"] == "noauth":
        req["auth"] = {"type": "noauth"}
    else:
        sys.exit(f"Unsupported auth type in {path.name}: {auth['type']}")
    events = []
    for s in d.get("scripts") or []:
        listen = {"beforeRequest": "prerequest", "afterResponse": "test"}[s["type"]]
        events.append({"listen": listen, "script": {"type": "text/javascript", "exec": s["code"].split("\n")}})
    return d.get("order", 0), {"name": name, "event": events, "request": req}


def convert(coll_name):
    folder = ROOT / "api" / coll_name
    definition = yaml.safe_load((folder / ".resources" / "definition.yaml").read_text(encoding="utf-8")) or {}
    items = sorted((to_item(p) for p in folder.glob("*.request.yaml")), key=lambda x: x[0])
    coll = {
        "info": {
            "_postman_id": str(uuid.uuid5(uuid.NAMESPACE_URL, coll_name)),
            "name": coll_name,
            "description": definition.get("description", ""),
            "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json",
        },
        "item": [i for _, i in items],
    }
    out = OUT / f"{coll_name}.postman_collection.json"
    out.write_text(json.dumps(coll, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{out.relative_to(ROOT)}  ({len(items)} requests)")


def convert_env():
    src = ROOT / "postman" / "environments" / "Line_local.environment.yaml"
    out = OUT / "Line_local.postman_environment.json"
    if out.exists():
        print(f"{out.relative_to(ROOT)} exists, kept (it holds your values)")
        return
    d = yaml.safe_load(src.read_text(encoding="utf-8"))
    env = {"name": d["name"], "values": [
        {"key": v["key"], "value": v.get("value") or "", "type": "secret" if v.get("secret") else "default", "enabled": True}
        for v in d["values"]]}
    out.write_text(json.dumps(env, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{out.relative_to(ROOT)}  (template: fill the values, never commit)")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for c in sys.argv[1:] or ["Linea API – Cart", "Linea API – Checkout", "Linea API – Voucher"]:
        convert(c)
    if not os.environ.get("CI"):  # CI builds its own environment (ci/newman-env.py)
        convert_env()
