# CROSS_CHAIN_STATE_VERIFY_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 2 (2026-11-14) |
| Eligible | 2 |
| Provenance | 2 unverified |
| Pool today | 180 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 180 rows |
| Missions | [Conflict Intelligence](../missions/conflict-intelligence.md), [Exchange](../missions/exchange.md), [Stablecoin](../missions/stablecoin.md) (listed by the official mission map) |
| Anchor row of the submission item | `fe589616178aacbec821a704f28bbfa5b46d4f78e65de595f94fe40dc7048944` (eligible, uploaded 2026-11-14) |

## Check it

```
python3 verify_eval.py --intent CROSS_CHAIN_STATE_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=CROSS_CHAIN_STATE_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=CROSS_CHAIN_STATE_VERIFY_GENERAL
