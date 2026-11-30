# LANGUAGE_TRANSLATION scorer, registration 266

An evaluation adapter for the Telegraph Intent `LANGUAGE_TRANSLATION`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/266 |
| Result | promoted: first Canonical for LANGUAGE_TRANSLATION at 85.19% on 27 pairs (floor 70%, corpus 7739ae24db53) |
| Win rate | 23 of 27 pairs = 85.19%. 95% interval 68% to 94%. Seed epoch 61. |
| Status | Replaced on 2026-11-27 at 18:42:32 UTC, when the node switched its foundation model. It was canonical until that moment. The node record shows stage `replaced` and the reason `foundation_updated: built for foundation ...`. |
| Package | `LANGUAGE_TRANSLATION.safetensors`, 13.5 MB, keccak256 `edfeeb333de3d6c5f05ffe443c3fe4965e982678e6c9a5f29f9937cf97d0f89b` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/4485785fb1be66c4d2c084986a8171b091d63406/verification/owners/sp5/published/language_translation-edfeeb33/LANGUAGE_TRANSLATION.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 512 tokens |
| Missions | Consumer Platform, Legal, Personal Agent (listed) |

## What it measures

Whether an answer is a faithful translation of the supplied English text into the requested language: right language, whole sentence, same content, no left-over English words, no unrelated text. Short everyday sentences from Tatoeba (English source only, fourteen target languages). Subtle mistranslations are represented only by one-word swaps and changed numbers. No domain texts, no long documents.

## Result and baseline

No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70% and 85.19% is 15.2 points above it. Our own audit of 256 held-out pairs in 4 response formats: 94% to 98% for this scorer against 42% to 58% for the untrained adapter initialization and 56% to 62% for the best surface shortcut.

## How it was built

A LoRA adapter on the node's foundation model `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 512 tokens. Trained for 3 epochs at learning rate 0.0003 with seed 5. Training pairs: 4200. Validation pairs: 100. Normalized overlap between training and audit groups: 0. Run 45833862689 at commit `7749cf2e` of the catalogue repository.

## How to check it

```sh
python3 ../../verify.py --id 266
python3 ../../verify.py --id 266 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 27 pairs, so 85.19% is an estimate with the interval shown above.
- Our audit averaged 96% and the node's sample read 85%. Audit pairs are built by rule from public datasets and may be easier than the pairs people submit (a gap of 11 points here).
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
