# TOKEN_TOTAL_SUPPLY_VERIFY scorer, registration 1070 (phase 4)

Intent TOKEN_TOTAL_SUPPLY_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family TOKEN_TOTAL_SUPPLY_VERIFY.

Check it: `python3 verify_phase4.py --id 1070` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for TOKEN_TOTAL_SUPPLY_VERIFY at 23 of 30 pairs, beating the foundation (its own score, no adapter) at 21 of 30 (margin 2 pairs, corpus b9ff5dcecf1a)
- Result: 23 of 30 pairs = 76.67% on the node's hidden sample (95% interval 59% to 88%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 70.00% on 30 pairs. This scorer reached 76.67% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 137, corpus b9ff5dcecf1a, sample root 924d4c66eeaf.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (20:38:39 UTC). Status when this folder was written (2026-12-16 05:59 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1070 (saved beside this file as `node-record.json`).

## The package

- Package file: R4-e3-prod-e5-TOKEN_TOTAL_SUPPLY_VERIFY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: adc249f8f94ac7493c29a4a1f21b7477d442c6629ea2e3f2bfe3626bf70e24f6.
- Registered at https://tga1.zkasuran.dev/_pkg/adc249f8f94ac7493c29a4a1f21b7477d442c6629ea2e3f2bfe3626bf70e24f6.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_token_total_supply_verify_adc249f8/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
