# RETURN_POLICY_VERIFY_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 215 (2026-11-14) |
| Eligible | 199 |
| Quarantine | 15 |
| Rejected | 1 |
| Provenance | 215 attested (a source URL is recorded) |
| Pool today | 199 eligible rows from 1 contributor, the node reports a minimum of 3 |
| Active snapshot | 199 rows |
| Missions | [Consumer Automation](../missions/consumer-automation.md) (our closest match: travel, delivery and retail checks for a consumer's agent) |
| Anchor row of the submission item | `ab4c17ed928ad111dde608868058ade09cf7f0f31689557da3ecf5c2b2bc73cb` (eligible, uploaded 2026-11-14) |

## Check it

```
python3 verify_eval.py --intent RETURN_POLICY_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=RETURN_POLICY_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=RETURN_POLICY_VERIFY_GENERAL

15 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
