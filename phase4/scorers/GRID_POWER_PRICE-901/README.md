# GRID_POWER_PRICE scorer, registration 901 (phase 4)

Intent GRID_POWER_PRICE (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family GRID_POWER_PRICE.

Check it: `python3 verify_phase4.py --id 901` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for GRID_POWER_PRICE at 20 of 23 pairs, beating the foundation (its own score, no adapter) at 17 of 23 (margin 2 pairs, corpus d3c035bfd379)
- Result: 20 of 23 pairs = 86.96% on the node's hidden sample (95% interval 68% to 96%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 73.91% on 23 pairs. This scorer reached 86.96% on 23 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 129, corpus d3c035bfd379, sample root a8f5be10c971.
- Registered 2026-12-06. Canonical and active since 2026-12-06 (17:14:35 UTC). Status when this folder was written (2026-12-07 08:10 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/901 (saved beside this file as `node-record.json`).

## The package

- Package file: TA1-synth-g1a-GRID_POWER_PRICE.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 2453a7dcf463071f519af33dbd0f327da957646af3eeeadd7322028ef33aa807.
- Registered at https://tga1.zkasuran.dev/_pkg/2453a7dcf463071f519af33dbd0f327da957646af3eeeadd7322028ef33aa807.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_grid_power_price_2453a7dc/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter synth-g1a, a generalist for all Intents, trained on 1,300 pairs from the synth pair set for 2 epochs. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (23 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
