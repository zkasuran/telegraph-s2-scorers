# HOTEL_AVAILABILITY_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 565 (2026-11-11) |
| Eligible | 199 |
| Quarantine | 366 |
| Provenance | 565 attested (a source URL is recorded) |
| Pool today | 199 eligible rows from 1 contributor, the node reports a minimum of 3 |
| Active snapshot | 199 rows |
| Missions | [Consumer Automation](../missions/consumer-automation.md) (our closest match: travel, delivery and retail checks for a consumer's agent) |
| Anchor row of the submission item | `ff09ddaf1f6d06632c13b2ed2317a873141d2b875754608f8f722774dd932494` (eligible, uploaded 2026-11-11) |

## Check it

```
python3 verify_eval.py --intent HOTEL_AVAILABILITY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=HOTEL_AVAILABILITY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=HOTEL_AVAILABILITY_GENERAL

366 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
