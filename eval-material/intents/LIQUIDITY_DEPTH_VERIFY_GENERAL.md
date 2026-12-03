# LIQUIDITY_DEPTH_VERIFY_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 19 (2026-11-03 to 2026-11-27) |
| Eligible | 19 |
| Provenance | 5 attested (a source URL is recorded) and 14 unverified |
| Pool today | 576 eligible rows from 10 contributors, the node reports a minimum of 3 |
| Active snapshot | 576 rows |
| Missions | [Asset Management](../missions/asset-management.md), [Exchange](../missions/exchange.md), [Institutional Markets](../missions/institutional-markets.md), [Stablecoin](../missions/stablecoin.md), [Web3 Native and DeFi](../missions/web3-defi.md) (listed by the official mission map) |
| Anchor row of the submission item | `e417b989edd7afe35b1f50219fb3e0156678560a708be9215a5f883636eaab39` (eligible, uploaded 2026-11-03) |

## Check it

```
python3 verify_eval.py --intent LIQUIDITY_DEPTH_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=LIQUIDITY_DEPTH_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=LIQUIDITY_DEPTH_VERIFY_GENERAL
