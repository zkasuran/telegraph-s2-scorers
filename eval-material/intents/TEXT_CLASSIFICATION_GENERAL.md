# TEXT_CLASSIFICATION_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 240 (2026-11-02) |
| Eligible | 199 |
| Quarantine | 41 |
| Provenance | 240 attested (a source URL is recorded) |
| Pool today | 230 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 230 rows |
| Missions | [Autonomous Systems](../missions/autonomous-systems.md), [Consumer Platform](../missions/consumer-platform.md), [Model Economy](../missions/model-economy.md) (listed by the official mission map) |
| Anchor row of the submission item | `c1234762640c6e6775617358f9f6e6c43921f6f047fe973bc5608ce65d5b3931` (eligible, uploaded 2026-11-02) |

## Check it

```
python3 verify_eval.py --intent TEXT_CLASSIFICATION
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=TEXT_CLASSIFICATION_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=TEXT_CLASSIFICATION_GENERAL

## Integrity

[INTEGRITY.md](../../phase3/INTEGRITY.md) reports that 22 of 25 public-check pairs our training lab stored for this Intent were rows we uploaded. They had been used as training rows.

41 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
