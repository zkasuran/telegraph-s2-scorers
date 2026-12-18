# B2B_IDENTITY_ENRICHMENT scorer, registration 1491 (phase 4)

Intent B2B_IDENTITY_ENRICHMENT (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family B2B_IDENTITY_ENRICHMENT.

Check it: `python3 verify_phase4.py --id 1491` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for B2B_IDENTITY_ENRICHMENT at 19 of 24 pairs, beating the foundation (its own score, no adapter) at 13 of 24 (margin 2 pairs, corpus c8cd7312e459)
- Result: 19 of 24 pairs = 79.17% on the node's hidden sample (95% interval 60% to 91%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 54.17% on 24 pairs. This scorer reached 79.17% on 24 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 209, corpus c8cd7312e459, sample root c17a9e61b4c7.
- Registered 2026-12-17. Canonical and active since 2026-12-17 (13:42:17 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1491 (saved beside this file as `node-record.json`).

## The package

- Package file: A1709-bag4-B2B_IDENTITY_ENRICHMENT.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 4f322ae38ae17331bb1ec50d0cb445fd8738e7ae98ed32170d181e068a93f9f7.
- Registered at https://tga1.zkasuran.dev/_pkg/4f322ae38ae17331bb1ec50d0cb445fd8738e7ae98ed32170d181e068a93f9f7.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_b2b_identity_enrichment_4f322ae3/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (24 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
