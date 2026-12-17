# PRODUCT_AUTHENTICITY scorer, registration 1049 (phase 4)

Intent PRODUCT_AUTHENTICITY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family PRODUCT_AUTHENTICITY.

Check it: `python3 verify_phase4.py --id 1049` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for PRODUCT_AUTHENTICITY at 28 of 30 pairs, beating the foundation (its own score, no adapter) at 21 of 30 (margin 2 pairs, corpus a94517a77dce)
- Result: 28 of 30 pairs = 93.33% on the node's hidden sample (95% interval 79% to 98%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 70.00% on 30 pairs. This scorer reached 93.33% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 137, corpus a94517a77dce, sample root 8be6602dbbd1.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (17:18:05 UTC). Status when this folder was written (2026-12-17 07:15 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1049 (saved beside this file as `node-record.json`).

## The package

- Package file: R3-s34-PRODUCT_AUTHENTICITY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 0e4504d72ead88f90b794f2fd5a1a4bbb49c9e89b8e2ffe5641f00cee903917f.
- Registered at https://tga1.zkasuran.dev/_pkg/0e4504d72ead88f90b794f2fd5a1a4bbb49c9e89b8e2ffe5641f00cee903917f.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_product_authenticity_0e4504d7/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
