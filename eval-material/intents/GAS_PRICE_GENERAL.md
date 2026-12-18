# GAS_PRICE_GENERAL

Numbers as of 2026-12-18 00:16 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 1 (2026-11-03) |
| Eligible | 1 |
| Provenance | 1 unverified |
| Pool today | 350 eligible rows from 10 contributors, the node reports a minimum of 3 |
| Active snapshot | 350 rows |
| Missions | [Stablecoin](../missions/stablecoin.md) (listed by the official mission map) |
| Anchor row of the submission item | `30e1bd12f00881ef4cfd7bf2b6e2df063d46a877f95082763bcd155bf67b59e9` (eligible, uploaded 2026-11-03) |

## Check it

```
python3 verify_eval.py --intent GAS_PRICE
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=GAS_PRICE_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=GAS_PRICE_GENERAL
