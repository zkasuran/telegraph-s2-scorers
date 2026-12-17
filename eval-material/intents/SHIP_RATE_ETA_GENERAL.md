# SHIP_RATE_ETA_GENERAL

Numbers as of 2026-12-17 06:16 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 564 (2026-11-11) |
| Eligible | 199 |
| Quarantine | 262 |
| Rejected | 103 |
| Provenance | 564 attested (a source URL is recorded) |
| Pool today | 209 eligible rows from 2 contributors, the node reports a minimum of 3 |
| Active snapshot | 209 rows |
| Missions | [Commodities](../missions/commodities.md), [Personal Agent](../missions/personal-agent.md), [Resources and Agriculture](../missions/resources-and-agriculture.md) (listed by the official mission map) |
| Anchor row of the submission item | `6f5e6a330b4d2e6ff6c9033247343d1955a841150496b0a5a4d1c796a8c204f0` (eligible, uploaded 2026-11-11) |

## Check it

```
python3 verify_eval.py --intent SHIP_RATE_ETA
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=SHIP_RATE_ETA_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=SHIP_RATE_ETA_GENERAL

262 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
