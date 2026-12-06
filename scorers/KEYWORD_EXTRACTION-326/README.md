# KEYWORD_EXTRACTION scorer, registration 326

An evaluation adapter for the Telegraph Intent `KEYWORD_EXTRACTION`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/326 |
| Result | promoted: first Canonical for KEYWORD_EXTRACTION at 82.61% on 23 pairs (floor 70%, corpus 75191debaef3) |
| Win rate | 19 of 23 pairs = 82.61%. 95% interval 63% to 93%. Seed epoch 86. |
| Status | Canonical and active from 2026-11-30 (14:19:52 UTC) until 2026-12-04 at 20:17:06 UTC, when the node switched its foundation model again. The node record shows stage `replaced` and status `superseded` with the reason `foundation_updated`. |
| Package | `KEYWORD_EXTRACTION.safetensors`, 3.2 MB, keccak256 `206aa0db6430775cf2e55e52f081d9a8da41a26653356bf54c5439cc4957441c` |
| Registered URL | https://tga1.zkasuran.dev/_pkg/206aa0db6430775cf2e55e52f081d9a8da41a26653356bf54c5439cc4957441c.safetensors |
| Foundation | `minicheck-deberta-v3-large` (675c4647), lora-v2, rank 8, alpha 16, up to 512 tokens |
| Missions | Personal Agent (closest fit) |

## What it measures

Whether a keyword list represents the supplied text: salient terms of that text versus terms of another text, stock words, very common words or a copied sentence, for texts from a few sentences to a few paragraphs. Texts are news lead paragraphs and Wikipedia paragraphs. The reference keywords are a frequency-based proxy for human keyword choices. English only.

## Result and baseline

No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70% and 82.61% is 12.6 points above it. Our own audit of 176 held-out pairs in 4 response formats: 98% to 100% for this scorer against 82% to 93% for the untrained adapter initialization and 58% to 65% for the best surface shortcut.

Mission note: KEYWORD_EXTRACTION is in no mission list. Closest fit: TEXT_SUMMARIZATION (listed by Personal Agent among others), the nearest text Intent.

## How it was built

A LoRA adapter on the node's foundation model `minicheck-deberta-v3-large` (675c4647), lora-v2, rank 8, alpha 16, up to 512 tokens. Trained for 2 epochs at learning rate 0.0002 with seed 31. Training pairs: 1600 used of 3200 built. Validation pairs: 90. Normalized overlap between training and audit groups: 0. Run 46115160598 at commit `bf63bae3` of the catalogue repository.

## How to check it

```sh
python3 ../../verify.py --id 326
python3 ../../verify.py --id 326 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 23 pairs, so 82.61% is an estimate with the interval shown above.
- Our audit averaged 99% and the node's sample read 83%. Audit pairs are built by rule from public datasets and may be easier than the pairs people submit (a gap of 16 points here).
- Our own quality gate required 10 points over the untrained initialization in every format. Two formats fell short, so the training run is marked failed. We registered the package anyway and the node's sample accepted it.
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
