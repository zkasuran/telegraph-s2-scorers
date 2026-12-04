# INVOICE_LEDGER_RECONCILE_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 4 (2026-11-19) |
| Eligible | 4 |
| Provenance | 4 unverified |
| Pool today | 136 eligible rows from 5 contributors, the node reports a minimum of 3 |
| Active snapshot | 136 rows |
| Missions | [Stablecoin](../missions/stablecoin.md) (our closest match: payment, rate and ledger checks for on-chain money) |
| Anchor row of the submission item | `ccc97c746385971268d7bdcafa948c42f6acf36c89bb31643fda22f117e398d6` (eligible, uploaded 2026-11-19) |

## Check it

```
python3 verify_eval.py --intent INVOICE_LEDGER_RECONCILE
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=INVOICE_LEDGER_RECONCILE_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=INVOICE_LEDGER_RECONCILE_GENERAL
