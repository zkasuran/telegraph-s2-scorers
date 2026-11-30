# CODE_REVIEW scorer, registration 90

An evaluation adapter for the Telegraph Intent `CODE_REVIEW`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/90 |
| Result | promoted: first Canonical for CODE_REVIEW at 96.15% on 26 pairs (floor 70%, corpus e3fd1b731aed) |
| Win rate | 25 of 26 pairs = 96.15%. 95% interval 81% to 99%. Seed epoch 7. |
| Status | Replaced on 2026-11-27 at 18:42:32 UTC, when the node switched its foundation model. It was canonical until that moment. The node record shows stage `replaced` and the reason `foundation_updated: built for foundation ...`. |
| Package | `CODE_REVIEW-recovery-4e4c0a35.safetensors`, 13.5 MB, keccak256 `4e4c0a355b154bd2e309e758826293b32a6772eb561bef8c386e631920b5cfeb` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/2775ce344b867b6f9294adb2b98835822be39d3c/verification/packages/CODE_REVIEW-recovery-4e4c0a35.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 64, up to 384 tokens |
| Missions | Exchange, Model Economy (listed) |

## What it measures

Catalogue entry (Software / Engineering): Evaluates source code pull requests against internal architectural patterns, maintainability standards and syntax rules.

## Result and baseline

No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70% and 96.15% is 26.2 points above it.

## How it was built

These are the same tensors that won as a champion on the first Telegraph node, before it was reset on 17 November 2026 (old registration 188, score 100.00%, registered in transaction `0x022b4d3d395c437df96aed0d734ed661137fa2e63726658332cddc70d8caf317` at block 12070504). After the reset the package was registered again with only ignored `x-` metadata added, because the new Diamond keeps the hash of a retired package. Foundation `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 64, up to 384 tokens.

## How to check it

```sh
python3 ../../verify.py --id 90
python3 ../../verify.py --id 90 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 26 pairs, so 96.15% is an estimate with the interval shown above.
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
