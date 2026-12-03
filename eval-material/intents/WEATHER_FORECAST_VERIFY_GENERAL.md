# WEATHER_FORECAST_VERIFY_GENERAL

Numbers as of 2026-12-03 08:13 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 159 (2026-11-01) |
| Eligible | 156 |
| Rejected | 3 |
| Provenance | 159 attested (a source URL is recorded) |
| Pool today | 1,066 eligible rows from 10 contributors, the node reports a minimum of 3 |
| Active snapshot | 1,066 rows |
| Missions | [Autonomous Systems](../missions/autonomous-systems.md), [Commodities](../missions/commodities.md), [Conflict Intelligence](../missions/conflict-intelligence.md), [Consumer Platform](../missions/consumer-platform.md), [Mining and Power](../missions/mining-and-power.md), [Resources and Agriculture](../missions/resources-and-agriculture.md) (listed by the official mission map) |
| Anchor row of the submission item | `3a3da379a8d992d05127c39cee5819031e83cafef8aa4245eda56f12735c1703` (eligible, uploaded 2026-11-01) |

## Check it

```
python3 verify_eval.py --intent WEATHER_FORECAST_VERIFY
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=WEATHER_FORECAST_VERIFY_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=WEATHER_FORECAST_VERIFY_GENERAL
