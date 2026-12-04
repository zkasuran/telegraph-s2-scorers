# KEYWORD_EXTRACTION_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 253 (2026-11-12) |
| Eligible | 174 |
| Quarantine | 79 |
| Provenance | 253 attested (a source URL is recorded) |
| Pool today | 205 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 205 rows |
| Missions | [Personal Agent](../missions/personal-agent.md) (our closest match: answers an assistant buys to finish a task) |
| Anchor row of the submission item | `2242400a7449dd5034df3458bf7d54284a03c79b475ec905377f000022973f73` (eligible, uploaded 2026-11-12) |

## Check it

```
python3 verify_eval.py --intent KEYWORD_EXTRACTION
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=KEYWORD_EXTRACTION_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=KEYWORD_EXTRACTION_GENERAL

79 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
