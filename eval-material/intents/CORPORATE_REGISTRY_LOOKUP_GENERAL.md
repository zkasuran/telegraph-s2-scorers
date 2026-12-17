# CORPORATE_REGISTRY_LOOKUP_GENERAL

Numbers as of 2026-12-17 06:16 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 839 (2026-11-01 to 2026-11-17) |
| Eligible | 633 |
| Quarantine | 206 |
| Provenance | 839 attested (a source URL is recorded) |
| Pool today | 1,266 eligible rows from 11 contributors, the node reports a minimum of 3 |
| Active snapshot | 1,266 rows |
| Missions | [Asset Management](../missions/asset-management.md), [Commodities](../missions/commodities.md), [Institutional Markets](../missions/institutional-markets.md), [Legal](../missions/legal.md), [Mining and Power](../missions/mining-and-power.md), [Stablecoin](../missions/stablecoin.md) (listed by the official mission map) |
| Anchor row of the submission item | `b1d2855e9218fc381288365906de4387e0745bd83c1f60d2b7496394fef8f5b5` (eligible, uploaded 2026-11-01) |

## Check it

```
python3 verify_eval.py --intent CORPORATE_REGISTRY_LOOKUP
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=CORPORATE_REGISTRY_LOOKUP_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=CORPORATE_REGISTRY_LOOKUP_GENERAL

206 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
