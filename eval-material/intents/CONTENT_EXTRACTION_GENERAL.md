# CONTENT_EXTRACTION_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 445 (2026-11-01 to 2026-11-02) |
| Eligible | 199 |
| Quarantine | 155 |
| Superseded | 91 |
| Provenance | 445 attested (a source URL is recorded) |
| Pool today | 230 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 230 rows |
| Missions | [Legal](../missions/legal.md), [Personal Agent](../missions/personal-agent.md) (listed by the official mission map) |
| Anchor row of the submission item | `4b0f70d406ad7047ac948f5b954c3855d0bd1b99c601ab5bbd713f7b8e510eb7` (eligible, uploaded 2026-11-01) |

## Check it

```
python3 verify_eval.py --intent CONTENT_EXTRACTION
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=CONTENT_EXTRACTION_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=CONTENT_EXTRACTION_GENERAL

## Integrity

[INTEGRITY.md](../../phase3/INTEGRITY.md) reports that 16 of 28 public-check pairs our training lab stored for this Intent were rows we uploaded. They had been used as training rows.

155 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
