# PLAGIARISM_DETECTION_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 814 (2026-11-11) |
| Eligible | 174 |
| Quarantine | 640 |
| Provenance | 814 attested (a source URL is recorded) |
| Pool today | 205 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 205 rows |
| Missions | [Consumer Platform](../missions/consumer-platform.md) (our closest match: checking what is real before a platform acts on it) |
| Anchor row of the submission item | `c4175781aa0ba1ef2a000fab8ff2cc96092e5c828b221244c61c312fce1f21de` (eligible, uploaded 2026-11-11) |

## Check it

```
python3 verify_eval.py --intent PLAGIARISM_DETECTION
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=PLAGIARISM_DETECTION_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=PLAGIARISM_DETECTION_GENERAL

640 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
