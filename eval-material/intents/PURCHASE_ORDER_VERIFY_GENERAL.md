# PURCHASE_ORDER_VERIFY_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 370 (2026-11-13) |
| Eligible | 191 |
| Quarantine | 179 |
| Provenance | 370 attested (a source URL is recorded) |
| Pool today | 211 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 211 rows |
| Missions | [Personal Agent](../missions/personal-agent.md) (our closest match: a general answer an assistant can buy) |
| Anchor row of the submission item | `72a6ca70b4b11d59c20445f54003001afeb7f61c1b8997af7b6b31fffc09620b` (eligible, uploaded 2026-11-13) |

## Check it

```
python3 verify_eval.py --intent PURCHASE_ORDER_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=PURCHASE_ORDER_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=PURCHASE_ORDER_VERIFY_GENERAL

179 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
