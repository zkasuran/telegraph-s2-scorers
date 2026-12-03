# FINANCIAL_DATA_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 240 (2026-11-01) |
| Eligible | 199 |
| Quarantine | 41 |
| Provenance | 240 attested (a source URL is recorded) |
| Pool today | 293 eligible rows from 5 contributors, the node reports a minimum of 3 |
| Active snapshot | 293 rows |
| Missions | [Institutional Markets](../missions/institutional-markets.md), [Mining and Power](../missions/mining-and-power.md), [Stablecoin](../missions/stablecoin.md) (listed by the official mission map) |
| Anchor row of the submission item | `fbd882c8a1fefe3a33767c5c8fddaa38affc094051dfc37048759617b84dc32f` (eligible, uploaded 2026-11-01) |

## Check it

```
python3 verify_eval.py --intent FINANCIAL_DATA
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=FINANCIAL_DATA_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=FINANCIAL_DATA_GENERAL

## Integrity

[INTEGRITY.md](../../phase3/INTEGRITY.md) reports that 13 of 40 public-check pairs our training lab stored for this Intent were rows we uploaded. They had been used as training rows.

41 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
