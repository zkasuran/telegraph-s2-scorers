# OPTIMAL_EXECUTION_ROUTE_GENERAL

Numbers as of 2026-12-03 03:34 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 353 (2026-11-11) |
| Eligible | 161 |
| Quarantine | 192 |
| Provenance | 353 attested (a source URL is recorded) |
| Pool today | 322 eligible rows from 8 contributors, the node reports a minimum of 3 |
| Active snapshot | 322 rows |
| Missions | [Web3 Native and DeFi](../missions/web3-defi.md) (our closest match: on-chain data and execution for traders and agents) |
| Anchor row of the submission item | `93a8a6ff253ab330438fe9494e86177762bf6d6efee30f62740e4edf21db033e` (eligible, uploaded 2026-11-11) |

## Check it

```
python3 verify_eval.py --intent OPTIMAL_EXECUTION_ROUTE
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=OPTIMAL_EXECUTION_ROUTE_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=OPTIMAL_EXECUTION_ROUTE_GENERAL

192 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
