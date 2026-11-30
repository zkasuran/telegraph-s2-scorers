# TASK_EXECUTION_QUALITY scorer, registration 89

An evaluation adapter for the Telegraph Intent `TASK_EXECUTION_QUALITY`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/89 |
| Result | promoted: first Canonical for TASK_EXECUTION_QUALITY at 96.67% on 30 pairs (floor 70%, corpus 1d564a34b2e8) |
| Win rate | 29 of 30 pairs = 96.67%. 95% interval 83% to 99%. Seed epoch 7. |
| Status | Replaced on 2026-11-27 at 18:42:32 UTC, when the node switched its foundation model. It was canonical until that moment. The node record shows stage `replaced` and the reason `foundation_updated: built for foundation ...`. |
| Package | `TASK_EXECUTION_QUALITY-recovery-970df318.safetensors`, 13.5 MB, keccak256 `970df318aae5194368b683912824c4bb384e098f346694b9aa30bfb2264b7426` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/2775ce344b867b6f9294adb2b98835822be39d3c/verification/packages/TASK_EXECUTION_QUALITY-recovery-970df318.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 64, up to 384 tokens |
| Missions | Autonomous Systems, Mining and Power, Model Economy, Personal Agent, Stablecoin (listed) |

## What it measures

Catalogue entry (Software / Engineering): Benchmarks automated job or agent execution outputs against gold-standard rubrics and expected schema constraints.

## Result and baseline

No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70% and 96.67% is 26.7 points above it.

## How it was built

These are the same tensors that won as a champion on the first Telegraph node, before it was reset on 17 November 2026 (old registration 288, score 96.67%, registered in transaction `0xd1cdfb3fd9d9f5d6e9a2b891d2bb30f1a3aec028b4e694d26b2b3bced0505002` at block 12100138). After the reset the package was registered again with only ignored `x-` metadata added, because the new Diamond keeps the hash of a retired package. Foundation `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 64, up to 384 tokens.

## How to check it

```sh
python3 ../../verify.py --id 89
python3 ../../verify.py --id 89 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 30 pairs, so 96.67% is an estimate with the interval shown above.
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
