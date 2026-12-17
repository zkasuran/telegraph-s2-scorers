# ACADEMIC_SEARCH scorer, registration 1197 (phase 4)

Intent ACADEMIC_SEARCH (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family ACADEMIC_SEARCH.

Check it: `python3 verify_phase4.py --id 1197` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for ACADEMIC_SEARCH at 24 of 28 pairs, beating the foundation (its own score, no adapter) at 21 of 28 (margin 2 pairs, corpus 6c333f867e9b)
- Result: 24 of 28 pairs = 85.71% on the node's hidden sample (95% interval 68% to 94%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 75.00% on 28 pairs. This scorer reached 85.71% on 28 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 139, corpus 6c333f867e9b, sample root a96e128850ad.
- Registered 2026-12-07. Canonical and active since 2026-12-08 (09:16:52 UTC). Status when this folder was written (2026-12-17 07:15 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1197 (saved beside this file as `node-record.json`).

## The package

- Package file: R7-e7a-e1-ACADEMIC_SEARCH.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 18d007b2d7d34270e17d9794a4aba926a310edd0f17cfa6f02dcb78abf657596.
- Registered at https://tga1.zkasuran.dev/_pkg/18d007b2d7d34270e17d9794a4aba926a310edd0f17cfa6f02dcb78abf657596.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_academic_search_18d007b2/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (28 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
