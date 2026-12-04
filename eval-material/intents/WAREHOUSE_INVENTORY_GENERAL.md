# WAREHOUSE_INVENTORY_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 528 (2026-11-11) |
| Eligible | 199 |
| Quarantine | 327 |
| Rejected | 2 |
| Provenance | 528 attested (a source URL is recorded) |
| Pool today | 227 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 227 rows |
| Missions | [Autonomous Systems](../missions/autonomous-systems.md) (listed by the official mission map) |
| Anchor row of the submission item | `6747f3dc06361563a0fb14e1e963f7b159f667a63b442d06c3a4ff7c619af735` (eligible, uploaded 2026-11-11) |

## Check it

```
python3 verify_eval.py --intent WAREHOUSE_INVENTORY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=WAREHOUSE_INVENTORY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=WAREHOUSE_INVENTORY_GENERAL

327 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
