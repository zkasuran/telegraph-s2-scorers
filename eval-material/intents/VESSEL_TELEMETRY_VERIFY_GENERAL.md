# VESSEL_TELEMETRY_VERIFY_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 1 (2026-11-19) |
| Eligible | 1 |
| Provenance | 1 unverified |
| Pool today | 83 eligible rows from 5 contributors, the node reports a minimum of 3 |
| Active snapshot | 83 rows |
| Missions | [Commodities](../missions/commodities.md), [Conflict Intelligence](../missions/conflict-intelligence.md), [Resources and Agriculture](../missions/resources-and-agriculture.md), [Stablecoin](../missions/stablecoin.md) (listed by the official mission map) |
| Anchor row of the submission item | `972b34919bbb384f3b4da122b24926de7abf24e4994de08084e1b6e620db4b33` (eligible, uploaded 2026-11-19) |

## Check it

```
python3 verify_eval.py --intent VESSEL_TELEMETRY_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=VESSEL_TELEMETRY_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=VESSEL_TELEMETRY_VERIFY_GENERAL
