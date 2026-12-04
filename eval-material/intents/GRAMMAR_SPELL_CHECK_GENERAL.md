# GRAMMAR_SPELL_CHECK_GENERAL

Numbers as of 2026-12-04 17:14 UTC. Wallet `0xDB6c6340342e71A63cD11Ebac2185204b7777777` signed the rows below. The node never returns row content, so this page lists counts, states and identities.

| | |
|---|---|
| Rows signed by the wallet | 171 (2026-11-02 to 2026-11-13) |
| Eligible | 160 |
| Superseded | 11 |
| Provenance | 171 attested (a source URL is recorded) |
| Pool today | 172 eligible rows from 3 contributors, the node reports a minimum of 3 |
| Active snapshot | 172 rows |
| Missions | [Personal Agent](../missions/personal-agent.md) (our closest match: answers an assistant buys to finish a task) |
| Anchor row of the submission item | `557c3a36b5242b0a9c8858c9ad0095799004f1c075dc0561dcdf720de43ece60` (eligible, uploaded 2026-11-02) |

## Check it

```
python3 verify_eval.py --intent GRAMMAR_SPELL_CHECK
```

- This wallet's rows for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0xDB6c6340342e71A63cD11Ebac2185204b7777777&intent_id=GRAMMAR_SPELL_CHECK_GENERAL&limit=5000
- The pool for the Intent: https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=GRAMMAR_SPELL_CHECK_GENERAL

## Integrity

[INTEGRITY.md](../../phase3/INTEGRITY.md) reports that 35 of 39 public-check pairs our training lab stored for this Intent were rows we uploaded. They had been used as training rows.
