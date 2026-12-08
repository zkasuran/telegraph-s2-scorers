#!/usr/bin/env python3
"""Check the phase 4 scorers in phase4/manifest.json against the live Telegraph devnode. Python 3.8 or newer, no packages, no keys, read only.

  python3 verify_phase4.py                  every scorer: node record, hash, result, status
  python3 verify_phase4.py --id 1197         one scorer
  python3 verify_phase4.py --download       also fetch each package, compare keccak256 and read the format header
  python3 verify_phase4.py --dominance      canonical scorers per wallet, from the node's list

Exit code 0 when every immutable fact still matches (author, Intent, package hash, the node's decision and result). A scorer that was replaced since is a note, not a
failure, unless --strict is given. The node refuses the default Python user agent, so this script sends its own.
"""
import argparse
import json
import struct
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = "telegraph-s2-scorers-verify/1.1 (+https://github.com/zkasuran/telegraph-s2-scorers)"

# ---- Keccak-256 (the Ethereum variant, not NIST SHA3), straight from the specification ----
RC = [0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000, 0x000000000000808B, 0x0000000080000001,
      0x8000000080008081, 0x8000000000008009, 0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
      0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003, 0x8000000000008002, 0x8000000000000080,
      0x000000000000800A, 0x800000008000000A, 0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008]
ROT = [[0, 36, 3, 41, 18], [1, 44, 10, 45, 2], [62, 6, 43, 15, 61], [28, 55, 25, 21, 56], [27, 20, 39, 8, 14]]
M64 = (1 << 64) - 1


def _rol(x, n):
    return ((x << n) | (x >> (64 - n))) & M64 if n else x


def _f(a):
    for rnd in range(24):
        c = [a[x][0] ^ a[x][1] ^ a[x][2] ^ a[x][3] ^ a[x][4] for x in range(5)]
        d = [c[(x - 1) % 5] ^ _rol(c[(x + 1) % 5], 1) for x in range(5)]
        a = [[a[x][y] ^ d[x] for y in range(5)] for x in range(5)]
        b = [[0] * 5 for _ in range(5)]
        for x in range(5):
            for y in range(5):
                b[y][(2 * x + 3 * y) % 5] = _rol(a[x][y], ROT[x][y])
        a = [[b[x][y] ^ ((~b[(x + 1) % 5][y]) & b[(x + 2) % 5][y]) for y in range(5)] for x in range(5)]
        a[0][0] ^= RC[rnd]
    return a


def keccak256(data):
    """Fast path through pycryptodome or pysha3 when one is installed, otherwise the pure Python version below (about a minute per 13 MB file)."""
    try:
        from Crypto.Hash import keccak as _k
        h = _k.new(digest_bits=256)
        h.update(data)
        return h.hexdigest()
    except ImportError:
        pass
    try:
        from Cryptodome.Hash import keccak as _k2
        h = _k2.new(digest_bits=256)
        h.update(data)
        return h.hexdigest()
    except ImportError:
        pass
    return _keccak256_pure(data)


def _keccak256_pure(data):
    rate = 136
    msg = bytearray(data)
    msg.append(0x01)
    while len(msg) % rate:
        msg.append(0)
    msg[-1] |= 0x80
    st = [[0] * 5 for _ in range(5)]
    for off in range(0, len(msg), rate):
        for i in range(rate // 8):
            st[i % 5][i // 5] ^= int.from_bytes(msg[off + 8 * i: off + 8 * i + 8], "little")
        st = _f(st)
    out = b"".join(st[i % 5][i // 5].to_bytes(8, "little") for i in range(4))
    return out.hex()



def get(url, binary=False, tries=4):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
            body = urllib.request.urlopen(req, timeout=90).read()
            return body if binary else json.loads(body)
        except Exception as e:  # the dev node stalls for a few seconds now and then
            last = e
            time.sleep(2 + 3 * i)
    raise RuntimeError(f"{url}: {last}")


class Result:
    def __init__(self, strict):
        self.failed, self.notes, self.strict = 0, 0, strict

    def ok(self, msg):
        print("  ok   ", msg)

    def bad(self, msg):
        self.failed += 1
        print("  FAIL ", msg)

    def note(self, msg):
        if self.strict:
            self.bad(msg)
        else:
            self.notes += 1
            print("  note ", msg)


def header_of(data):
    n = struct.unpack("<Q", data[:8])[0]
    return json.loads(data[8:8 + n]).get("__metadata__", {})


def check(man, s, r, download):
    rid = s["registration_id"]
    print(f"#{rid} {s['intent']}")
    node = get(f"{man['node']}/api/wasm/{rid}")["wasm"]
    ev = node.get("eval") or {}
    chk = lambda cond, msg: r.ok(msg) if cond else r.bad(msg)
    chk(node["author_address"].lower() == man["wallet"].lower(), f"author is {man['wallet'][:6]}...{man['wallet'][-4:]}")
    chk(node["intent_id"] == s["intent"], f"intent is {s['intent']}")
    chk(node["wasm_hash"].lower() == s["keccak256"], f"registered package hash is {s['keccak256'][:12]}...")
    chk(ev.get("decision") == s["decision"], f"node decision is {s['decision']}")
    chk(abs((ev.get("candidate_win_rate") or 0) - s["win_rate"]) < 1e-6 and ev.get("candidate_pairs") == s["pairs"],
        f"node result is {s['wins']} of {s['pairs']} pairs ({s['win_rate'] * 100:.2f}%)")
    chk((ev.get("reason") or "").startswith("promoted:"), "node reason starts with 'promoted:'")
    if node["stage"] == "canonical" and node["activation_status"] == "active":
        r.ok("still canonical and active today")
    else:
        r.note(f"no longer canonical today: stage {node['stage']}, status {node['activation_status']} (it was canonical when the manifest was written)")
    if download:
        data = get(node["wasm_url"], binary=True)
        chk(keccak256(data) == s["keccak256"], f"downloaded {len(data):,} bytes from the registered URL, keccak256 matches")
        h, want = header_of(data), s["package"]["header"]
        chk(all(str(h.get(k)) == str(want.get(k)) for k in ("abi", "rank", "alpha", "max_tokens", "intent") if want.get(k) is not None),
            f"format header matches: {h.get('abi')}, rank {h.get('rank')}, alpha {h.get('alpha')}, up to {h.get('max_tokens')} tokens")
    return node


def dominance(man, r):
    print("dominance: reading the whole list from the node")
    data = get(f"{man['node']}/api/wasm")
    count = {}
    for v in data["intents"].values():
        for e in v["entries"]:
            if e["stage"] == "canonical" and e["activation_status"] == "active":
                count[e["author_address"].lower()] = count.get(e["author_address"].lower(), 0) + 1
    ranked = sorted(count.items(), key=lambda kv: -kv[1])
    for a, n in ranked[:8]:
        print(f"   {a[:8]}...{a[-4:]}  {n:>3}{'   <- this wallet' if a == man['wallet'].lower() else ''}")
    print(f"   today: {sum(count.values())} canonical scorers on the node, {count.get(man['wallet'].lower(), 0)} from this wallet")
    snap = man["snapshot"]
    print(f"   when the manifest was written ({man['generated_at']}): {snap['champions_total']} canonical scorers, {snap['ours']} from this wallet, next wallet {snap['next']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", type=int)
    ap.add_argument("--download", action="store_true")
    ap.add_argument("--dominance", action="store_true")
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    man = json.loads((HERE / "phase4" / "manifest.json").read_text())
    assert keccak256(b"") == "c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470", "keccak256 self test failed"
    r = Result(a.strict)
    if a.dominance:
        dominance(man, r)
    else:
        for s in man["scorers"]:
            if a.id and s["registration_id"] != a.id:
                continue
            check(man, s, r, a.download)
    print("\nall checks passed" + (f" ({r.notes} note(s))" if r.notes else "") if not r.failed else f"\n{r.failed} check(s) failed")
    return 1 if r.failed else 0


if __name__ == "__main__":
    sys.exit(main())
