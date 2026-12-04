# WEB_SEARCH_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 193 (2026-11-02) |
| Eligible | 190 |
| Rejected | 3 |
| Provenance | 193 attested (a source URL is recorded) |
| Pool today | 481 eligible rows from 6 contributors, the node reports a minimum of 3 |
| Active snapshot | 481 rows |
| Missions | [Asset Management](../missions/asset-management.md), [Commodities](../missions/commodities.md), [Conflict Intelligence](../missions/conflict-intelligence.md), [Consumer Platform](../missions/consumer-platform.md), [Legal](../missions/legal.md), [Mining and Power](../missions/mining-and-power.md), [Personal Agent](../missions/personal-agent.md) (listed by the official mission map) |
| Anchor row of the submission item | `b7eab262622eb713fd5bb90a9dd5b82d651cf61263142a900dafa17c5cb1b658` (eligible, uploaded 2026-11-02) |

## Check it

```
python3 verify_eval.py --intent WEB_SEARCH
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=WEB_SEARCH_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=WEB_SEARCH_GENERAL

## Integrity

[INTEGRITY.md](../../phase3/INTEGRITY.md) reports that 20 of 63 public-check pairs our training lab stored for this Intent were rows we uploaded. They had been used as training rows.
