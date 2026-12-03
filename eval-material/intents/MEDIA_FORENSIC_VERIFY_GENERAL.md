# MEDIA_FORENSIC_VERIFY_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 420 (2026-11-13) |
| Eligible | 174 |
| Quarantine | 246 |
| Provenance | 420 attested (a source URL is recorded) |
| Pool today | 207 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 207 rows |
| Missions | [Conflict Intelligence](../missions/conflict-intelligence.md), [Consumer Platform](../missions/consumer-platform.md) (listed by the official mission map) |
| Anchor row of the submission item | `c2ae2bcb290369df0569c2fb1813678fbff3a8b28cbdbab75e3ad295bf53ce54` (eligible, uploaded 2026-11-13) |

## Check it

```
python3 verify_eval.py --intent MEDIA_FORENSIC_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=MEDIA_FORENSIC_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=MEDIA_FORENSIC_VERIFY_GENERAL

246 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
