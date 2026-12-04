# IMAGE_CAPTIONING_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 183 (2026-11-14 to 2026-11-15) |
| Eligible | 155 |
| Quarantine | 28 |
| Provenance | 183 attested (a source URL is recorded) |
| Pool today | 205 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 205 rows |
| Missions | [Autonomous Systems](../missions/autonomous-systems.md), [Conflict Intelligence](../missions/conflict-intelligence.md), [Consumer Platform](../missions/consumer-platform.md) (listed by the official mission map) |
| Anchor row of the submission item | `fa83121ac55a88dd73e587fdbfe2d24936179972c8f7be1c2759ef8d72d9aac4` (eligible, uploaded 2026-11-14) |

## Check it

```
python3 verify_eval.py --intent IMAGE_CAPTIONING
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=IMAGE_CAPTIONING_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=IMAGE_CAPTIONING_GENERAL

28 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
