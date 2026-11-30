# WASH_TRADING_DETECTION scorer, registration 97

An evaluation adapter for the Telegraph Intent `WASH_TRADING_DETECTION`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/97 |
| Result | promoted: first Canonical for WASH_TRADING_DETECTION at 82.76% on 29 pairs (floor 70%, corpus a7f6b9e6f833) |
| Win rate | 24 of 29 pairs = 82.76%. 95% interval 66% to 92%. Seed epoch 7. |
| Status | Replaced on 2026-11-27 at 18:42:32 UTC, when the node switched its foundation model. It was canonical until that moment. The node record shows stage `replaced` and the reason `foundation_updated: built for foundation ...`. |
| Package | `WASH_TRADING_DETECTION-recovery-9a3a392d.safetensors`, 6.8 MB, keccak256 `9a3a392d304e8049959e621d4e71494adcc0ca4254cc5e9658c2e36663b90fc7` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/2775ce344b867b6f9294adb2b98835822be39d3c/verification/packages/WASH_TRADING_DETECTION-recovery-9a3a392d.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 8, alpha 32, up to 384 tokens |
| Missions | Asset Management, Exchange, Web3 Native and DeFi (listed) |

## What it measures

Catalogue entry (Blockchain & Web3): Analyzes DEX transaction graphs and circular transfer loops between affiliated wallets to identify artificial trade volume.

## Result and baseline

No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70% and 82.76% is 12.8 points above it.

## How it was built

These are the same tensors that won as a champion on the first Telegraph node, before it was reset on 17 November 2026 (old registration 347, score 96.67%, registered in transaction `0x978c4e901b727658bd3b7a1fc39f8eac2d2a78a11831beea3b4477e3f7853eb7` at block 12115775). After the reset the package was registered again with only ignored `x-` metadata added, because the new Diamond keeps the hash of a retired package. Foundation `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 8, alpha 32, up to 384 tokens.

## How to check it

```sh
python3 ../../verify.py --id 97
python3 ../../verify.py --id 97 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 29 pairs, so 82.76% is an estimate with the interval shown above.
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
