# SECURITY_REVIEW_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 676 (2026-11-12) |
| Eligible | 632 |
| Rejected | 44 |
| Provenance | 676 attested (a source URL is recorded) |
| Pool today | 1,381 eligible rows from 12 contributors, the node reports a minimum of 3 |
| Active snapshot | 1,381 rows |
| Missions | [Exchange](../missions/exchange.md), [Model Economy](../missions/model-economy.md), [Web3 Native and DeFi](../missions/web3-defi.md) (listed by the official mission map) |
| Anchor row of the submission item | `7ae1273e184a988032c0bf61a1fe82417146c5b100a519c814c1c8bf05494766` (eligible, uploaded 2026-11-12) |

## Check it

```
python3 verify_eval.py --intent SECURITY_REVIEW
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=SECURITY_REVIEW_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=SECURITY_REVIEW_GENERAL
