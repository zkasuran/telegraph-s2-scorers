# PORT_SCAN_AUDIT_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 1 (2026-11-19) |
| Eligible | 1 |
| Provenance | 1 unverified |
| Pool today | 15 eligible rows from 4 contributors, the node reports a minimum of 3 |
| Active snapshot | 15 rows |
| Missions | [Commodities](../missions/commodities.md) (our closest match: cargo, port and commodity provenance checks) |
| Anchor row of the submission item | `af3e02fc8eb59b86193853ffad095ccc624e65af765c8b60a661ee19d0814564` (eligible, uploaded 2026-11-19) |

## Check it

```
python3 verify_eval.py --intent PORT_SCAN_AUDIT
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=PORT_SCAN_AUDIT_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=PORT_SCAN_AUDIT_GENERAL
