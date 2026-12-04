# MINING_HASHPRICE_VERIFY_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 273 (2026-11-01 to 2026-11-17) |
| Eligible | 271 |
| Rejected | 2 |
| Provenance | 271 attested (a source URL is recorded) and 2 unverified |
| Pool today | 550 eligible rows from 5 contributors, the node reports a minimum of 3 |
| Active snapshot | 550 rows |
| Missions | [Mining and Power](../missions/mining-and-power.md) (listed by the official mission map) |
| Anchor row of the submission item | `5a8726eabc39c9433ac78d6bb148fa8eeea97f79229dbfb9592cf0db2459b3ae` (eligible, uploaded 2026-11-01) |

## Check it

```
python3 verify_eval.py --intent MINING_HASHPRICE_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=MINING_HASHPRICE_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=MINING_HASHPRICE_VERIFY_GENERAL

## Integrity

[INTEGRITY.md](../../phase3/INTEGRITY.md) reports that 13 of 45 public-check pairs our training lab stored for this Intent were rows we uploaded. They had been used as training rows.
