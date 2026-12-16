# CORPORATE_REGISTRY_LOOKUP scorer, registration 1434 (phase 4)

Intent CORPORATE_REGISTRY_LOOKUP (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family CORPORATE_REGISTRY_LOOKUP.

Check it: `python3 verify_phase4.py --id 1434` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for CORPORATE_REGISTRY_LOOKUP at 25 of 30 pairs, beating the foundation (its own score, no adapter) at 21 of 30 (margin 2 pairs, corpus 31c0eff1ed2b)
- Result: 25 of 30 pairs = 83.33% on the node's hidden sample (95% interval 66% to 93%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 70.00% on 30 pairs. This scorer reached 83.33% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 197, corpus 31c0eff1ed2b, sample root 15385b0d8df9.
- Registered 2026-12-15. Canonical and active since 2026-12-16 (01:34:29 UTC). Status when this folder was written (2026-12-16 05:59 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1434 (saved beside this file as `node-record.json`).

## The package

- Package file: R9-RE1261-CORPORATE_REGISTRY_LOOKUP.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: ac2752d69e8e6c939501a20b4d732ee582f6146c5685e2e00b637d19f6382b22.
- Registered at https://tga1.zkasuran.dev/_pkg/ac2752d69e8e6c939501a20b4d732ee582f6146c5685e2e00b637d19f6382b22.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_corporate_registry_lookup_ac2752d6/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
