# FACT_CHECK_GENERAL

Numbers as of 2026-12-18 00:16 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 147 (2026-11-02 to 2026-11-07) |
| Eligible | 147 |
| Provenance | 147 attested (a source URL is recorded) |
| Pool today | 1,032 eligible rows from 12 contributors, the node reports a minimum of 3 |
| Active snapshot | 1,032 rows |
| Missions | [Asset Management](../missions/asset-management.md), [Conflict Intelligence](../missions/conflict-intelligence.md), [Consumer Platform](../missions/consumer-platform.md), [Legal](../missions/legal.md), [Model Economy](../missions/model-economy.md) (listed by the official mission map) |
| Anchor row of the submission item | `8e1f5f9b2fd34d09db34962f2c22438a44aeff402b92c516e6fa66986168e128` (eligible, uploaded 2026-11-02) |

## Check it

```
python3 verify_eval.py --intent FACT_CHECK
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=FACT_CHECK_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=FACT_CHECK_GENERAL

## Integrity

[INTEGRITY.md](../../phase3/INTEGRITY.md) reports that 7 of 29 public-check pairs our training lab stored for this Intent were rows we uploaded. They had been used as training rows.
