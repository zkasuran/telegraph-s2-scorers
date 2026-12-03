# REGRESSION_VERIFY_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 520 (2026-11-11 to 2026-11-12) |
| Eligible | 199 |
| Quarantine | 321 |
| Provenance | 520 attested (a source URL is recorded) |
| Pool today | 246 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 246 rows |
| Missions | [Model Economy](../missions/model-economy.md) (listed by the official mission map) |
| Anchor row of the submission item | `5c53f81d075268b29692e3db022142d37f4be18c8518af701d18a92b736c1439` (eligible, uploaded 2026-11-11) |

## Check it

```
python3 verify_eval.py --intent REGRESSION_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=REGRESSION_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=REGRESSION_VERIFY_GENERAL

321 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
