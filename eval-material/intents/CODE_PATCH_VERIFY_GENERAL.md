# CODE_PATCH_VERIFY_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 329 (2026-11-13) |
| Eligible | 215 |
| Quarantine | 114 |
| Provenance | 329 attested (a source URL is recorded) |
| Pool today | 430 eligible rows from 4 contributors, the node reports a minimum of 3 |
| Active snapshot | 430 rows |
| Missions | [Model Economy](../missions/model-economy.md), [Web3 Native and DeFi](../missions/web3-defi.md) (listed by the official mission map) |
| Anchor row of the submission item | `ee2c02bbef21a7aeaa12a130d4f695da398a42d95285c7ecd46178725bfc74ef` (eligible, uploaded 2026-11-13) |

## Check it

```
python3 verify_eval.py --intent CODE_PATCH_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=CODE_PATCH_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=CODE_PATCH_VERIFY_GENERAL

114 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
