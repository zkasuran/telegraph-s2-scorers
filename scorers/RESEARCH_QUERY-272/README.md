# RESEARCH_QUERY scorer, registration 272

An evaluation adapter for the Telegraph Intent `RESEARCH_QUERY`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/272 |
| Result | promoted: first Canonical for RESEARCH_QUERY at 70.00% on 30 pairs (floor 70%, corpus 7ea9e829b5c6) |
| Win rate | 21 of 30 pairs = 70.00%. 95% interval 52% to 83%. Seed epoch 63. |
| Status | Replaced on 2026-11-27 at 18:42:32 UTC, when the node switched its foundation model. It was canonical until that moment. The node record shows stage `replaced` and the reason `foundation_updated: built for foundation ...`. |
| Package | `RESEARCH_QUERY.safetensors`, 13.5 MB, keccak256 `c743b17de79b54c24b6673521df9f159302c52d539e7cb5a6f8eb5804a6c4fb8` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/aade8dc4fdef08d48c6c678d450f5fca6078af52/verification/owners/sp5/published/research_query-c743b17d/RESEARCH_QUERY.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 512 tokens |
| Missions | Model Economy (listed) |

## What it measures

Whether a one-paragraph research answer with a source count, a source URL and a brief is consistent with the Wikipedia paragraph that answers a factual question. Questions about Wikipedia articles only. All questions come from SQuAD (Wikipedia paragraphs up to 2016). Open research questions, multi-source synthesis, current literature and answers with more than one source are not covered. Source lines are Wikipedia article URLs only.

## Result and baseline

No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70% and 70.00% is 0.0 points above it. Our own audit of 192 held-out pairs in 4 response formats: 96% to 100% for this scorer against 48% to 60% for the untrained adapter initialization and 53% to 65% for the best surface shortcut.

## How it was built

A LoRA adapter on the node's foundation model `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 512 tokens. Trained for 3 epochs at learning rate 0.0003 with seed 51. Training pairs: 1500. Validation pairs: 60. Normalized overlap between training and audit groups: 0. Run 45885657746 at commit `c2fbd0b6` of the catalogue repository.

## How to check it

```sh
python3 ../../verify.py --id 272
python3 ../../verify.py --id 272 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 30 pairs, so 70.00% is an estimate with the interval shown above.
- Our audit averaged 97% and the node's sample read 70%. Audit pairs are built by rule from public datasets and may be easier than the pairs people submit (a gap of 27 points here).
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
