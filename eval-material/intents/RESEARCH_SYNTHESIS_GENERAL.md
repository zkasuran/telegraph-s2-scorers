# RESEARCH_SYNTHESIS_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 450 (2026-11-01 to 2026-11-02) |
| Eligible | 199 |
| Quarantine | 247 |
| Rejected | 4 |
| Provenance | 450 attested (a source URL is recorded) |
| Pool today | 230 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 230 rows |
| Missions | [Personal Agent](../missions/personal-agent.md) (our closest match: answers an assistant buys to finish a task) |
| Anchor row of the submission item | `4f565d30d049c870b22d2fbf558da3dd5a6ab339a133c0106a952e979a677fc5` (eligible, uploaded 2026-11-01) |

## Check it

```
python3 verify_eval.py --intent RESEARCH_SYNTHESIS
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=RESEARCH_SYNTHESIS_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=RESEARCH_SYNTHESIS_GENERAL

## Integrity

[INTEGRITY.md](../../phase3/INTEGRITY.md) reports that 43 of 51 public-check pairs our training lab stored for this Intent were rows we uploaded. They had been used as training rows.

247 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
