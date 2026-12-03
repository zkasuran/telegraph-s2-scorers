# TEXT_TO_SPEECH_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 994 (2026-11-14) |
| Eligible | 199 |
| Quarantine | 795 |
| Provenance | 994 attested (a source URL is recorded) |
| Pool today | 199 eligible rows from 1 contributor, the node reports a minimum of 3 |
| Active snapshot | 199 rows |
| Missions | [Personal Agent](../missions/personal-agent.md) (our closest match: answers an assistant buys to finish a task) |
| Anchor row of the submission item | `cacf87c881cf8c9fde5fa1cc5b8aaa8391b4a0e2ed7d882683247041e906e3e2` (eligible, uploaded 2026-11-14) |

## Check it

```
python3 verify_eval.py --intent TEXT_TO_SPEECH
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=TEXT_TO_SPEECH_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=TEXT_TO_SPEECH_GENERAL

795 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
