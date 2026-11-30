# THREAT_INTELLIGENCE scorer, registration 100

An evaluation adapter for the Telegraph Intent `THREAT_INTELLIGENCE`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/100 |
| Result | promoted: first Canonical for THREAT_INTELLIGENCE at 100.00% on 30 pairs (floor 70%, corpus 20813af1c59f) |
| Win rate | 30 of 30 pairs = 100.00%. 95% interval 89% to 100%. Seed epoch 7. |
| Status | Replaced on 2026-11-27 at 18:42:32 UTC, when the node switched its foundation model. It was canonical until that moment. The node record shows stage `replaced` and the reason `foundation_updated: built for foundation ...`. |
| Package | `THREAT_INTELLIGENCE-recovery-7de3a4f2.safetensors`, 6.8 MB, keccak256 `7de3a4f23d80605709efed39f53ca4c5ea1353133491f47d89ba9e41eda7cee0` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/2775ce344b867b6f9294adb2b98835822be39d3c/verification/packages/THREAT_INTELLIGENCE-recovery-7de3a4f2.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 8, alpha 32, up to 384 tokens |
| Missions | Model Economy (closest fit) |

## What it measures

Catalogue entry (Cybersecurity): Aggregates indicators of compromise (IOCs), malicious IP ranges and adversary tactics from global security feeds.

## Result and baseline

No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70% and 100.00% is 30.0 points above it.

Mission note: THREAT_INTELLIGENCE is in no mission list. Closest fit: SECURITY_REVIEW (listed by Exchange, Model Economy and Web3 Native and DeFi), the nearest security Intent.

## How it was built

These are the same tensors that won as a champion on the first Telegraph node, before it was reset on 17 November 2026 (old registration 292, score 100.00%, registered in transaction `0x6c770aa6d024bbf5eec76974dd7c5cfd493b7df6a5f948f837a0cb5068b4fe15` at block 12102003). After the reset the package was registered again with only ignored `x-` metadata added, because the new Diamond keeps the hash of a retired package. Foundation `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 8, alpha 32, up to 384 tokens.

## How to check it

```sh
python3 ../../verify.py --id 100
python3 ../../verify.py --id 100 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 30 pairs, so 100.00% is an estimate with the interval shown above.
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
