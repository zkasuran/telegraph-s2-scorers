# Phase 3: every scorer this wallet held after the foundation change of 27 November

Written 2026-12-06 11:10 UTC. Phase 1 and phase 2 stay in the main [README](README.md): the scorers held before the node changed its foundation model on 27 November, then registration 326 on the new one.
This page is phase 3: every scorer this wallet held on the node from 28 November on, each with its status on the node today. The node changed its foundation model again on 2026-12-04 at 20:17:06 UTC and listed every scorer built for the earlier one as superseded. Scorers won after that are added here as the node decides them. They are the final phase of this entry.

## The result in three lines

- This wallet held **62 scorers** in this phase. **4** are canonical today: this wallet holds 4 of the 11 canonical scorers on the node and the next wallet holds 6. Counted from the node's own list at the time above.
- Every one of the 62 was promoted by the node on its hidden sample, with a result of at least 70% on 14 to 30 pairs. The node's record for each is in its folder.
- None of them shows rows of our own uploads in its lineage by our check, which found such rows elsewhere on 2 December. [INTEGRITY.md](phase3/INTEGRITY.md) has the numbers, what changed and what the check cannot show.

## Check it

```sh
git clone https://github.com/zkasuran/telegraph-s2-scorers && cd telegraph-s2-scorers
python3 verify_phase3.py                 # every scorer below against the live node
python3 verify_phase3.py --id 577        # one scorer
python3 verify_phase3.py --download      # also fetch each package, compare keccak256 and read its format header
python3 verify_phase3.py --dominance     # canonical scorers per wallet, from the node's own list
```

Python 3.8 or newer. No key, no wallet, no package. Every check is a read. The scripts treat a result that changed as a failure and a scorer that was replaced since as a note.

## The 62 scorers

| Intent | Registration | Node result | Compared with | Adapter | Our rows in its lineage | Status today |
|---|---|---|---|---|---|---|
| [ACADEMIC_SEARCH](phase3/scorers/ACADEMIC_SEARCH-597) | 597 | 25 of 28 = 89.29% | first Canonical | ? | n/a | replaced 2026-12-04 |
| [AI_TEXT_DETECTION](phase3/scorers/AI_TEXT_DETECTION-659) | 659 | 20 of 21 = 95.24% | incumbent 502 at 80.95% (ours) | real-c5 | 0 | replaced 2026-12-04 |
| [API_HEALTH_CHECK](phase3/scorers/API_HEALTH_CHECK-654) | 654 | 26 of 30 = 86.67% | incumbent 500 at 63.33% (ours) | real-c5 | 0 | replaced 2026-12-04 |
| [CHATBOT_CONVERSATION](phase3/scorers/CHATBOT_CONVERSATION-360) | 360 | 20 of 24 = 83.33% | first Canonical | zero-lora | 0 | replaced 2026-12-04 |
| [CHAT_COMPLETION](phase3/scorers/CHAT_COMPLETION-411) | 411 | 22 of 23 = 95.65% | first Canonical | real-v1 | 0 | replaced 2026-12-04 |
| [CODE_REVIEW](phase3/scorers/CODE_REVIEW-671) | 671 | 26 of 28 = 92.86% | first Canonical | real-c5 | 0 | replaced 2026-12-04 |
| [CONTENT_EXTRACTION](phase3/scorers/CONTENT_EXTRACTION-410) | 410 | 19 of 22 = 86.36% | first Canonical | real-v1 | 0 | replaced 2026-12-04 |
| [CONTENT_MODERATION](phase3/scorers/CONTENT_MODERATION-354) | 354 | 24 of 27 = 88.89% | first Canonical | mod-g3 | 0 | replaced 2026-12-04 |
| [CONTRACT_OBLIGATION_AUDIT](phase3/scorers/CONTRACT_OBLIGATION_AUDIT-664) | 664 | 28 of 29 = 96.55% | incumbent 349 at 89.66% (other wallet) | real-c5 | 0 | replaced 2026-12-04 |
| [CORPORATE_REGISTRY_LOOKUP](phase3/scorers/CORPORATE_REGISTRY_LOOKUP-665) | 665 | 25 of 30 = 83.33% | incumbent 316 at 80.00% (other wallet) | real-c5 | 0 | replaced 2026-12-04 |
| [CRYPTO_YIELD_RATE](phase3/scorers/CRYPTO_YIELD_RATE-781) | 781 | 25 of 30 = 83.33% | incumbent 529 at 70.00% (ours) | real-c6 | 0 | replaced 2026-12-04 |
| [DNS_RECORD_LOOKUP](phase3/scorers/DNS_RECORD_LOOKUP-760) | 760 | 24 of 29 = 82.76% | incumbent 753 at 75.86% (ours) | real-c3 | 0 | replaced 2026-12-04 |
| [DOCUMENT_AUTHENTICITY](phase3/scorers/DOCUMENT_AUTHENTICITY-656) | 656 | 22 of 28 = 78.57% | incumbent 544 at 71.43% (ours) | real-c5 | 0 | replaced 2026-12-04 |
| [EMAIL_SECURITY](phase3/scorers/EMAIL_SECURITY-630) | 630 | 24 of 28 = 85.71% | first Canonical | real-c1 | 0 | replaced 2026-12-04 |
| [EMAIL_SECURITY](phase3/scorers/EMAIL_SECURITY-947) | 947 | 24 of 28 = 85.71% | first Canonical | synth-g1b | 0 | canonical |
| [EVENT_OUTCOME_RESOLUTION](phase3/scorers/EVENT_OUTCOME_RESOLUTION-765) | 765 | 22 of 30 = 73.33% | incumbent 534 at 53.33% (ours) | real-c6 | 0 | replaced 2026-12-04 |
| [GAME_RESULT](phase3/scorers/GAME_RESULT-661) | 661 | 21 of 30 = 70.00% | incumbent 577 at 63.33% (ours) | real-c5 | 0 | replaced 2026-12-04 |
| [GAS_PRICE](phase3/scorers/GAS_PRICE-695) | 695 | 22 of 26 = 84.62% | first Canonical | real-c5 | 0 | replaced 2026-12-04 |
| [GRID_POWER_PRICE](phase3/scorers/GRID_POWER_PRICE-631) | 631 | 18 of 23 = 78.26% | first Canonical | real-v8 | 0 | replaced 2026-12-04 |
| [IMAGE_CAPTIONING](phase3/scorers/IMAGE_CAPTIONING-653) | 653 | 17 of 24 = 70.83% | incumbent 623 at 66.67% (ours) | real-c5 | 0 | replaced 2026-12-04 |
| [INVOICE_LEDGER_RECONCILE](phase3/scorers/INVOICE_LEDGER_RECONCILE-599) | 599 | 18 of 21 = 85.71% | first Canonical | real-v7 | 0 | replaced 2026-12-04 |
| [IP_GEOLOCATION](phase3/scorers/IP_GEOLOCATION-475) | 475 | 13 of 14 = 92.86% | first Canonical | real-v2 | 0 | replaced 2026-12-04 |
| [KEYWORD_EXTRACTION](scorers/KEYWORD_EXTRACTION-326) | 326 | 19 of 23 = 82.61% | first Canonical | keyword-m2 | n/a | replaced 2026-12-04 |
| [LANGUAGE_TRANSLATION](phase3/scorers/LANGUAGE_TRANSLATION-530) | 530 | 26 of 27 = 96.30% | incumbent 405 at 74.07% (other wallet) | real-v4b | 0 | replaced 2026-12-04 |
| [LIQUIDITY_DEPTH_VERIFY](phase3/scorers/LIQUIDITY_DEPTH_VERIFY-948) | 948 | 23 of 30 = 76.67% | first Canonical | synth-g1b | 0 | canonical |
| [LLM_OUTPUT_EVALUATION](phase3/scorers/LLM_OUTPUT_EVALUATION-478) | 478 | 27 of 30 = 90.00% | incumbent 292 at 66.67% (other wallet) | real-v2 | 0 | replaced 2026-12-04 |
| [LLM_OUTPUT_EVALUATION](phase3/scorers/LLM_OUTPUT_EVALUATION-951) | 951 | 26 of 28 = 92.86% | first Canonical | synth-g1b | 0 | canonical |
| [MALWARE_DETECTION](phase3/scorers/MALWARE_DETECTION-503) | 503 | 22 of 23 = 95.65% | first Canonical | real-v4 | 0 | replaced 2026-12-04 |
| [MEDIA_FORENSIC_VERIFY](phase3/scorers/MEDIA_FORENSIC_VERIFY-504) | 504 | 20 of 25 = 80.00% | first Canonical | real-v4 | 0 | replaced 2026-12-04 |
| [MINING_HASHPRICE_VERIFY](phase3/scorers/MINING_HASHPRICE_VERIFY-687) | 687 | 21 of 30 = 70.00% | first Canonical | real-c5 | 0 | replaced 2026-12-04 |
| [NEWS_HEADLINES](phase3/scorers/NEWS_HEADLINES-483) | 483 | 20 of 25 = 80.00% | first Canonical | real-v3 | 0 | replaced 2026-12-04 |
| [NEWS_SEARCH](phase3/scorers/NEWS_SEARCH-667) | 667 | 24 of 30 = 80.00% | incumbent 413 at 73.33% (ours) | real-c5 | 0 | replaced 2026-12-04 |
| [ONCHAIN_METRIC_VERIFY](phase3/scorers/ONCHAIN_METRIC_VERIFY-759) | 759 | 19 of 25 = 76.00% | first Canonical | real-c3 | 0 | replaced 2026-12-04 |
| [PLAGIARISM_DETECTION](phase3/scorers/PLAGIARISM_DETECTION-601) | 601 | 19 of 25 = 76.00% | first Canonical | real-v7 | 0 | replaced 2026-12-04 |
| [PRODUCT_AUTHENTICITY](phase3/scorers/PRODUCT_AUTHENTICITY-663) | 663 | 28 of 30 = 93.33% | incumbent 351 at 86.67% (other wallet) | real-c5 | 0 | replaced 2026-12-04 |
| [QUESTION_ANSWERING](phase3/scorers/QUESTION_ANSWERING-445) | 445 | 27 of 30 = 90.00% | first Canonical | real-v1 | 0 | replaced 2026-12-04 |
| [REGRESSION_VERIFY](phase3/scorers/REGRESSION_VERIFY-602) | 602 | 21 of 22 = 95.45% | incumbent 493 at 77.27% (ours) | real-v7 | 0 | replaced 2026-12-04 |
| [RESEARCH_QUERY](phase3/scorers/RESEARCH_QUERY-677) | 677 | 26 of 30 = 86.67% | first Canonical | real-c5 | 0 | replaced 2026-12-04 |
| [SANCTIONS_SCREENING_MATCH](phase3/scorers/SANCTIONS_SCREENING_MATCH-780) | 780 | 23 of 29 = 79.31% | incumbent 369 at 75.86% (other wallet) | real-c6 | 0 | replaced 2026-12-04 |
| [SATELLITE_IMAGERY_ANALYSIS](phase3/scorers/SATELLITE_IMAGERY_ANALYSIS-484) | 484 | 18 of 23 = 78.26% | first Canonical | real-v3 | 0 | replaced 2026-12-04 |
| [SECURITY_REVIEW](phase3/scorers/SECURITY_REVIEW-786) | 786 | 22 of 28 = 78.57% | first Canonical | real-c6 | 0 | replaced 2026-12-04 |
| [SENTIMENT_ANALYSIS](phase3/scorers/SENTIMENT_ANALYSIS-409) | 409 | 28 of 30 = 93.33% | incumbent 346 at 90.00% (other wallet) | sent-g4b | 0 | replaced 2026-12-04 |
| [SHIPMENT_DELAY_RISK](phase3/scorers/SHIPMENT_DELAY_RISK-472) | 472 | 21 of 21 = 100.00% | first Canonical | real-v2 | 0 | replaced 2026-12-04 |
| [SLA_COMPLIANCE](phase3/scorers/SLA_COMPLIANCE-616) | 616 | 25 of 30 = 83.33% | first Canonical | real-v8 | 0 | replaced 2026-12-04 |
| [SMART_CONTRACT_AUDIT](phase3/scorers/SMART_CONTRACT_AUDIT-668) | 668 | 29 of 29 = 100.00% | incumbent 312 at 75.86% (other wallet) | real-c5 | 0 | replaced 2026-12-04 |
| [STORM_ALERT](phase3/scorers/STORM_ALERT-657) | 657 | 24 of 30 = 80.00% | incumbent 607 at 70.00% (other wallet) | real-c5 | 0 | replaced 2026-12-04 |
| [TASK_EXECUTION_QUALITY](phase3/scorers/TASK_EXECUTION_QUALITY-397) | 397 | 28 of 30 = 93.33% | first Canonical | real-v1 | 0 | replaced 2026-12-04 |
| [TEXT_CLASSIFICATION](phase3/scorers/TEXT_CLASSIFICATION-417) | 417 | 19 of 23 = 82.61% | first Canonical | gen-v1 | 0 | replaced 2026-12-04 |
| [THREAT_INTELLIGENCE](phase3/scorers/THREAT_INTELLIGENCE-399) | 399 | 29 of 30 = 96.67% | first Canonical | real-v1 | 0 | replaced 2026-12-04 |
| [THREAT_IP_REPUTATION](phase3/scorers/THREAT_IP_REPUTATION-465) | 465 | 20 of 24 = 83.33% | first Canonical | real-v2 | 0 | replaced 2026-12-04 |
| [TOKEN_HOLDER_COUNT](phase3/scorers/TOKEN_HOLDER_COUNT-641) | 641 | 22 of 22 = 100.00% | first Canonical | real-v8 | 0 | replaced 2026-12-04 |
| [TOKEN_TOTAL_SUPPLY_VERIFY](phase3/scorers/TOKEN_TOTAL_SUPPLY_VERIFY-590) | 590 | 24 of 29 = 82.76% | first Canonical | real-v6 | 0 | replaced 2026-12-04 |
| [TRANSACTION_RISK](phase3/scorers/TRANSACTION_RISK-423) | 423 | 18 of 20 = 90.00% | incumbent 421 at 75.00% (ours) | real-v1 | 0 | replaced 2026-12-04 |
| [TVL_LOOKUP](phase3/scorers/TVL_LOOKUP-755) | 755 | 16 of 20 = 80.00% | first Canonical | real-c4 | 0 | replaced 2026-12-04 |
| [TWITTER_SEARCH](phase3/scorers/TWITTER_SEARCH-766) | 766 | 18 of 25 = 72.00% | incumbent 490 at 68.00% (ours) | real-c6 | 0 | replaced 2026-12-04 |
| [URL_SAFE](phase3/scorers/URL_SAFE-954) | 954 | 20 of 23 = 86.96% | incumbent 956 at 78.26% (ours) | synth-g1a | 0 | canonical |
| [VENDOR_VERIFY](phase3/scorers/VENDOR_VERIFY-734) | 734 | 25 of 30 = 83.33% | incumbent 669 at 80.00% (ours) | real-c4 | 0 | replaced 2026-12-04 |
| [VESSEL_TELEMETRY_VERIFY](phase3/scorers/VESSEL_TELEMETRY_VERIFY-488) | 488 | 14 of 17 = 82.35% | first Canonical | real-v3 | 0 | replaced 2026-12-04 |
| [WALLET_BALANCE_CHECK](phase3/scorers/WALLET_BALANCE_CHECK-642) | 642 | 21 of 25 = 84.00% | first Canonical | real-v8 | 0 | replaced 2026-12-04 |
| [WASH_TRADING_DETECTION](phase3/scorers/WASH_TRADING_DETECTION-596) | 596 | 30 of 30 = 100.00% | first Canonical | real-v6 | 0 | replaced 2026-12-04 |
| [WEATHER_FORECAST_VERIFY](phase3/scorers/WEATHER_FORECAST_VERIFY-673) | 673 | 25 of 30 = 83.33% | first Canonical | real-c5 | 0 | replaced 2026-12-04 |
| [WEB_SEARCH](phase3/scorers/WEB_SEARCH-777) | 777 | 21 of 30 = 70.00% | incumbent 645 at 63.33% (ours) | real-c6 | 0 | replaced 2026-12-04 |

"Our rows in its lineage" counts rows of our own uploads for that Intent in the training data of the adapter and its ancestors, found by prompt match. 0 is a floor, not a proof. "Status today" is read from the node when this page is built.

Also read [GUIDE.md](phase3/GUIDE.md) for the data and the training. [phase3/manifest.json](phase3/manifest.json) holds every number above in one file.
