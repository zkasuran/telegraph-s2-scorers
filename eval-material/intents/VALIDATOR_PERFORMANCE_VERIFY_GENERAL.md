# VALIDATOR_PERFORMANCE_VERIFY_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 3 (2026-11-13 to 2026-11-19) |
| Eligible | 1 |
| Rejected | 2 |
| Provenance | 3 unverified |
| Pool today | 323 eligible rows from 7 contributors, the node reports a minimum of 3 |
| Active snapshot | 323 rows |
| Missions | [Asset Management](../missions/asset-management.md), [Mining and Power](../missions/mining-and-power.md) (listed by the official mission map) |
| Anchor row of the submission item | `424f51688d02a231c2d44065b0c98503d3b03c36e1dad8989e39df1726017cb9` (eligible, uploaded 2026-11-19) |

## Check it

```
python3 verify_eval.py --intent VALIDATOR_PERFORMANCE_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=VALIDATOR_PERFORMANCE_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=VALIDATOR_PERFORMANCE_VERIFY_GENERAL
