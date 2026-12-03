# ONCHAIN_METRIC_VERIFY_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 511 (2026-11-01 to 2026-11-17) |
| Eligible | 256 |
| Quarantine | 255 |
| Provenance | 510 attested (a source URL is recorded) and 1 unverified |
| Pool today | 512 eligible rows from 7 contributors, the node reports a minimum of 3 |
| Active snapshot | 512 rows |
| Missions | [Asset Management](../missions/asset-management.md), [Exchange](../missions/exchange.md), [Stablecoin](../missions/stablecoin.md), [Web3 Native and DeFi](../missions/web3-defi.md) (listed by the official mission map) |
| Anchor row of the submission item | `0bedd8aca9cdd39ee6494fc24bf333eb149c12a5b489c245cb009bdaa8111683` (eligible, uploaded 2026-11-01) |

## Check it

```
python3 verify_eval.py --intent ONCHAIN_METRIC_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=ONCHAIN_METRIC_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=ONCHAIN_METRIC_VERIFY_GENERAL

## Integrity

[INTEGRITY.md](../../phase3/INTEGRITY.md) reports that 12 of 37 public-check pairs our training lab stored for this Intent were rows we uploaded. They had been used as training rows.

255 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
