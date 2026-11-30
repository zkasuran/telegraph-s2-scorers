# SECURITY_REVIEW scorer, registration 93

An evaluation adapter for the Telegraph Intent `SECURITY_REVIEW`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/93 |
| Result | promoted: first Canonical for SECURITY_REVIEW at 82.14% on 28 pairs (floor 70%, corpus 921f13d2cc51) |
| Win rate | 23 of 28 pairs = 82.14%. 95% interval 64% to 92%. Seed epoch 7. |
| Status | Held the Canonical place from 2026-11-18 until 2026-11-19, when registration 900109 of another wallet, an adapter the node team seeded by hand replaced it. The node later marked it `foundation_updated: superseded before the Foundation Model changed`. |
| Package | `SECURITY_REVIEW-recovery-013d7a97.safetensors`, 6.8 MB, keccak256 `013d7a97a78b6be013e05d6aaf2c71b06811f7f3212e3d569c9bde4546756a49` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/2775ce344b867b6f9294adb2b98835822be39d3c/verification/packages/SECURITY_REVIEW-recovery-013d7a97.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 8, alpha 32, up to 384 tokens |
| Missions | Exchange, Model Economy, Web3 Native and DeFi (listed) |

## What it measures

Catalogue entry (Software / Engineering): Scans codebase dependencies, API endpoints and configuration files for common CVEs, secrets leakage and misconfigurations.

## Result and baseline

No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70% and 82.14% is 12.1 points above it.

## How it was built

These are the same tensors that won as a champion on the first Telegraph node, before it was reset on 17 November 2026 (old registration 381, score 81.48%, registered in transaction `0xd658f2566e76a1cff29ac29a1c606639edddd27521779baac3cee5b8b664c5f2` at block 12122225). After the reset the package was registered again with only ignored `x-` metadata added, because the new Diamond keeps the hash of a retired package. Foundation `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 8, alpha 32, up to 384 tokens.

## How to check it

```sh
python3 ../../verify.py --id 93
python3 ../../verify.py --id 93 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 28 pairs, so 82.14% is an estimate with the interval shown above.
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
