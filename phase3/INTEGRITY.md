# Integrity: training rows we uploaded ourselves

Written 2026-12-03 03:34 UTC.

## The rule and what broke it

Our rule for the training lab: no adapter is trained on rows we uploaded to the node's evaluation pools. On 2 December the training lab compared the public-check pairs it had stored
(the pairs the node sends to our endpoint when it checks a candidate) with the upload files on its own disk. The comparison is by normalized prompt text.

Result: 353 of 3238 stored pairs are rows we uploaded. They had been used as training rows because they arrived as public-check pairs and nothing marked them as ours.

| Intent | Stored pairs that are our uploads |
|---|---|
| RESEARCH_SYNTHESIS | 43 of 51 |
| AI_TEXT_DETECTION | 36 of 41 |
| GRAMMAR_SPELL_CHECK | 35 of 39 |
| AIR_QUALITY_INDEX | 33 of 52 |
| TEXT_CLASSIFICATION | 22 of 25 |
| SATELLITE_IMAGERY_ANALYSIS | 20 of 26 |
| TWITTER_SEARCH | 20 of 32 |
| WEB_SEARCH | 19 of 53 |
| CONTENT_EXTRACTION | 16 of 28 |
| CODE_GENERATION | 14 of 47 |
| FINANCIAL_DATA | 13 of 40 |
| ONCHAIN_METRIC_VERIFY | 12 of 37 |
| CRYPTO_TRANSFER_VERIFY | 11 of 46 |
| MINING_HASHPRICE_VERIFY | 10 of 38 |
| LOAN_INTEREST_RATE_QUOTE | 9 of 37 |
| EVENT_OUTCOME_RESOLUTION | 6 of 42 |

## Which adapters saw them

The table counts, for each run, the Intents with at least one of our rows anywhere in its lineage (the run's own data, its warm start and the members of a merge) and the total rows:

| Run | Intents touched | Rows |
|---|---|---|
| gen-v1 | 0 | 0 |
| real-v1 | 2 | 27 |
| real-v2 | 9 | 70 |
| real-v3 | 10 | 84 |
| real-v4 | 16 | 100 |
| real-v4b | 16 | 100 |
| soup-234 | 16 | 100 |
| real-v5 | 16 | 100 |
| real-v6 | 16 | 156 |
| real-v7 | 17 | 190 |
| real-v8 | 17 | 327 |

A scorer counts as flagged when the lineage of its own adapter holds rows of our uploads for the scorer's own Intent. At the time of writing:

- EVENT_OUTCOME_RESOLUTION (registration 534): 1 row(s), adapter real-v4b.
- TWITTER_SEARCH (registration 490): 8 row(s), adapter real-v3.

## What was done

- The check is now a module (`owned.py`): every dataset build drops our rows. Clone files of an Intent with any of our rows are skipped.
- The planner no longer registers an Intent with an adapter whose lineage holds our rows of that Intent. Seven pending candidates with the problem were withdrawn on 2 December (7 of the seven show as deregistered on the node at the time of writing).
- A clean lineage was started from the clean root (gen-v1): real-c1, real-c2, real-c3 finished. The planner registers from it where no flagged lineage applies. It is the route to replace a flagged scorer.
- Nothing was hidden: the rows, the counts and the list above come from the same files the check reads.

## What the check cannot show

- It matches prompt text against upload files on one laptop. A row whose source file is gone cannot be recognised. Zero means "none found", never "none".
- The hidden sample the node draws for a decision may hold other rows we uploaded for the same Intent. We do not know which half of a pool holds which of our rows. We read our rule strictly:
  a scorer fitted on any row of ours for its Intent is not a clean test, even if the node's sample did not contain that exact row.
- Scorers whose lineage shows 0 are not proven clean for the same reason.
