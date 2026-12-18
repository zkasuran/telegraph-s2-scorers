# WEATHER_CHECK_TEMPERATURE

Numbers as of 2026-12-18 00:16 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 3 (2026-11-13 to 2026-11-19) |
| Eligible | 1 |
| Rejected | 2 |
| Provenance | 3 unverified |
| Pool today | 11 eligible rows from 9 contributors, the node reports a minimum of 3 |
| Active snapshot | 11 rows |
| Missions | [Resources and Agriculture](../missions/resources-and-agriculture.md) (our closest match: weather and environment readings for sites and growers) |
| Anchor row of the submission item | `ea6d2a9c6eb22ee7f8973391fd5d58ec5b79b7e9ac4fc7173552e8f586b2a447` (eligible, uploaded 2026-11-19) |

## Check it

```
python3 verify_eval.py --intent WEATHER_CHECK_TEMPERATURE
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=WEATHER_CHECK_TEMPERATURE&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=WEATHER_CHECK_TEMPERATURE
