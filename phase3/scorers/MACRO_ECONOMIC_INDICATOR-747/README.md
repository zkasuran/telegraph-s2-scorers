# MACRO_ECONOMIC_INDICATOR scorer, registration 747 (phase 3)

Intent MACRO_ECONOMIC_INDICATOR (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family MACRO_ECONOMIC_INDICATOR.

Check it: `python3 verify_phase3.py --id 747` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for MACRO_ECONOMIC_INDICATOR at 71.43% on 28 pairs (floor 70%, corpus ec58978e846e)
- Result: 20 of 28 pairs = 71.43% on the node's hidden sample (95% interval 53% to 85%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 1.4 points above it.
- Sample: seed epoch 106, corpus ec58978e846e, sample root 0e3dbfddb8b0.
- Registered 2026-12-03. Canonical and active since 2026-12-03 (07:39:16 UTC). Status when this folder was written (2026-12-03 10:24 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/747 (saved beside this file as `node-record.json`).

## The package

- File on our laptop: not on this laptop.
- Registered keccak256: 3c54eeb306a426ff967a7de62b9e96a8f59426b4a232cc2a9ff1c8d2ca5304c9.
- Registered at https://tga1.zkasuran.dev/_pkg/3c54eeb306a426ff967a7de62b9e96a8f59426b4a232cc2a9ff1c8d2ca5304c9.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_macro_economic_indicator_3c54eeb3/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (28 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
