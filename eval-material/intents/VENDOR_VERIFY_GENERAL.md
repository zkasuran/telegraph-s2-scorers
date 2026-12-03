# VENDOR_VERIFY_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 640 (2026-11-13) |
| Eligible | 442 |
| Quarantine | 198 |
| Provenance | 640 attested (a source URL is recorded) |
| Pool today | 884 eligible rows from 8 contributors, the node reports a minimum of 3 |
| Active snapshot | 884 rows |
| Missions | [Personal Agent](../missions/personal-agent.md) (listed by the official mission map) |
| Anchor row of the submission item | `ee13e79c9cbff2fe4cb0366e918af83a2182b5570d91440cdd9d22a1e6ea918d` (eligible, uploaded 2026-11-13) |

## Check it

```
python3 verify_eval.py --intent VENDOR_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=VENDOR_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=VENDOR_VERIFY_GENERAL

198 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
