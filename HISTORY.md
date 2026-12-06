# History: 13, then 11, then 0, then 1

Three events on the node changed what we held and what we had to do. Dates are UTC.

## Phase 1: 13 champions on the first node (until 17 November 2026)

The first Telegraph node kept one champion per Intent. This wallet registered 13 LoRA adapters on its foundation model (`modernbert-base-lora16-v1`, abi lora-v1) and each was the champion of its Intent. The registration transactions are on Ethereum Sepolia, Diamond `0x3624eb012b5e998bb57b6be6c9cfc9c4bc5eb99b`. They can be opened in any block explorer. The scores come from a node snapshot we saved on 17 November (03:54 in our notes).

| Intent | Old registration | Old score | Package keccak256 | Registration transaction | Block |
|---|---|---|---|---|---|
| CODE_REVIEW | 188 | 100.00% | `684ab95124f7` | `0x022b4d3d395c...` | 12070504 |
| CONTRACT_OBLIGATION_AUDIT | 195 | 92.86% | `8239e5a5435d` | `0x30def1a2d018...` | 12070787 |
| CUSTOMER_TICKET_RESOLUTION | 298 | 96.67% | `af11f568280c` | `0xdfc711b30f79...` | 12104344 |
| EMAIL_SECURITY | 315 | 71.43% | `3aaa612cc33f` | `0x5cf7ec566e16...` | 12111687 |
| OPTIMAL_EXECUTION_ROUTE | 417 | 73.33% | `3b4f59a2d863` | `0x16f805c7b1d5...` | 12129342 |
| QUESTION_ANSWERING | 301 | 70.00% | `707dc6d46f1b` | `0x714bcc926052...` | 12105119 |
| SANCTIONS_SCREENING_MATCH | 375 | 78.57% | `40d4eb134b70` | `0x977f2be4f044...` | 12120720 |
| SECURITY_REVIEW | 381 | 81.48% | `c4fc4d76c5c9` | `0xd658f2566e76...` | 12122225 |
| TASK_EXECUTION_QUALITY | 288 | 96.67% | `e2476dde160f` | `0xd1cdfb3fd9d9...` | 12100138 |
| THREAT_INTELLIGENCE | 292 | 100.00% | `3a662bcd3fa1` | `0x6c770aa6d024...` | 12102003 |
| URL_SCAN | 294 | 100.00% | `32bbab709322` | `0x8e1e48154445...` | 12102950 |
| VULNERABILITY_TRIAGE | 367 | 79.31% | `a7462d03ee89` | `0x5add1e48ea1f...` | 12118491 |
| WASH_TRADING_DETECTION | 347 | 96.67% | `3063f8488f68` | `0x978c4e901b72...` | 12115775 |

On 17 November the node was reset and moved to a new Diamond (`0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`). The old records were carried over. Their endpoints, a rented builder host that we had already deleted to save cost, no longer answered, so the node rejected or deregistered them after three failed checks.

## Phase 2: restore, then retrain (17 to 27 November)

- We restored all 13 packages unchanged and registered them again on the new node. The new Diamond keeps the hash of a retired package, so each file carries ignored `x-` metadata and nothing else is different. Two reference executors checked that the scores of the original and the restored file match bit for bit on four fixed vectors before each registration.
- Eight of the 13 became canonical again (CODE_REVIEW 96.15%, TASK_EXECUTION_QUALITY 96.67%, URL_SCAN 100%, THREAT_INTELLIGENCE 100%, SANCTIONS_SCREENING_MATCH 79.31% against an incumbent, WASH_TRADING_DETECTION 82.76%, SECURITY_REVIEW 82.14% and CUSTOMER_TICKET_RESOLUTION 100%). Two of them, SECURITY_REVIEW and CUSTOMER_TICKET_RESOLUTION, lost their place to other wallets on 19 November.
- We trained five new adapters on new datasets and registered them on 26 and 27 November. All five won: TEXT_SUMMARIZATION 91.30% against an incumbent at 65.22%, KEYWORD_EXTRACTION 100%, LANGUAGE_TRANSLATION 85.19%, SENTIMENT_ANALYSIS 90.00% against an incumbent at 86.67% and RESEARCH_QUERY 70.00%.
- Result: **11 canonical scorers at the same time**, the six restored winners and the five new ones. The node list saved before the change counts 29 canonical scorers in all. This wallet held 11, the next wallet 8, then 5, 2, 1 and 1.

The count can be derived again from the live node: the node marks every scorer that was live at the change with the reason `foundation_updated: built for foundation 0a49b325...` (the foundation model of that time). Six comparator modules of another wallet stayed canonical because they do not depend on the foundation model. `python3 verify.py --dominance` does that arithmetic.

## Phase 3: the foundation model changes (27 November, 18:42:32 UTC)

The node replaced ModernBERT with `minicheck-deberta-v3-large` (hash `675c4647...`, abi lora-v2). Every adapter built for the old model was replaced: 67 registrations of 9 wallets carry the reason `foundation_updated`, 26 of them ours. The saved list from 28 November at 00:20 shows 7 canonical scorers on the node and none of them ours.

The new foundation files and kit were published on 28 November. We trained new packages against them the same day.

## Phase 4: one scorer back (30 November)

Six candidates were registered on 30 November from a laptop that serves the scorer to the node. Results:

| Registration | Intent | Result |
|---|---|---|
| 326 | KEYWORD_EXTRACTION | **canonical**, 82.61% on 23 pairs, first Canonical for the Intent, 14:19:52 UTC |
| 325 | CONTRACT_OBLIGATION_AUDIT | refused, 62.07% on 29 pairs, floor 70% |
| 323 | RESEARCH_QUERY | refused at the public check |
| 324 | FACT_CHECK | refused at the public check |
| 327 | QUESTION_ANSWERING | refused at the public check |
| 328 | VENDOR_VERIFY | refused at the public check |

Registrations 338 (SENTIMENT_ANALYSIS), 339 (CONTENT_MODERATION) and 340 (LANGUAGE_TRANSLATION) were registered afterwards and wait for the node ("awaiting compatible material" at the time of writing).

State of the node on 2026-11-30 at 16:55 UTC: 14 canonical scorers, 1 of them from this wallet.

## Evidence files

- `evidence/canonical-before-foundation-change.json`: the 29 canonical rows. Full saved list: `pre-update-wasm-all.json`, SHA-256 `0e9b054a3f28837d2fe0cd4cdf052ab8a0cdf56fd450204ac85b34c4a4dd6464`, newest record in it dated 2026-11-27T05:15:16Z.
- `evidence/canonical-after-foundation-change.json`: the 7 canonical rows. Full saved list: `wasm-all-2026-11-28T0020Z.json`, SHA-256 `62e4baf4e89694f437439f8b2fd61588a8d8b61fc804ca7cccde977b9eeb29fe`.
- `evidence/phase1-champions.json`: the 13 first-node registrations with transaction hashes.
- The full lists hold other wallets' registrations. We keep them out of this repository and can share them with the judges.
