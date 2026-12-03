#!/usr/bin/env python3
"""Repeat the numbers in eval-material/ from the Telegraph devnode. Python 3.8 or newer, standard library only, no key and no wallet.

  python3 verify_eval.py                  every Intent in eval-material/intents.csv
  python3 verify_eval.py --intent CODE_REVIEW   one Intent (the name with or without _GENERAL)

Every line starts with ok:, same:, moved: or FAIL:.
  ok:     a fact that does not change (the wallet holds rows, an anchor row is under the wallet).
  same:   the node's count equals the number documented in intents.csv.
  moved:  the node released or changed rows since the documents were written. Not an error.
  FAIL:   the node could not be read, or a documented row is no longer under the wallet.
The node never returns row content. It returns the Intent, a row hash, a case id, a state, a provenance class and times, so this script checks counts and identities.
"""
import argparse
import collections
import csv
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

NODE = "https://devnode.telegraphprotocol.com"
WALLET = "0xDB6c6340342e71A63cD11Ebac2185204b7777777"
HERE = Path(__file__).resolve().parent
CSV = HERE / "eval-material" / "intents.csv"
STATES = ("eligible", "quarantine", "rejected", "superseded")


def pl(k, word):
    return f"{k} {word}" + ("" if k == 1 else "s")


def get(url, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "verify_eval/1"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read())
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            last = e
            time.sleep(2)
    raise SystemExit(f"FAIL: could not read {url.split('?')[0]}: {last}")


def rows_for(wallet, intent=None):
    out, off = [], 0
    while True:
        q = {"submitter": wallet, "limit": 5000, "offset": off}
        if intent:
            q["intent_id"] = intent
        d = get(f"{NODE}/api/evalpool/submissions/mine?" + urllib.parse.urlencode(q))
        out += d["rows"]
        if len(d["rows"]) < 5000:
            return out
        off += 5000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--intent", help="one Intent, for example CODE_REVIEW or CODE_REVIEW_GENERAL")
    ap.add_argument("--wallet", default=WALLET)
    a = ap.parse_args()
    if not CSV.exists():
        raise SystemExit(f"FAIL: {CSV} is missing. Run this script from a clone of the repository.")
    doc = {r["intent_id"]: r for r in csv.DictReader(CSV.open(encoding="utf8"))}
    want = sorted(doc)
    if a.intent:
        w = a.intent.strip().upper()
        want = [i for i in doc if i == w or i == w + "_GENERAL"]
        if not want:
            raise SystemExit(f"FAIL: {a.intent} is not an Intent in {CSV.name}")
    rows = rows_for(a.wallet, want[0] if a.intent else None)
    by = collections.defaultdict(list)
    for r in rows:
        by[r["intent_id"]].append(r)
    fails = same = moved = 0
    measured = next(iter(doc.values()))["measured_at"] if doc else "?"
    scope = f"for {want[0]}" if a.intent else f"in {len(by)} Intents (documented: {sum(int(d['total']) for d in doc.values())} in {len(doc)})"
    print(f"ok: wallet {a.wallet[:6]}...{a.wallet[-4:]} holds {pl(len(rows), 'row')} {scope} now. The documents were measured {measured}.")
    for i in want:
        d, mine = doc[i], by.get(i, [])
        now = collections.Counter(r["status"] for r in mine)
        anchor = next((r for r in mine if r["row_hash"] == d["anchor_row"]), None)
        if d["anchor_row"]:
            if anchor:
                print(f"ok: {i} anchor row {d['anchor_row'][:16]} is under the wallet (state {anchor['status']}, uploaded {anchor['created_at'][:10]})")
            else:
                fails += 1
                print(f"FAIL: {i} anchor row {d['anchor_row'][:16]} is not under the wallet any more")
        then = {s: int(d[s]) for s in STATES}
        if len(mine) == int(d["total"]) and all(now.get(s, 0) == then[s] for s in STATES):
            same += 1
            print(f"same: {i} {pl(len(mine), 'row')}: " + ", ".join(f"{now.get(s, 0)} {s}" for s in STATES if now.get(s, 0)))
        else:
            moved += 1
            print(f"moved: {i} now {pl(len(mine), 'row')} (" + ", ".join(f"{now.get(s, 0)} {s}" for s in STATES) + f"), documented {d['total']} (" + ", ".join(f"{then[s]} {s}" for s in STATES) + ")")
    print(f"summary: {pl(len(want), 'Intent')} checked, {same} same, {moved} moved, {fails} failed")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
