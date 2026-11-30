# URL_SCAN scorer, registration 91

An evaluation adapter for the Telegraph Intent `URL_SCAN`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/91 |
| Result | promoted: first Canonical for URL_SCAN at 100.00% on 29 pairs (floor 70%, corpus 625d29842024) |
| Win rate | 29 of 29 pairs = 100.00%. 95% interval 88% to 100%. Seed epoch 7. |
| Status | Replaced on 2026-11-27 at 18:42:32 UTC, when the node switched its foundation model. It was canonical until that moment. The node record shows stage `replaced` and the reason `foundation_updated: built for foundation ...`. |
| Package | `URL_SCAN-recovery-b976c043.safetensors`, 6.8 MB, keccak256 `b976c04307d62976555df9d659f99b672ba0da61952cf724693fca1b7a536fbc` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/2775ce344b867b6f9294adb2b98835822be39d3c/verification/packages/URL_SCAN-recovery-b976c043.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 8, alpha 32, up to 384 tokens |
| Missions | Consumer Platform, Personal Agent (closest fit) |

## What it measures

This Intent is not described on the public catalogue page. The node lists it as a judgment family (an Evaluator adapter ranks the answers).

## Result and baseline

No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70% and 100.00% is 30.0 points above it.

Mission note: URL_SCAN is in no mission list. Closest fit: URL_SAFE (listed by Consumer Automation, Consumer Platform and Personal Agent).

## How it was built

These are the same tensors that won as a champion on the first Telegraph node, before it was reset on 17 November 2026 (old registration 294, score 100.00%, registered in transaction `0x8e1e481544450b6b14a3d86f61035423ce108860fcfaa775ab33dc158398accd` at block 12102950). After the reset the package was registered again with only ignored `x-` metadata added, because the new Diamond keeps the hash of a retired package. Foundation `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 8, alpha 32, up to 384 tokens.

## How to check it

```sh
python3 ../../verify.py --id 91
python3 ../../verify.py --id 91 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 29 pairs, so 100.00% is an estimate with the interval shown above.
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
