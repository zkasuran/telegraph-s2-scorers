# TOKEN_HOLDER_COUNT_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 2 (2026-11-03) |
| Rejected | 2 |
| Provenance | 2 unverified |
| Pool today | 210 eligible rows from 4 contributors, the node reports a minimum of 3 |
| Active snapshot | 210 rows |
| Missions | [Web3 Native and DeFi](../missions/web3-defi.md) (our closest match: on-chain data and execution for traders and agents) |
| Anchor row of the submission item | none: this wallet has no eligible row for the Intent, so no item is submitted for it |

## Check it

```
python3 verify_eval.py --intent TOKEN_HOLDER_COUNT
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=TOKEN_HOLDER_COUNT_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=TOKEN_HOLDER_COUNT_GENERAL
