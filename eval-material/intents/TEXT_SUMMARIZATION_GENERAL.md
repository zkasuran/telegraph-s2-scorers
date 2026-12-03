# TEXT_SUMMARIZATION_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 187 (2026-11-13) |
| Eligible | 163 |
| Quarantine | 24 |
| Provenance | 187 attested (a source URL is recorded) |
| Pool today | 199 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 199 rows |
| Missions | [Conflict Intelligence](../missions/conflict-intelligence.md), [Legal](../missions/legal.md), [Personal Agent](../missions/personal-agent.md), [Stablecoin](../missions/stablecoin.md) (listed by the official mission map) |
| Anchor row of the submission item | `451887a32b724d7c5206e46209b7774a417d17956bbf894173c5755c197ee2f5` (eligible, uploaded 2026-11-13) |

## Check it

```
python3 verify_eval.py --intent TEXT_SUMMARIZATION
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=TEXT_SUMMARIZATION_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=TEXT_SUMMARIZATION_GENERAL

24 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
