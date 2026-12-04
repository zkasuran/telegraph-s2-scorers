# AI_TEXT_DETECTION_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 200 (2026-11-02) |
| Eligible | 199 |
| Quarantine | 1 |
| Provenance | 200 attested (a source URL is recorded) |
| Pool today | 229 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 229 rows |
| Missions | [Personal Agent](../missions/personal-agent.md) (our closest match: answers an assistant buys to finish a task) |
| Anchor row of the submission item | `fd5d495141edf40d4c36cfa676aa6a9b2831c1acc33aecd5dfc9e59cbfd2ce39` (eligible, uploaded 2026-11-02) |

## Check it

```
python3 verify_eval.py --intent AI_TEXT_DETECTION
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=AI_TEXT_DETECTION_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=AI_TEXT_DETECTION_GENERAL

## Integrity

[INTEGRITY.md](../../phase3/INTEGRITY.md) reports that 36 of 41 public-check pairs our training lab stored for this Intent were rows we uploaded. They had been used as training rows.

1 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
