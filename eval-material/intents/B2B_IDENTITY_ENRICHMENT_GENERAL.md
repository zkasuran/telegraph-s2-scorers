# B2B_IDENTITY_ENRICHMENT_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 300 (2026-11-14) |
| Eligible | 199 |
| Quarantine | 101 |
| Provenance | 300 attested (a source URL is recorded) |
| Pool today | 366 eligible rows from 4 contributors, the node reports a minimum of 3 |
| Active snapshot | 366 rows |
| Missions | [Institutional Markets](../missions/institutional-markets.md), [Personal Agent](../missions/personal-agent.md) (listed by the official mission map) |
| Anchor row of the submission item | `39d77b1eedd9dd543a4b84439ac6f7efc1b35c5df8064f7b14cb8bdae7187067` (eligible, uploaded 2026-11-14) |

## Check it

```
python3 verify_eval.py --intent B2B_IDENTITY_ENRICHMENT
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=B2B_IDENTITY_ENRICHMENT_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=B2B_IDENTITY_ENRICHMENT_GENERAL

101 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
