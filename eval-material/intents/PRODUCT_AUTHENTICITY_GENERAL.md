# PRODUCT_AUTHENTICITY_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 441 (2026-11-13) |
| Eligible | 176 |
| Quarantine | 255 |
| Rejected | 9 |
| Superseded | 1 |
| Provenance | 441 attested (a source URL is recorded) |
| Pool today | 352 eligible rows from 7 contributors, the node reports a minimum of 3 |
| Active snapshot | 352 rows |
| Missions | [Consumer Automation](../missions/consumer-automation.md), [Consumer Platform](../missions/consumer-platform.md) (listed by the official mission map) |
| Anchor row of the submission item | `40e6d624780d0e8bb7fdc75618fd43ebfef52d396e055513bbcb35a3c4a8fa07` (eligible, uploaded 2026-11-13) |

## Check it

```
python3 verify_eval.py --intent PRODUCT_AUTHENTICITY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=PRODUCT_AUTHENTICITY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=PRODUCT_AUTHENTICITY_GENERAL

255 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
