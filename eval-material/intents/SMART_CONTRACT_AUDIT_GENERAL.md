# SMART_CONTRACT_AUDIT_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 270 (2026-11-11 to 2026-11-12) |
| Eligible | 217 |
| Quarantine | 53 |
| Provenance | 270 attested (a source URL is recorded) |
| Pool today | 434 eligible rows from 7 contributors, the node reports a minimum of 3 |
| Active snapshot | 434 rows |
| Missions | [Exchange](../missions/exchange.md), [Web3 Native and DeFi](../missions/web3-defi.md) (listed by the official mission map) |
| Anchor row of the submission item | `f12926123353a096222687fadb1341a977b4adc8cb98b94ae7324c98ad7a59ff` (eligible, uploaded 2026-11-11) |

## Check it

```
python3 verify_eval.py --intent SMART_CONTRACT_AUDIT
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=SMART_CONTRACT_AUDIT_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=SMART_CONTRACT_AUDIT_GENERAL

53 rows wait under a limit (`rate_limited`). The node's documents say rows held by a limit are released automatically. We cannot say when.
