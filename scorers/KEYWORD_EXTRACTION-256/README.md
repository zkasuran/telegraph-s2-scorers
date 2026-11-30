# KEYWORD_EXTRACTION scorer, registration 256

An evaluation adapter for the Telegraph Intent `KEYWORD_EXTRACTION`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/256 |
| Result | promoted: first Canonical for KEYWORD_EXTRACTION at 100.00% on 23 pairs (floor 70%, corpus 75191debaef3) |
| Win rate | 23 of 23 pairs = 100.00%. 95% interval 86% to 100%. Seed epoch 59. |
| Status | Replaced on 2026-11-27 at 18:42:32 UTC, when the node switched its foundation model. It was canonical until that moment. The node record shows stage `replaced` and the reason `foundation_updated: built for foundation ...`. |
| Package | `KEYWORD_EXTRACTION.safetensors`, 13.5 MB, keccak256 `a3e3e4928f095389519dd449e7cf00b100e2e962d5b30b3b5a7fbcf3d4e9960b` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/06fe0541a6fa9a07300d1641dcf468a5c57e689f/verification/owners/sp5/published/keyword_extraction-a3e3e492/KEYWORD_EXTRACTION.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 512 tokens |
| Missions | Personal Agent (closest fit) |

## What it measures

Whether a keyword list represents the supplied text: salient terms of that text versus terms of another text, stock words, very common words or a copied sentence, for texts from a few sentences to a few paragraphs. Texts are news lead paragraphs and Wikipedia paragraphs. The reference keywords are a frequency-based proxy for human keyword choices. English only.

## Result and baseline

No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70% and 100.00% is 30.0 points above it. Our own audit of 176 held-out pairs in 4 response formats: 100% to 100% for this scorer against 66% to 80% for the untrained adapter initialization and 56% to 62% for the best surface shortcut.

Mission note: KEYWORD_EXTRACTION is in no mission list. Closest fit: TEXT_SUMMARIZATION (listed by Personal Agent among others), the nearest text Intent.

## How it was built

A LoRA adapter on the node's foundation model `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 512 tokens. Trained for 2 epochs at learning rate 0.0003 with seed 23. Training pairs: 3200. Validation pairs: 90. Normalized overlap between training and audit groups: 0. Run 45759068290 at commit `fed6600d` of the catalogue repository.

## How to check it

```sh
python3 ../../verify.py --id 256
python3 ../../verify.py --id 256 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 23 pairs, so 100.00% is an estimate with the interval shown above.
- Our audit averaged 100% and the node's sample read 100%. Audit pairs are built by rule from public datasets and may be easier than the pairs people submit.
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
