# SANCTIONS_SCREENING_MATCH scorer, registration 96

An evaluation adapter for the Telegraph Intent `SANCTIONS_SCREENING_MATCH`. Wallet `0x8b22...5287`. Telegraph devnode, Ethereum Sepolia testnet.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/96 |
| Result | promoted: won the competition for SANCTIONS_SCREENING_MATCH at 79.31% vs incumbent 87 at 75.86% (margin 2.00 points, 29 pairs, corpus 2fcada62702e) |
| Win rate | 23 of 29 pairs = 79.31%. 95% interval 62% to 90%. Seed epoch 7. |
| Status | Replaced on 2026-11-27 at 18:42:32 UTC, when the node switched its foundation model. It was canonical until that moment. The node record shows stage `replaced` and the reason `foundation_updated: built for foundation ...`. |
| Package | `SANCTIONS_SCREENING_MATCH-recovery-6b479082.safetensors`, 13.5 MB, keccak256 `6b4790822a2df4362833c34e4e2f39e958f8ff01c2d83d9d9e3c7371f8c31f5d` |
| Registered URL | https://raw.githubusercontent.com/zkasuran/telegraph-catalog-miners/2775ce344b867b6f9294adb2b98835822be39d3c/verification/packages/SANCTIONS_SCREENING_MATCH-recovery-6b479082.safetensors |
| Foundation | `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 384 tokens |
| Missions | Commodities, Conflict Intelligence, Exchange, Institutional Markets, Legal, Stablecoin (listed) |

## What it measures

Catalogue entry (Legal & Compliance): Screens counterparties and beneficial owners against OFAC, EU and UN consolidated financial sanctions lists.

## Result and baseline

Won against the incumbent, registration 87, which scored 75.86% on 29 pairs. This scorer reached 79.31% on the node's sample. The node needs the incumbent's score plus 2 points.

## How it was built

These are the same tensors that won as a champion on the first Telegraph node, before it was reset on 17 November 2026 (old registration 375, score 78.57%, registered in transaction `0x977f2be4f0447eadde50e884165ca985cc6b17208c89549cc4503bf008f61af0` at block 12120720). After the reset the package was registered again with only ignored `x-` metadata added, because the new Diamond keeps the hash of a retired package. Foundation `modernbert-base-lora16-v1` (0a49b325), lora-v1, rank 16, alpha 32, up to 384 tokens.

## How to check it

```sh
python3 ../../verify.py --id 96
python3 ../../verify.py --id 96 --download   # also fetches the package and compares its keccak256
```

Every line should start with `ok`. `node-record.json` in this folder is the node's record as read on 2026-11-30.

## Limits

- The node's sample is hidden and holds 29 pairs, so 79.31% is an estimate with the interval shown above.
- The adapter was built for another foundation model than the node runs today, so it cannot be registered again as it is.
- Training data and audit rows are not published, because half of every Telegraph pool is a hidden test set.
