# SPEECH_TO_TEXT_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 204 (2026-11-11) |
| Eligible | 199 |
| Quarantine | 5 |
| Provenance | 204 attested (a source URL is recorded) |
| Pool today | 199 eligible rows from 1 contributor, the node reports a minimum of 3 |
| Active snapshot | 199 rows |
| Missions | [Personal Agent](../missions/personal-agent.md) (our closest match: answers an assistant buys to finish a task) |
| Anchor row of the submission item | `2aef6b20cd9fa60d3f869f4f1e7c38c3e9cac79a3ebf3e702704bacd56e7a9e4` (eligible, uploaded 2026-11-11) |

## Check it

```
python3 verify_eval.py --intent SPEECH_TO_TEXT
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=SPEECH_TO_TEXT_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=SPEECH_TO_TEXT_GENERAL

5 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
