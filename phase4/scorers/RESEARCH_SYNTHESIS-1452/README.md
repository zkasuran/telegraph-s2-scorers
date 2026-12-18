# RESEARCH_SYNTHESIS scorer, registration 1452 (phase 4)

Intent RESEARCH_SYNTHESIS (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family RESEARCH_SYNTHESIS.

Check it: `python3 verify_phase4.py --id 1452` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for RESEARCH_SYNTHESIS at 24 of 24 pairs, beating the foundation (its own score, no adapter) at 22 of 24 (margin 2 pairs, corpus 9f39c095eddc)
- Result: 24 of 24 pairs = 100.00% on the node's hidden sample (95% interval 86% to 100%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 91.67% on 24 pairs. This scorer reached 100.00% on 24 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 198, corpus 9f39c095eddc, sample root fcb07f338281.
- Registered 2026-12-15. Canonical and active since 2026-12-16 (10:34:27 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1452 (saved beside this file as `node-record.json`).

## The package

- Package file: R9B-nm1-RESEARCH_SYNTHESIS.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 92c225a2af12c5bc4961587499a4f55672768ba41aa362329efd83b67761a06f.
- Registered at https://tga1.zkasuran.dev/_pkg/92c225a2af12c5bc4961587499a4f55672768ba41aa362329efd83b67761a06f.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_research_synthesis_92c225a2/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (24 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
