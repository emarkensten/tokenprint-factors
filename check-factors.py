#!/usr/bin/env python3
"""Checks v1/factors.json the way the app does (EmissionFactors.validate), and,
given the live file, that changed numbers come with a higher version.

    python3 check-factors.py v1/factors.json [live.json]
"""
import json, re, sys, datetime

def fail(msg):
    sys.exit(f"factors.json: {msg}")

def check(f):
    if f.get("schema") != 1: fail("schema must be 1 in v1/")
    v = f.get("version")
    if not isinstance(v, int) or not 1 <= v <= 100_000: fail("version")
    p = f.get("published", "")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", p): fail("published must be yyyy-MM-dd")
    try: d = datetime.date.fromisoformat(p)
    except ValueError: fail("published is not a real date")
    if not 2024 <= d.year <= 2100: fail("published year")
    if f.get("note") is not None and len(f["note"]) > 300: fail("note over 300 characters")

    def rng(r, name, lo, hi):
        vals = [r["low"], r["mid"], r["high"]]
        if not all(isinstance(x, (int, float)) and lo <= x <= hi for x in vals): fail(f"{name} out of {lo}..{hi}")
        if not vals[0] <= vals[1] <= vals[2]: fail(f"{name} must be low <= mid <= high")
    def num(x, name, lo, hi):
        if not isinstance(x, (int, float)) or not lo <= x <= hi: fail(f"{name} out of {lo}..{hi}")

    e = f["energy"]
    for k in ("large", "medium", "small"): rng(e["outputWhPer1k"][k], f"outputWhPer1k.{k}", 0.001, 100)
    rng(e["inputShare"], "inputShare", 0.001, 1)
    rng(e["cacheReadShare"], "cacheReadShare", 0.0001, 1)
    num(e["cacheWriteMultiplier"], "cacheWriteMultiplier", 0.5, 5)
    num(f["pue"], "pue", 1, 3)
    for k in ("usDataCenter", "renewableMatched", "fossilHeavy", "sweden"): num(f["grid"][k], f"grid.{k}", 0, 2000)
    num(f["otherSpread"], "otherSpread", 1, 10)
    num(f["otherSpreadDefaultK"], "otherSpreadDefaultK", 1, 10)
    if "waterLitersPerKWh" in f: num(f["waterLitersPerKWh"], "waterLitersPerKWh", 0, 20)
    if len(f["sources"]) > 50: fail("too many sources")
    for s in f["sources"]:
        if len(s["title"]) > 200 or not s["url"].startswith("https://"): fail(f"source {s.get('title')!r}")

try:
    new = json.load(open(sys.argv[1]))
    check(new)
except (KeyError, TypeError) as err:
    fail(f"missing or wrong field: {err}")

if len(sys.argv) > 2:
    try: live = json.load(open(sys.argv[2]))
    except Exception: live = None  # nothing published yet
    if live:
        if new["version"] < live["version"]: fail(f"version {new['version']} is lower than the published {live['version']}")
        if new != live and new["version"] == live["version"]: fail("the numbers changed but version did not: raise version")

print(f"factors.json ok: version {new['version']}, published {new['published']}")
