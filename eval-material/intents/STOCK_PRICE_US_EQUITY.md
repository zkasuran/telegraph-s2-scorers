# STOCK_PRICE_US_EQUITY

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 2 (2026-11-01) |
| Eligible | 2 |
| Provenance | 2 unverified |
| Pool today | 4 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 4 rows |
| Missions | [Asset Management](../missions/asset-management.md) (our closest match: market data for index and portfolio work) |
| Anchor row of the submission item | `47bac255d1409662d006b3ec9f5407a3a988ca3b6795da7133c8a65745007705` (eligible, uploaded 2026-11-01) |

## Check it

```
python3 verify_eval.py --intent STOCK_PRICE_US_EQUITY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=STOCK_PRICE_US_EQUITY&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=STOCK_PRICE_US_EQUITY
