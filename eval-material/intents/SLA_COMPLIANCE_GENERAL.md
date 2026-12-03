# SLA_COMPLIANCE_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 520 (2026-11-11) |
| Eligible | 199 |
| Quarantine | 321 |
| Provenance | 520 attested (a source URL is recorded) |
| Pool today | 388 eligible rows from 4 contributors, the node reports a minimum of 3 |
| Active snapshot | 388 rows |
| Missions | [Consumer Automation](../missions/consumer-automation.md), [Mining and Power](../missions/mining-and-power.md) (listed by the official mission map) |
| Anchor row of the submission item | `0abb0f918aa11e479db1e8d45a54f81aa59c366d42747b058c33e913ce894de4` (eligible, uploaded 2026-11-11) |

## Check it

```
python3 verify_eval.py --intent SLA_COMPLIANCE
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=SLA_COMPLIANCE_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=SLA_COMPLIANCE_GENERAL

321 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
