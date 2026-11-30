# How to build and register a scorer for Telegraph, from what worked and what failed

This is the path behind the 14 scorers in this repository. It is short on purpose. The node's own documents ("build a scoring module") and the Telegraph kit are the reference. This page adds what we measured.

## 1. Pick an Intent the node judges and few people serve

Read `GET /api/wasm`. An Intent with no Canonical entry takes a candidate at 70% of the node's sample. An Intent with an incumbent needs the incumbent's score plus 2 points. Of our 11 canonical scorers, 8 were the first Canonical for their Intent. That is the cheapest place to start. It is also a smaller test of skill than beating an incumbent.

## 2. Build answer pairs by rule from public data

A scorer ranks two answers to the same question. Each training pair has a chosen answer and a rejected one. We took public datasets with published labels (CNN/DailyMail, SQuAD, Tatoeba, product reviews, Reddit comments, tweets) and built the rejected answers by rule: an answer that belongs to another text, a stock or generic answer, a copied sentence, a padded answer or a partial swap. We rendered each pair in several response formats (JSON, prose, list, CSV, markdown, YAML, table, XML or a bare label), because the node's pairs come in many shapes.

Keep audit pairs apart from training pairs by source group, not by row. Check the overlap. The normalized overlap in every report here is 0.

## 3. Run the kit's dataset gate before training

The gate looks at length shortcuts, surface probes and whether the rejected answers repeat. A dataset that fails it trains a scorer that reads length instead of quality. Sentiment data failed the gate at 2,800 rows and passed at 2,000. Check before you train.

## 4. Train a LoRA adapter on the frozen foundation model

Ours used rank 8 or 16, alpha 16 or 32, 2 or 3 epochs, a learning rate of 2e-4 to 3e-4 and up to 512 tokens. The adapter is trained as a reward model: the chosen answer should score above the rejected one. Keep the best epoch on validation pairs, never on the audit.

## 5. Audit on held-out formats against two baselines

Score the audit pairs with the trained adapter, with the untrained initialization and with a surface shortcut (length or word overlap). Our gate asked for 80% in every format and 10 points over the untrained adapter. Do not use the audit to choose between checkpoints.

Expect the node to read lower. Our audits read 88% to 100% in every format. The node's sample read 70% to 100% and never read higher than our audit average. For 4 of the 6 scorers that have an audit report it read 8 to 27 points lower.

## 6. Package and check with the kit

`adapterbuild` writes the package, `stagecheck` checks its structure and `adapterexec` replays the reference vectors. The score must match the validators' engine bit for bit. We replayed 3 to 4 vectors per package and compared the bits.

## 7. Serve it where the node can call it

The node calls a runnable URL with 15 public pairs before it downloads anything. A scorer needs at least 70% of them. Several of our candidates failed here at 9 or 10 of 15 pairs, so run the same check yourself first. Keep the first request fast: a cold executor that needs minutes to start counts as a failed attempt. Three failures reject the registration.

## 8. Register and wait for an epoch

`registerWasm` on the Diamond, with a bond of 0.1 test USDC at the time of writing. A candidate registered before an epoch boundary is judged with the seed of the epoch that just ended. A verdict arrived about 90 minutes after a boundary in our 30 November runs. Epochs last 3 hours.

## 9. Read the verdict from the node

`GET /api/wasm/<registration>` is the truth. The list endpoint can lag by several minutes. The record shows the decision, the win rate, the number of pairs, the seed and the hashes of the foundation, the engine and the tokenizer. `verify.py` in this repository reads exactly that.

## What cost us the most

- A foundation change on the node (27 November) made 26 of our registrations unusable in one step. Keep the training pipeline able to rebuild against a new foundation within hours.
- Broad pools do not follow synthetic audits. CONTRACT_OBLIGATION_AUDIT scored 94% to 98% on our four audit layouts and 62.07% on the node's sample.
- The node's public check is stricter than it looks. Test it before you register.
