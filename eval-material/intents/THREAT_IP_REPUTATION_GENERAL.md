# THREAT_IP_REPUTATION_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 578 (2026-11-11) |
| Eligible | 122 |
| Quarantine | 455 |
| Rejected | 1 |
| Provenance | 578 attested (a source URL is recorded) |
| Pool today | 199 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 199 rows |
| Missions | [Model Economy](../missions/model-economy.md) (our closest match: supply-chain and code checks priced per request) |
| Anchor row of the submission item | `cde2eb432072025addc479f15541f59a0e8482c208410ede2fd25f5106c06654` (eligible, uploaded 2026-11-11) |

## Check it

```
python3 verify_eval.py --intent THREAT_IP_REPUTATION
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=THREAT_IP_REPUTATION_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=THREAT_IP_REPUTATION_GENERAL

455 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
