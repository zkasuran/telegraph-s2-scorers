# DOCUMENT_AUTHENTICITY_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 700 (2026-11-13) |
| Eligible | 159 |
| Quarantine | 541 |
| Provenance | 700 attested (a source URL is recorded) |
| Pool today | 201 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 201 rows |
| Missions | [Autonomous Systems](../missions/autonomous-systems.md), [Commodities](../missions/commodities.md), [Institutional Markets](../missions/institutional-markets.md), [Legal](../missions/legal.md), [Resources and Agriculture](../missions/resources-and-agriculture.md), [Stablecoin](../missions/stablecoin.md) (listed by the official mission map) |
| Anchor row of the submission item | `d1625eb0e48e8539495b10cd4a5fafa03906ea17ccc73ea2b79457405456aaa1` (eligible, uploaded 2026-11-13) |

## Check it

```
python3 verify_eval.py --intent DOCUMENT_AUTHENTICITY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=DOCUMENT_AUTHENTICITY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=DOCUMENT_AUTHENTICITY_GENERAL

541 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
