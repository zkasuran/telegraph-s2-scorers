# ASSET_RESERVE_ATTESTATION_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 1 (2026-11-19) |
| Eligible | 1 |
| Provenance | 1 attested (a source URL is recorded) |
| Pool today | 132 eligible rows from 5 contributors, the node reports a minimum of 3 |
| Active snapshot | 132 rows |
| Missions | [Asset Management](../missions/asset-management.md), [Exchange](../missions/exchange.md), [Mining and Power](../missions/mining-and-power.md), [Stablecoin](../missions/stablecoin.md) (listed by the official mission map) |
| Anchor row of the submission item | `0b280854ba57f18b0a4ea9bcace49afb868d8c027c09ea1fc3382ca20be882bf` (eligible, uploaded 2026-11-19) |

## Check it

```
python3 verify_eval.py --intent ASSET_RESERVE_ATTESTATION
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=ASSET_RESERVE_ATTESTATION_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=ASSET_RESERVE_ATTESTATION_GENERAL
