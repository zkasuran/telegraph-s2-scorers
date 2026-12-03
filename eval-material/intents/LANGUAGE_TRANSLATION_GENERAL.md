# LANGUAGE_TRANSLATION_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 324 (2026-11-13) |
| Eligible | 169 |
| Quarantine | 155 |
| Provenance | 324 attested (a source URL is recorded) |
| Pool today | 338 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 338 rows |
| Missions | [Consumer Platform](../missions/consumer-platform.md), [Legal](../missions/legal.md), [Personal Agent](../missions/personal-agent.md) (listed by the official mission map) |
| Anchor row of the submission item | `02c1c3a05ef81fe288332492fa8975a8fcd8c354dd2c9fe3ef50d18efb46a9ef` (eligible, uploaded 2026-11-13) |

## Check it

```
python3 verify_eval.py --intent LANGUAGE_TRANSLATION
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=LANGUAGE_TRANSLATION_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=LANGUAGE_TRANSLATION_GENERAL

155 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
