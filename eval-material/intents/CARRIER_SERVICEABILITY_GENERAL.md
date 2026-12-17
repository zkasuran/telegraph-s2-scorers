# CARRIER_SERVICEABILITY_GENERAL

Numbers as of 2026-12-17 06:16 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 288 (2026-11-11) |
| Eligible | 199 |
| Quarantine | 89 |
| Provenance | 288 attested (a source URL is recorded) |
| Pool today | 209 eligible rows from 2 contributors, the node reports a minimum of 3 |
| Active snapshot | 209 rows |
| Missions | [Personal Agent](../missions/personal-agent.md) (listed by the official mission map) |
| Anchor row of the submission item | `341b1aac4e0445fe4ef32d912e5ac7006bf370dfaf0440c4b7b50e4f231d5da5` (eligible, uploaded 2026-11-11) |

## Check it

```
python3 verify_eval.py --intent CARRIER_SERVICEABILITY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=CARRIER_SERVICEABILITY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=CARRIER_SERVICEABILITY_GENERAL

89 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
