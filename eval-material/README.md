# Telegraph Season II, Eval material: signed rows for all fifteen missions

Season II of the Telegraph hackathon, the optional Eval material section. Solo entry by zkasuran. This folder describes the evaluation rows that one wallet signed and uploaded to the Telegraph devnode (Ethereum Sepolia testnet). The same entry also holds the Evaluators track (this repository), the Miners track ([telegraph-s2-miners](https://github.com/zkasuran/telegraph-s2-miners)) and the Apps track ([paydate](https://github.com/zkasuran/paydate)).

## Which wallet

The rows are credited to `0xDB6c6340342e71A63cD11Ebac2185204b7777777`, a second wallet of the same owner. The entry's registration wallet, `0x8b224783fe5b3c52b7db0cb9b1754f8812b75287`, holds none of them. The submission form lists eval rows by the wallet that is signed in, so this section is sent from a sign-in with the wallet that signed the rows.

## What is here (numbers as of 2026-12-03 03:34 UTC)

| | |
|---|---|
| Rows signed by the wallet | 24,611 (2026-11-01 to 2026-11-27) |
| Intents with rows | 102 |
| Intents with at least one eligible row (one submission item each) | 101 |
| Eligible rows | 15,058 |
| Waiting under a limit (quarantine, rate_limited) | 9,180 |
| Rejected | 246 |
| Superseded | 127 |
| Attested (a source URL is recorded) | 24,543 |
| Unverified | 68 |
| Distinct case ids | 24,474 |
| Missions with at least one Intent that has rows | 15 of 15 |

## The fifteen missions

| Mission | Listed Intents with rows | Closest-fit Intents with rows | Rows | Eligible |
|---|---|---|---|---|
| [Exchange](missions/exchange.md) | 11 | 0 | 3,718 | 2,577 |
| [Stablecoin](missions/stablecoin.md) | 16 | 5 | 3,628 | 2,483 |
| [Institutional Markets](missions/institutional-markets.md) | 10 | 0 | 3,112 | 2,149 |
| [Legal](missions/legal.md) | 12 | 0 | 4,083 | 2,777 |
| [Conflict Intelligence](missions/conflict-intelligence.md) | 15 | 0 | 3,721 | 2,628 |
| [Resources and Agriculture](missions/resources-and-agriculture.md) | 12 | 1 | 3,091 | 1,456 |
| [Consumer Platform](missions/consumer-platform.md) | 15 | 1 | 4,810 | 2,252 |
| [Commodities](missions/commodities.md) | 8 | 1 | 3,169 | 1,977 |
| [Personal Agent](missions/personal-agent.md) | 13 | 12 | 6,918 | 4,275 |
| [Model Economy](missions/model-economy.md) | 13 | 7 | 5,474 | 3,439 |
| [Autonomous Systems](missions/autonomous-systems.md) | 11 | 0 | 3,860 | 1,918 |
| [Mining and Power](missions/mining-and-power.md) | 15 | 0 | 3,585 | 2,344 |
| [Asset Management](missions/asset-management.md) | 15 | 1 | 2,604 | 2,045 |
| [Web3 Native and DeFi](missions/web3-defi.md) | 9 | 7 | 3,848 | 3,053 |
| [Consumer Automation](missions/consumer-automation.md) | 9 | 4 | 2,926 | 1,735 |

An Intent can serve several missions, so the rows in this table add up to more than the total. 63 Intents are listed by the official mission map and 39 are our closest match. Each page says which.

## What the node shows

The node never returns row content. For each row it returns the Intent, a row hash, a case id, a state, a provenance class, the quality rules version and two times. So the evidence here is counts, states and row identities. This package makes no claim about the quality of the rows beyond the node's own states and provenance classes. No row content is published.

## What is submitted

The form lists eval rows one by one. Submitting 24,611 rows one by one would be padding, so the entry carries 101 items, one per Intent. Each item is anchored on the earliest eligible row of its Intent, says that it stands for all rows of the Intent and gives the counts. The anchor of every item is in [intents.csv](intents.csv).

## Check it

```
git clone https://github.com/zkasuran/telegraph-s2-scorers && cd telegraph-s2-scorers
python3 verify_eval.py
```

The script reads the public node and prints one line per Intent: `same` when the node's count equals the number in [intents.csv](intents.csv), `moved` when the node released or changed rows since then and `FAIL` when a documented row is no longer under the wallet. [VERIFY-OUTPUT.txt](VERIFY-OUTPUT.txt) is the output of a run made when these files were written.

## What went wrong and what is not checked

- 9,180 of the 24,611 rows (37 percent) are in quarantine with the reason `rate_limited`. The node's documents say rows held by the daily limit or the pool-share cap are released automatically. We do not know when. They are not counted as eligible here.
- 246 rows were rejected (234 near_duplicate, 10 source_unparseable, 2 source_url_rejected) and 127 were superseded (duplicate_case). They are listed on the Intent pages and claimed for nothing.
- TOKEN_HOLDER_COUNT_GENERAL has no eligible row from this wallet, so it has no submission item.
- 15 Intents have fewer contributors than the minimum the node reports (`min_submitters`): CARRIER_SERVICEABILITY, CLOUD_RESOURCE_USAGE, COMMERCE_PURCHASE_VERIFY, CREDIT_SCORE_VERIFY, EMBEDDING_GENERATION, ENTITY_EXTRACTION, FARE_RULE_VERIFY, FLIGHT_AVAILABILITY, HOTEL_AVAILABILITY, RETURN_POLICY_VERIFY, SEMANTIC_SIMILARITY, SHIP_RATE_ETA, SPEECH_TO_TEXT, TELEGRAPH_KNOWLEDGE and TEXT_TO_SPEECH. We do not know what that means for each Intent, because the node's documents treat truth-source rows and question rows differently.
- 26 Intents have only one or two eligible rows from this wallet. The node's documents say a truth source needs no minimum number of contributors, so a single row can matter there. The node's row metadata does not say which rows are truth sources, so this package makes no split.
- Eligible does not mean used. We cannot see which rows the hidden test half holds or which rows the node drew. We also do not know how the hackathon scores this section.
- Our training lab found on 2 December that part of our own uploads had been used as training rows for our own scorers. [INTEGRITY.md](../phase3/INTEGRITY.md) has the numbers. The Intent pages name the Intents it concerns.
- The mission match is ours where an Intent is in no mission list. It is a reading of the Intent's name, not a statement by the mission owners.
- The counts are a snapshot. The node moves rows between states and other contributors add rows, so `verify_eval.py` prints the live numbers next to the documented ones.
- Provenance classes are the node's: `attested` means a source URL was recorded, not that the content was checked by us.

## Files

- `intents.csv` the documented numbers and the anchor row of every Intent.
- `intents/<INTENT>.md` one page per Intent.
- `missions/<mission>.md` one page per mission, with the mission thread link.
- `VERIFY-OUTPUT.txt` the output of `verify_eval.py` when these files were written.
- `../verify_eval.py` the script.

Licensed under Apache-2.0.
