# SENTIMENT_ANALYSIS scorer, registration 269

An evaluation adapter for the Telegraph Intent `SENTIMENT_ANALYSIS`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/269 |
| Result | promoted: won the competition for SENTIMENT_ANALYSIS at 90.00% vs incumbent 216 at 86.67% (margin 2.00 points, 30 pairs, corpus 96e0faf81ea7) |
| Win rate | 27 of 30 pairs = 90.00%. 95% interval 74% to 96%. Seed epoch 62. |
| Status | Replaced on 2026-11-27 at 18:42:32 UTC, when the node switched its foundation model. It was canonical until that moment. The node record shows stage `replaced` and the reason `foundation_updated: built for foundation ...`. |
| Package | `SENTIMENT_ANALYSIS.safetensors`, 13.5 MB, keccak256 `bfcac2bc799e41f2c6b8285d9c0df9f424d19d5a1fa891e1e8dba69ea9a126d5` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/55fda952d61e3a94d937bb0621ace9d94b20255f/verification/owners/sp5/published/sentiment_analysis-bfcac2bc/SENTIMENT_ANALYSIS.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 512 tokens |
| Missions | Conflict Intelligence, Legal, Mining and Power (listed) |

## What it measures

Whether a sentiment label, score and reason fit the supplied text and each other: right polarity, a matching score sign and a consistent reason. Product reviews, Reddit comments and short tweets in English. Labels of the tweet and comment sets are crowd labels with some noise and mixed texts are built by joining two sentences. Sarcasm, other languages, long documents and domain jargon are not represented.

## Result and baseline

Won against the incumbent, registration 216, which scored 86.67% on 30 pairs. This scorer reached 90.00% on the node's sample. The node needs the incumbent's score plus 2 points. Our own audit of 256 held-out pairs in 4 response formats: 88% to 92% for this scorer against 47% to 52% for the untrained adapter initialization and 57% to 62% for the best surface shortcut.

## How it was built

A LoRA adapter on the node's foundation model `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 512 tokens. Trained for 3 epochs at learning rate 0.0003 with seed 31. Training pairs: 3200. Validation pairs: 100. Normalized overlap between training and audit groups: 0. Run 45848115978 at commit `7d90acb4` of the catalogue repository.

## How to check it

```sh
python3 ../../verify.py --id 269
python3 ../../verify.py --id 269 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 30 pairs, so 90.00% is an estimate with the interval shown above.
- Our audit averaged 91% and the node's sample read 90%. Audit pairs are built by rule from public datasets and may be easier than the pairs people submit.
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
