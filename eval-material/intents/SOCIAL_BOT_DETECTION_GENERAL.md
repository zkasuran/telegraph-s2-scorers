# SOCIAL_BOT_DETECTION_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 960 (2026-11-11 to 2026-11-12) |
| Eligible | 174 |
| Quarantine | 786 |
| Provenance | 960 attested (a source URL is recorded) |
| Pool today | 205 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 205 rows |
| Missions | [Conflict Intelligence](../missions/conflict-intelligence.md), [Consumer Platform](../missions/consumer-platform.md), [Exchange](../missions/exchange.md), [Model Economy](../missions/model-economy.md) (listed by the official mission map) |
| Anchor row of the submission item | `1906550f0ce68f1b2255ae2ad810afbbe88e3c1c6ce4c9c2a961d9307cbceca1` (eligible, uploaded 2026-11-11) |

## Check it

```
python3 verify_eval.py --intent SOCIAL_BOT_DETECTION
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=SOCIAL_BOT_DETECTION_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=SOCIAL_BOT_DETECTION_GENERAL

786 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
