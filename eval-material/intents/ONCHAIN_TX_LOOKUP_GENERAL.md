# ONCHAIN_TX_LOOKUP_GENERAL

Numbers as of 2026-12-17 06:16 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 601 (2026-11-01 to 2026-11-03) |
| Eligible | 509 |
| Quarantine | 92 |
| Provenance | 600 attested (a source URL is recorded) and 1 unverified |
| Pool today | 1,018 eligible rows from 12 contributors, the node reports a minimum of 3 |
| Active snapshot | 1,018 rows |
| Missions | [Web3 Native and DeFi](../missions/web3-defi.md) (our closest match: on-chain data and execution for traders and agents) |
| Anchor row of the submission item | `8e7bfe55bfd97bd9dc4b05885a5b759fbb142151e58654fb7e9d8633859e87d8` (eligible, uploaded 2026-11-01) |

## Check it

```
python3 verify_eval.py --intent ONCHAIN_TX_LOOKUP
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=ONCHAIN_TX_LOOKUP_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=ONCHAIN_TX_LOOKUP_GENERAL

92 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
