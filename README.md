# Telegraph Season II, Evaluators: 14 scorers from one wallet

Entry for the Telegraph Season II hackathon, track Evaluators (the form calls it WASM). Wallet `0x8b22...5287`, Telegraph devnode on the Ethereum Sepolia testnet. Solo entry by zkasuran.



Phase 3 (added on 2 December and kept up to date): every scorer this wallet held after the foundation change of 27 November, each with its status on the node today, is in [PHASE3.md](PHASE3.md). Phase 4: every scorer won on the node's later foundation model, added automatically as the node decides it, is in [PHASE4.md](PHASE4.md). This README keeps phases 1 and 2.

Eval material (added on 3 December): the evaluation rows signed with a second wallet of the same owner, one page per Intent and per mission, are in [eval-material/README.md](eval-material/README.md). `verify_eval.py` repeats the counts.

## The result in four lines

- This wallet held **11 of the 29 canonical scorers** on the node just before 27 November 2026, 18:42:32 UTC. The next wallet held 8. The other four wallets held 5, 2, 1 and 1.
- That count comes from the live node: run `python3 verify.py --dominance`. It also matches two lists we saved on 27 and 28 November (the canonical rows are in `evidence/`).
- At 18:42:32 UTC the node replaced its foundation model. Every adapter built for the old one was replaced, ours included. The canonical scorers on the node fell from 29 to 7 and ours from 11 to 0.
- On 30 November a new package, KEYWORD_EXTRACTION registration 326, became canonical on the new foundation with 82.61% on 23 pairs. When this was written (2026-11-30, 16:55 UTC) the node listed 14 canonical scorers and this wallet held 1 of them.

## Check it in one minute

```sh
git clone https://github.com/zkasuran/telegraph-s2-scorers && cd telegraph-s2-scorers
python3 verify.py                 # all 14 scorers against the live node: author, Intent, package hash, result, status
python3 verify.py --dominance     # the 11 of 29 count, derived from the node's own list
python3 verify.py --id 326 --download   # one scorer, with its package fetched from the registered URL and hashed
```

Python 3.8 or newer. No key, no wallet, no package. Every check is a read. `VERIFY-OUTPUT.txt` is the real output of a full run on 2026-11-30.

## The 14 scorers

Each one has a folder with its own README, the node's record and the facts behind it. Results are the node's own, measured on a hidden sample that the node draws for each round.

| Intent | Registration | Node result | Compared with | Status | Missions |
|---|---|---|---|---|---|
| [KEYWORD_EXTRACTION](scorers/KEYWORD_EXTRACTION-326) | 326 | 19 of 23 = 82.61% | first Canonical | replaced 2026-12-04 (foundation change) | Personal Agent (closest fit) |
| [TASK_EXECUTION_QUALITY](scorers/TASK_EXECUTION_QUALITY-89) | 89 | 29 of 30 = 96.67% | first Canonical | replaced 27 Nov (foundation change) | Autonomous Systems, Mining and Power, Model Economy, Personal Agent, Stablecoin |
| [CODE_REVIEW](scorers/CODE_REVIEW-90) | 90 | 25 of 26 = 96.15% | first Canonical | replaced 27 Nov (foundation change) | Exchange, Model Economy |
| [URL_SCAN](scorers/URL_SCAN-91) | 91 | 29 of 29 = 100.00% | first Canonical | replaced 27 Nov (foundation change) | Consumer Platform, Personal Agent (closest fit) |
| [SANCTIONS_SCREENING_MATCH](scorers/SANCTIONS_SCREENING_MATCH-96) | 96 | 23 of 29 = 79.31% | won vs 75.86% | replaced 27 Nov (foundation change) | Commodities, Conflict Intelligence, Exchange, Institutional Markets, Legal, Stablecoin |
| [WASH_TRADING_DETECTION](scorers/WASH_TRADING_DETECTION-97) | 97 | 24 of 29 = 82.76% | first Canonical | replaced 27 Nov (foundation change) | Asset Management, Exchange, Web3 Native and DeFi |
| [THREAT_INTELLIGENCE](scorers/THREAT_INTELLIGENCE-100) | 100 | 30 of 30 = 100.00% | first Canonical | replaced 27 Nov (foundation change) | Model Economy (closest fit) |
| [TEXT_SUMMARIZATION](scorers/TEXT_SUMMARIZATION-254) | 254 | 21 of 23 = 91.30% | won vs 65.22% | replaced 27 Nov (foundation change) | Conflict Intelligence, Legal, Personal Agent, Stablecoin |
| [KEYWORD_EXTRACTION](scorers/KEYWORD_EXTRACTION-256) | 256 | 23 of 23 = 100.00% | first Canonical | replaced 27 Nov (foundation change) | Personal Agent (closest fit) |
| [LANGUAGE_TRANSLATION](scorers/LANGUAGE_TRANSLATION-266) | 266 | 23 of 27 = 85.19% | first Canonical | replaced 27 Nov (foundation change) | Consumer Platform, Legal, Personal Agent |
| [SENTIMENT_ANALYSIS](scorers/SENTIMENT_ANALYSIS-269) | 269 | 27 of 30 = 90.00% | won vs 86.67% | replaced 27 Nov (foundation change) | Conflict Intelligence, Legal, Mining and Power |
| [RESEARCH_QUERY](scorers/RESEARCH_QUERY-272) | 272 | 21 of 30 = 70.00% | first Canonical | replaced 27 Nov (foundation change) | Model Economy |
| [SECURITY_REVIEW](scorers/SECURITY_REVIEW-93) | 93 | 23 of 28 = 82.14% | first Canonical | replaced 19 Nov | Exchange, Model Economy, Web3 Native and DeFi |
| [CUSTOMER_TICKET_RESOLUTION](scorers/CUSTOMER_TICKET_RESOLUTION-98) | 98 | 30 of 30 = 100.00% | first Canonical | replaced 19 Nov | Consumer Automation (closest fit) |

Eleven of these were canonical at the same moment. Registrations 93 and 98 were canonical earlier and lost their place to other wallets on 19 November. Registration 207 was an earlier sentiment scorer of ours (83.33%). Registration 216 of another wallet replaced it. Registration 269 then won the Intent back against 216 with 90.00% against 86.67%.

## Where to look for each judging point

| Judging point | Where |
|---|---|
| Measurement validity, quality discrimination and baseline evidence | Each scorer's README, "Result and baseline": the node's own hidden-sample result, the incumbent it beat (3 times: SANCTIONS_SCREENING_MATCH 79.31% against 75.86%, TEXT_SUMMARIZATION 91.30% against 65.22%, SENTIMENT_ANALYSIS 90.00% against 86.67%) and our audit against an untrained adapter and a surface shortcut. `python3 verify.py` re-reads every result from the node. |
| Integrity and robustness | Audit groups are disjoint from training groups (normalized overlap 0 in all six training reports we hold) and were never used to pick a checkpoint. Hidden pairs are not published. Failures are listed under "What did not work", including our own failed gate on registration 326. |
| Reproducibility and protocol compatibility | `verify.py` (standard library only), `manifest.json` and the package keccak256 plus the foundation, engine and tokenizer hashes in each `node-record.json`. |
| Useful coverage and demonstrated improvement | 14 scorers over 13 Intents, 11 of them canonical at once. 11 of the 14 were the first Canonical for their Intent and 3 beat an incumbent. 13 of the 15 missions list at least one of these Intents (Asset Management, Autonomous Systems, Commodities, Conflict Intelligence, Consumer Platform, Exchange, Institutional Markets, Legal, Mining and Power, Model Economy, Personal Agent, Stablecoin, Web3 Native and DeFi). With the four closest fits it is 14. |
| Documentation and integration clarity | This README, [GUIDE.md](GUIDE.md), [HISTORY.md](HISTORY.md) and one README per scorer. |

## How they were made

The recipe is in [GUIDE.md](GUIDE.md): public datasets, answer pairs built by rule, a dataset gate, LoRA training on the node's frozen foundation model, an audit on held-out formats against an untrained adapter and a surface shortcut, packaging and checking with the Telegraph kit, then registration and the node's own hidden sample. [HISTORY.md](HISTORY.md) tells the four phases: 13 scorers on the first node, 11 after the restore and retrain, none after the foundation change and 1 since 30 November.

## What did not work

- Five of the first 13 packages did not reach Canonical after the node reset: three lost on win rate (CONTRACT_OBLIGATION_AUDIT 65.52%, EMAIL_SECURITY 60.71%, VULNERABILITY_TRIAGE 55.17%) and two failed the node's public check at 10 of 15 pairs (OPTIMAL_EXECUTION_ROUTE, QUESTION_ANSWERING).
- On 30 November five of the six new candidates were refused. CONTRACT_OBLIGATION_AUDIT scored 62.07% on 29 pairs. Four failed the public check (RESEARCH_QUERY, FACT_CHECK, QUESTION_ANSWERING and VENDOR_VERIFY).
- Our audits read 88% to 100% in every format. The node's sample read 70% to 100% and never read higher than our audit average. For 4 of the 6 scorers that have an audit report it read 8 to 27 points lower. Audit pairs are built by rule from public data and may be easier than the pairs people submit. We report both.
- Win rates rest on 23 to 30 pairs. The interval for each is in its README.

## Limits of this entry

- The node's samples are hidden. We cannot show the pairs.
- The count of 11 of 29 is a statement about one moment. When this was written the picture was 1 of 14.
- Three newer candidates (registrations 338, 339 and 340) wait for the node. They are not claimed here.
- Training data and audit rows are not published, because half of every pool is a hidden test set.
- Testnet only. No production or customer claim is made.

## Files

- `verify.py`: the checker. `manifest.json`: the facts it checks.
- `scorers/<INTENT>-<id>/README.md` and `node-record.json`: one folder per scorer.
- `evidence/`: the canonical rows from the node list before and after the change, the 13 first-node registrations with their transaction hashes and the SHA-256 of the full saved lists.
- The packages stay where the node recorded them. Registrations 89 to 272 point into `zkasuran/telegraph-catalog-miners` at pinned commits. Registration 326 is served from `tga1.zkasuran.dev`. Each scorer's README gives the exact URL and hash.

Licensed under Apache-2.0 for the documents and scripts in this repository. The adapter packages keep the terms embedded in each file.
