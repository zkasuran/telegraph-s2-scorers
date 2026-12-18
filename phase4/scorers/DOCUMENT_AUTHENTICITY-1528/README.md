# DOCUMENT_AUTHENTICITY scorer, registration 1528 (phase 4)

Intent DOCUMENT_AUTHENTICITY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family DOCUMENT_AUTHENTICITY.

Check it: `python3 verify_phase4.py --id 1528` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for DOCUMENT_AUTHENTICITY at 22 of 27 pairs, beating the foundation (its own score, no adapter) at 20 of 27 (margin 2 pairs, corpus 8c016ddea5f0)
- Result: 22 of 27 pairs = 81.48% on the node's hidden sample (95% interval 63% to 92%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 74.07% on 27 pairs. This scorer reached 81.48% on 27 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 212, corpus 8c016ddea5f0, sample root c04529c98a60.
- Registered 2026-12-17. Canonical and active since 2026-12-18 (00:56:25 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1528 (saved beside this file as `node-record.json`).

## The package

- Package file: A1717M2-bag9-DOCUMENT_AUTHENTICITY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 7c8600c496c892913c89f4cb46bb2a0d9c4cf907453ece4a3a2eab50a645d1d9.
- Registered at https://tga1.zkasuran.dev/_pkg/7c8600c496c892913c89f4cb46bb2a0d9c4cf907453ece4a3a2eab50a645d1d9.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_document_authenticity_7c8600c4/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (27 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
