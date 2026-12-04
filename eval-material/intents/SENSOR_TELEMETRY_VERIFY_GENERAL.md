# SENSOR_TELEMETRY_VERIFY_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 590 (2026-11-14) |
| Eligible | 199 |
| Quarantine | 390 |
| Rejected | 1 |
| Provenance | 590 attested (a source URL is recorded) |
| Pool today | 354 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 354 rows |
| Missions | [Autonomous Systems](../missions/autonomous-systems.md), [Consumer Platform](../missions/consumer-platform.md), [Mining and Power](../missions/mining-and-power.md), [Resources and Agriculture](../missions/resources-and-agriculture.md) (listed by the official mission map) |
| Anchor row of the submission item | `d37f3cfe38e87fbe4ce453831967c652deea1bc7d21efc58aa24b42934f7a848` (eligible, uploaded 2026-11-14) |

## Check it

```
python3 verify_eval.py --intent SENSOR_TELEMETRY_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=SENSOR_TELEMETRY_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=SENSOR_TELEMETRY_VERIFY_GENERAL

390 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
