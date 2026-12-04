# CODE_GENERATION_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 249 (2026-11-01 to 2026-11-11) |
| Eligible | 174 |
| Quarantine | 75 |
| Provenance | 249 attested (a source URL is recorded) |
| Pool today | 205 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 205 rows |
| Missions | [Autonomous Systems](../missions/autonomous-systems.md), [Model Economy](../missions/model-economy.md), [Personal Agent](../missions/personal-agent.md) (listed by the official mission map) |
| Anchor row of the submission item | `f668fabb5435420965b14a2995349f2add5d4eadd1e2fa438144953413df884b` (eligible, uploaded 2026-11-01) |

## Check it

```
python3 verify_eval.py --intent CODE_GENERATION
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=CODE_GENERATION_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=CODE_GENERATION_GENERAL

## Integrity

[INTEGRITY.md](../../phase3/INTEGRITY.md) reports that 14 of 47 public-check pairs our training lab stored for this Intent were rows we uploaded. They had been used as training rows.

75 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
