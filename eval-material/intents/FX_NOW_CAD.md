# FX_NOW_CAD

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 3 (2026-11-01) |
| Eligible | 1 |
| Rejected | 1 |
| Superseded | 1 |
| Provenance | 3 unverified |
| Pool today | 13 eligible rows from 8 contributors, the node reports a minimum of 3 |
| Active snapshot | 13 rows |
| Missions | [Stablecoin](../missions/stablecoin.md) (our closest match: payment, rate and ledger checks for on-chain money) |
| Anchor row of the submission item | `2ab508f465a7cdc51fdbb2b47c565ae8cece428a5ae4a93a11fc7a0945b79ad8` (eligible, uploaded 2026-11-01) |

## Check it

```
python3 verify_eval.py --intent FX_NOW_CAD
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=FX_NOW_CAD&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=FX_NOW_CAD
