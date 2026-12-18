# Phase 4: every scorer this wallet won on the node's later foundation model

Written 2026-12-18 01:08 UTC. Phase 1 and phase 2 are in the main [README](README.md) and phase 3 is in [PHASE3.md](PHASE3.md).
This page is phase 4: every scorer this wallet won after the node changed its foundation model again on 2026-12-04 at 20:17:06 UTC. That model is MiniCheck DeBERTa v3 large, full fine-tune with reference (hash ec915083...). Each new win is added here when the node decides it.

## The result in three lines

- This wallet won **59 scorers** in this phase. **57** are canonical today: this wallet holds 57 of the 75 canonical scorers on the node and the next wallet holds 17. Counted from the node's own list at the time above.
- Every one of the 59 was promoted by the node on its hidden sample, with a result of at least 59% on 12 to 30 pairs. The node's record for each is in its folder.
- None of them shows rows of our own uploads in its lineage by our check, which found such rows elsewhere on 2 December. [INTEGRITY.md](phase4/INTEGRITY.md) has the numbers, what changed and what the check cannot show.

## Check it

```sh
git clone https://github.com/zkasuran/telegraph-s2-scorers && cd telegraph-s2-scorers
python3 verify_phase4.py                 # every scorer below against the live node
python3 verify_phase4.py --id 1197        # one scorer
python3 verify_phase4.py --download      # also fetch each package, compare keccak256 and read its format header
python3 verify_phase4.py --dominance     # canonical scorers per wallet, from the node's own list
```

Python 3.8 or newer. No key, no wallet, no package. Every check is a read. The scripts treat a result that changed as a failure and a scorer that was replaced since as a note.

## The 59 scorers

| Intent | Registration | Node result | Compared with | Adapter | Our rows in its lineage | Status today |
|---|---|---|---|---|---|---|
| [ACADEMIC_SEARCH](phase4/scorers/ACADEMIC_SEARCH-1197) | 1197 | 24 of 28 = 85.71% | first Canonical, foundation alone at 75.00% | ? | n/a | canonical |
| [API_HEALTH_CHECK](phase4/scorers/API_HEALTH_CHECK-885) | 885 | 27 of 30 = 90.00% | first Canonical, foundation alone at 80.00% | synth-g1a | 0 | replaced 2026-12-10 |
| [B2B_IDENTITY_ENRICHMENT](phase4/scorers/B2B_IDENTITY_ENRICHMENT-1491) | 1491 | 19 of 24 = 79.17% | first Canonical, foundation alone at 54.17% | ? | n/a | canonical |
| [CODE_REVIEW](phase4/scorers/CODE_REVIEW-1512) | 1512 | 28 of 29 = 96.55% | first Canonical, foundation alone at 96.55% | ? | n/a | canonical |
| [CONTENT_EXTRACTION](phase4/scorers/CONTENT_EXTRACTION-889) | 889 | 22 of 22 = 100.00% | first Canonical, foundation alone at 81.82% | synth-g1a | 0 | canonical |
| [CORPORATE_REGISTRY_LOOKUP](phase4/scorers/CORPORATE_REGISTRY_LOOKUP-1434) | 1434 | 25 of 30 = 83.33% | first Canonical, foundation alone at 70.00% | ? | n/a | canonical |
| [CROSS_CHAIN_STATE_VERIFY](phase4/scorers/CROSS_CHAIN_STATE_VERIFY-1022) | 1022 | 11 of 12 = 91.67% | first Canonical, foundation alone at 58.33% | ? | n/a | canonical |
| [CRYPTO_YIELD_RATE](phase4/scorers/CRYPTO_YIELD_RATE-1041) | 1041 | 26 of 30 = 86.67% | first Canonical, foundation alone at 50.00% | ? | n/a | canonical |
| [DNS_RECORD_LOOKUP](phase4/scorers/DNS_RECORD_LOOKUP-1023) | 1023 | 19 of 24 = 79.17% | first Canonical, foundation alone at 58.33% | ? | n/a | canonical |
| [DOCUMENT_AUTHENTICITY](phase4/scorers/DOCUMENT_AUTHENTICITY-1528) | 1528 | 22 of 27 = 81.48% | first Canonical, foundation alone at 74.07% | ? | n/a | canonical |
| [EMAIL_SECURITY](phase4/scorers/EMAIL_SECURITY-947) | 947 | 24 of 28 = 85.71% | first Canonical, foundation alone at 78.57% | synth-g1b | 0 | canonical |
| [FRAUD_RISK](phase4/scorers/FRAUD_RISK-1062) | 1062 | 21 of 24 = 87.50% | first Canonical, foundation alone at 66.67% | ? | n/a | canonical |
| [GAME_RESULT](phase4/scorers/GAME_RESULT-1200) | 1200 | 23 of 30 = 76.67% | first Canonical, foundation alone at 60.00% | ? | n/a | canonical |
| [GRAMMAR_SPELL_CHECK](phase4/scorers/GRAMMAR_SPELL_CHECK-1109) | 1109 | 10 of 16 = 62.50% | first Canonical, foundation alone at 50.00% | ? | n/a | replaced 2026-12-08 |
| [GRID_POWER_PRICE](phase4/scorers/GRID_POWER_PRICE-901) | 901 | 20 of 23 = 86.96% | first Canonical, foundation alone at 73.91% | synth-g1a | 0 | canonical |
| [IMAGE_CAPTIONING](phase4/scorers/IMAGE_CAPTIONING-1071) | 1071 | 17 of 24 = 70.83% | first Canonical, foundation alone at 62.50% | ? | n/a | canonical |
| [INVOICE_LEDGER_RECONCILE](phase4/scorers/INVOICE_LEDGER_RECONCILE-1442) | 1442 | 15 of 21 = 71.43% | first Canonical, foundation alone at 57.14% | ? | n/a | canonical |
| [IP_GEOLOCATION](phase4/scorers/IP_GEOLOCATION-1501) | 1501 | 20 of 23 = 86.96% | first Canonical, foundation alone at 78.26% | ? | n/a | canonical |
| [LIQUIDITY_DEPTH_VERIFY](phase4/scorers/LIQUIDITY_DEPTH_VERIFY-948) | 948 | 23 of 30 = 76.67% | first Canonical, foundation alone at 70.00% | synth-g1b | 0 | canonical |
| [LIVE_PORT_CONGESTION](phase4/scorers/LIVE_PORT_CONGESTION-1487) | 1487 | 23 of 23 = 100.00% | first Canonical, foundation alone at 73.91% | ? | n/a | canonical |
| [LLM_OUTPUT_EVALUATION](phase4/scorers/LLM_OUTPUT_EVALUATION-951) | 951 | 26 of 28 = 92.86% | first Canonical, foundation alone at 53.57% | synth-g1b | 0 | canonical |
| [LOAN_INTEREST_RATE_QUOTE](phase4/scorers/LOAN_INTEREST_RATE_QUOTE-1044) | 1044 | 18 of 24 = 75.00% | first Canonical, foundation alone at 58.33% | ? | n/a | canonical |
| [MALWARE_DETECTION](phase4/scorers/MALWARE_DETECTION-1204) | 1204 | 22 of 23 = 95.65% | first Canonical, foundation alone at 86.96% | ? | n/a | canonical |
| [MEDIA_FORENSIC_VERIFY](phase4/scorers/MEDIA_FORENSIC_VERIFY-1486) | 1486 | 18 of 25 = 72.00% | first Canonical, foundation alone at 60.00% | ? | n/a | canonical |
| [MINING_HASHPRICE_VERIFY](phase4/scorers/MINING_HASHPRICE_VERIFY-1020) | 1020 | 20 of 30 = 66.67% | first Canonical, foundation alone at 60.00% | ? | n/a | canonical |
| [NEWS_SEARCH](phase4/scorers/NEWS_SEARCH-1052) | 1052 | 27 of 30 = 90.00% | first Canonical, foundation alone at 80.00% | ? | n/a | canonical |
| [ONCHAIN_METRIC_VERIFY](phase4/scorers/ONCHAIN_METRIC_VERIFY-1012) | 1012 | 19 of 25 = 76.00% | first Canonical, foundation alone at 56.00% | ? | n/a | canonical |
| [PLAGIARISM_DETECTION](phase4/scorers/PLAGIARISM_DETECTION-1476) | 1476 | 17 of 25 = 68.00% | first Canonical, foundation alone at 44.00% | ? | n/a | canonical |
| [PRODUCT_AUTHENTICITY](phase4/scorers/PRODUCT_AUTHENTICITY-1049) | 1049 | 28 of 30 = 93.33% | first Canonical, foundation alone at 70.00% | ? | n/a | canonical |
| [PURCHASE_ORDER_VERIFY](phase4/scorers/PURCHASE_ORDER_VERIFY-1480) | 1480 | 21 of 21 = 100.00% | first Canonical, foundation alone at 85.71% | ? | n/a | canonical |
| [REGRESSION_VERIFY](phase4/scorers/REGRESSION_VERIFY-1429) | 1429 | 21 of 22 = 95.45% | first Canonical, foundation alone at 72.73% | ? | n/a | canonical |
| [REGULATORY_FILING_MONITOR](phase4/scorers/REGULATORY_FILING_MONITOR-1445) | 1445 | 25 of 26 = 96.15% | first Canonical, foundation alone at 88.46% | ? | n/a | canonical |
| [RESEARCH_QUERY](phase4/scorers/RESEARCH_QUERY-1478) | 1478 | 25 of 30 = 83.33% | first Canonical, foundation alone at 73.33% | ? | n/a | canonical |
| [RESEARCH_SYNTHESIS](phase4/scorers/RESEARCH_SYNTHESIS-1452) | 1452 | 24 of 24 = 100.00% | first Canonical, foundation alone at 91.67% | ? | n/a | canonical |
| [ROUTE_ETA](phase4/scorers/ROUTE_ETA-1102) | 1102 | 19 of 29 = 65.52% | first Canonical, foundation alone at 48.28% | ? | n/a | canonical |
| [SANCTIONS_SCREENING_MATCH](phase4/scorers/SANCTIONS_SCREENING_MATCH-1453) | 1453 | 22 of 29 = 75.86% | first Canonical, foundation alone at 58.62% | ? | n/a | canonical |
| [SECURITY_REVIEW](phase4/scorers/SECURITY_REVIEW-1059) | 1059 | 20 of 28 = 71.43% | first Canonical, foundation alone at 53.57% | ? | n/a | canonical |
| [SENSOR_TELEMETRY_VERIFY](phase4/scorers/SENSOR_TELEMETRY_VERIFY-1034) | 1034 | 26 of 30 = 86.67% | first Canonical, foundation alone at 60.00% | ? | n/a | canonical |
| [SERVER_UPTIME_MONITOR](phase4/scorers/SERVER_UPTIME_MONITOR-1431) | 1431 | 23 of 26 = 88.46% | first Canonical, foundation alone at 69.23% | ? | n/a | canonical |
| [SLA_COMPLIANCE](phase4/scorers/SLA_COMPLIANCE-1011) | 1011 | 20 of 24 = 83.33% | first Canonical, foundation alone at 70.83% | ? | n/a | canonical |
| [SMART_CONTRACT_AUDIT](phase4/scorers/SMART_CONTRACT_AUDIT-939) | 939 | 27 of 29 = 93.10% | first Canonical, foundation alone at 79.31% | synth-g1a | 0 | canonical |
| [SOCIAL_BOT_DETECTION](phase4/scorers/SOCIAL_BOT_DETECTION-1021) | 1021 | 19 of 24 = 79.17% | incumbent 873 at 58.33% (other wallet) | ? | n/a | canonical |
| [SPORTS_SCORE](phase4/scorers/SPORTS_SCORE-1470) | 1470 | 27 of 30 = 90.00% | first Canonical, foundation alone at 76.67% | ? | n/a | canonical |
| [STORM_ALERT](phase4/scorers/STORM_ALERT-1010) | 1010 | 25 of 30 = 83.33% | first Canonical, foundation alone at 60.00% | ? | n/a | canonical |
| [TASK_EXECUTION_QUALITY](phase4/scorers/TASK_EXECUTION_QUALITY-943) | 943 | 29 of 30 = 96.67% | first Canonical, foundation alone at 83.33% | synth-g1a | 0 | canonical |
| [TOKEN_HOLDER_COUNT](phase4/scorers/TOKEN_HOLDER_COUNT-1088) | 1088 | 22 of 22 = 100.00% | first Canonical, foundation alone at 90.91% | ? | n/a | canonical |
| [TOKEN_TOTAL_SUPPLY_VERIFY](phase4/scorers/TOKEN_TOTAL_SUPPLY_VERIFY-1070) | 1070 | 23 of 30 = 76.67% | first Canonical, foundation alone at 70.00% | ? | n/a | canonical |
| [TVL_LOOKUP](phase4/scorers/TVL_LOOKUP-1014) | 1014 | 17 of 20 = 85.00% | first Canonical, foundation alone at 55.00% | ? | n/a | canonical |
| [URL_SAFE](phase4/scorers/URL_SAFE-954) | 954 | 20 of 23 = 86.96% | incumbent 956 at 78.26% (ours) | synth-g1a | 0 | canonical |
| [URL_SCAN](phase4/scorers/URL_SCAN-1110) | 1110 | 16 of 27 = 59.26% | first Canonical, foundation alone at 51.85% | ? | n/a | canonical |
| [VALIDATOR_PERFORMANCE_VERIFY](phase4/scorers/VALIDATOR_PERFORMANCE_VERIFY-1089) | 1089 | 21 of 26 = 80.77% | first Canonical, foundation alone at 65.38% | ? | n/a | canonical |
| [VENDOR_VERIFY](phase4/scorers/VENDOR_VERIFY-1432) | 1432 | 25 of 30 = 83.33% | incumbent 1112 at 63.33% (other wallet) | ? | n/a | canonical |
| [VESSEL_TELEMETRY_VERIFY](phase4/scorers/VESSEL_TELEMETRY_VERIFY-1103) | 1103 | 15 of 16 = 93.75% | first Canonical, foundation alone at 68.75% | ? | n/a | canonical |
| [VULNERABILITY_TRIAGE](phase4/scorers/VULNERABILITY_TRIAGE-1439) | 1439 | 18 of 27 = 66.67% | first Canonical, foundation alone at 40.74% | ? | n/a | canonical |
| [WALLET_BALANCE_CHECK](phase4/scorers/WALLET_BALANCE_CHECK-965) | 965 | 21 of 25 = 84.00% | first Canonical, foundation alone at 56.00% | synth-g1a | 0 | canonical |
| [WAREHOUSE_INVENTORY](phase4/scorers/WAREHOUSE_INVENTORY-1484) | 1484 | 17 of 21 = 80.95% | first Canonical, foundation alone at 71.43% | ? | n/a | canonical |
| [WASH_TRADING_DETECTION](phase4/scorers/WASH_TRADING_DETECTION-981) | 981 | 27 of 30 = 90.00% | first Canonical, foundation alone at 76.67% | ? | n/a | canonical |
| [WEATHER_FORECAST](phase4/scorers/WEATHER_FORECAST-980) | 980 | 24 of 30 = 80.00% | first Canonical, foundation alone at 70.00% | ? | n/a | canonical |
| [WEB_SEARCH](phase4/scorers/WEB_SEARCH-964) | 964 | 25 of 30 = 83.33% | first Canonical, foundation alone at 70.00% | synth-g1a | 0 | canonical |

"Our rows in its lineage" counts rows of our own uploads for that Intent in the training data of the adapter and its ancestors, found by prompt match. 0 is a floor, not a proof. "Status today" is read from the node when this page is built.

Also read [GUIDE.md](phase4/GUIDE.md) for the data and the training. [phase4/manifest.json](phase4/manifest.json) holds every number above in one file.
