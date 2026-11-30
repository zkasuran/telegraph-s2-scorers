# CUSTOMER_TICKET_RESOLUTION scorer, registration 98

An evaluation adapter for the Telegraph Intent `CUSTOMER_TICKET_RESOLUTION`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/98 |
| Result | promoted: first Canonical for CUSTOMER_TICKET_RESOLUTION at 100.00% on 30 pairs (floor 70%, corpus f15a75c07c8e) |
| Win rate | 30 of 30 pairs = 100.00%. 95% interval 89% to 100%. Seed epoch 7. |
| Status | Held the Canonical place from 2026-11-18 until 2026-11-19, when registration 130 of another wallet, which won a new round at 100.00% against this scorer's 96.67% on 30 pairs replaced it. The node later marked it `foundation_updated: superseded before the Foundation Model changed`. |
| Package | `CUSTOMER_TICKET_RESOLUTION-recovery-ee31e693.safetensors`, 13.5 MB, keccak256 `ee31e6939f151d43f97dac013d8f7d024903599f1e4bc6c1108b5f0148c18510` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/2775ce344b867b6f9294adb2b98835822be39d3c/verification/packages/CUSTOMER_TICKET_RESOLUTION-recovery-ee31e693.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 384 tokens |
| Missions | Consumer Automation (closest fit) |

## What it measures

Catalogue entry (Enterprise Operations): Analyzes helpdesk support interactions, resolution accuracy, agent action compliance and customer satisfaction outcomes.

## Result and baseline

No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70% and 100.00% is 30.0 points above it.

Mission note: CUSTOMER_TICKET_RESOLUTION is in no mission list. Closest fit: a consumer's agent that needs a support ticket resolved.

## How it was built

These are the same tensors that won as a champion on the first Telegraph node, before it was reset on 17 November 2026 (old registration 298, score 96.67%, registered in transaction `0xdfc711b30f79a1e00ae98cd7decc057ee09d5dda61a9574695f15c2bb5d3df39` at block 12104344). After the reset the package was registered again with only ignored `x-` metadata added, because the new Diamond keeps the hash of a retired package. Foundation `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 384 tokens.

## How to check it

```sh
python3 ../../verify.py --id 98
python3 ../../verify.py --id 98 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 30 pairs, so 100.00% is an estimate with the interval shown above.
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
