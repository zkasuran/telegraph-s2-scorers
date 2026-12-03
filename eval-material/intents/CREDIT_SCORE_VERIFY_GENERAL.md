# CREDIT_SCORE_VERIFY_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 264 (2026-11-01 to 2026-11-11) |
| Eligible | 199 |
| Quarantine | 6 |
| Rejected | 59 |
| Provenance | 264 attested (a source URL is recorded) |
| Pool today | 199 eligible rows from 1 contributor, the node reports a minimum of 3 |
| Active snapshot | 199 rows |
| Missions | [Personal Agent](../missions/personal-agent.md) (our closest match: a general answer an assistant can buy) |
| Anchor row of the submission item | `5054a3a739cd208bdff4fea97d666e8cb8a3b6fc455cc86e015a43651daf3a80` (eligible, uploaded 2026-11-01) |

## Check it

```
python3 verify_eval.py --intent CREDIT_SCORE_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=CREDIT_SCORE_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=CREDIT_SCORE_VERIFY_GENERAL

6 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
