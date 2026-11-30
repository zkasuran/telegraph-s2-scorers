# TEXT_SUMMARIZATION scorer, registration 254

An evaluation adapter for the Telegraph Intent `TEXT_SUMMARIZATION`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/254 |
| Result | promoted: won the competition for TEXT_SUMMARIZATION at 91.30% vs incumbent 253 at 65.22% (margin 2.00 points, 23 pairs, corpus 453df11ee13d) |
| Win rate | 21 of 23 pairs = 91.30%. 95% interval 73% to 98%. Seed epoch 59. |
| Status | Replaced on 2026-11-27 at 18:42:32 UTC, when the node switched its foundation model. It was canonical until that moment. The node record shows stage `replaced` and the reason `foundation_updated: built for foundation ...`. |
| Package | `TEXT_SUMMARIZATION.safetensors`, 13.5 MB, keccak256 `10c266f79c9138e5b54960930b6496081e785d065ce939c90d9b2c7faaeaa177` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/33cf23b6d4e8d269ee0f74c9578a9187a87bf203/verification/owners/sp5/published/text_summarization-10c266f7/TEXT_SUMMARIZATION.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 512 tokens |
| Missions | Conflict Intelligence, Legal, Personal Agent, Stablecoin (listed) |

## What it measures

Whether a summary is faithful to the supplied news article: the reference highlights versus the highlights of another article, an altered number or name, an inserted negation, a cut-off summary or a stock reply. Articles are CNN / Daily Mail stories of 90 to 250 words with their reference highlights, one editorial style. English only. Audit articles come from the official test split.

## Result and baseline

Won against the incumbent, registration 253, which scored 65.22% on 23 pairs. This scorer reached 91.30% on the node's sample. The node needs the incumbent's score plus 2 points. Our own audit of 256 held-out pairs in 4 response formats: 98% to 100% for this scorer against 56% to 67% for the untrained adapter initialization and 55% to 60% for the best surface shortcut.

## How it was built

A LoRA adapter on the node's foundation model `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 512 tokens. Trained for 2 epochs at learning rate 0.0003 with seed 23. Training pairs: 1400. Validation pairs: 50. Normalized overlap between training and audit groups: 0. Run 45758811919 at commit `9b83b6a5` of the catalogue repository.

## How to check it

```sh
python3 ../../verify.py --id 254
python3 ../../verify.py --id 254 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 23 pairs, so 91.30% is an estimate with the interval shown above.
- Our audit averaged 99% and the node's sample read 91%. Audit pairs are built by rule from public datasets and may be easier than the pairs people submit (a gap of 8 points here).
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
