# IP_GEOLOCATION scorer, registration 1501 (phase 4)

Intent IP_GEOLOCATION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family IP_GEOLOCATION.

Check it: `python3 verify_phase4.py --id 1501` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for IP_GEOLOCATION at 20 of 23 pairs, beating the foundation (its own score, no adapter) at 18 of 23 (margin 2 pairs, corpus 009510c24869)
- Result: 20 of 23 pairs = 86.96% on the node's hidden sample (95% interval 68% to 96%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 78.26% on 23 pairs. This scorer reached 86.96% on 23 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 209, corpus 009510c24869, sample root 369cadf5f584.
- Registered 2026-12-17. Canonical and active since 2026-12-17 (16:28:57 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1501 (saved beside this file as `node-record.json`).

## The package

- Package file: A1709N-bag4-IP_GEOLOCATION.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 3dab4eba0026906c3821ed12de8eaae663857d17ff9d5d06bae4950b578bad6f.
- Registered at https://tga1.zkasuran.dev/_pkg/3dab4eba0026906c3821ed12de8eaae663857d17ff9d5d06bae4950b578bad6f.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_ip_geolocation_3dab4eba/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (23 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
