# WAREHOUSE_INVENTORY scorer, registration 1484 (phase 4)

Intent WAREHOUSE_INVENTORY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family WAREHOUSE_INVENTORY.

Check it: `python3 verify_phase4.py --id 1484` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for WAREHOUSE_INVENTORY at 17 of 21 pairs, beating the foundation (its own score, no adapter) at 15 of 21 (margin 2 pairs, corpus 2e7defc6600e)
- Result: 17 of 21 pairs = 80.95% on the node's hidden sample (95% interval 60% to 92%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 71.43% on 21 pairs. This scorer reached 80.95% on 21 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 209, corpus 2e7defc6600e, sample root a5210a3293e5.
- Registered 2026-12-17. Canonical and active since 2026-12-17 (12:39:25 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1484 (saved beside this file as `node-record.json`).

## The package

- Package file: A1709-bag4-WAREHOUSE_INVENTORY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 4d26ab234a2d63c68484dfc5d68a504cc0d3efcd6400cd8ebdd0488a57044d3b.
- Registered at https://tga1.zkasuran.dev/_pkg/4d26ab234a2d63c68484dfc5d68a504cc0d3efcd6400cd8ebdd0488a57044d3b.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_warehouse_inventory_4d26ab23/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (21 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
