# ACADEMIC_SEARCH scorer, registration 597 (phase 3)

Intent ACADEMIC_SEARCH (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family ACADEMIC_SEARCH.

Check it: `python3 verify_phase3.py --id 597` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for ACADEMIC_SEARCH at 89.29% on 28 pairs (floor 70%, corpus 6c333f867e9b)
- Result: 25 of 28 pairs = 89.29% on the node's hidden sample (95% interval 73% to 96%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 19.3 points above it.
- Sample: seed epoch 97, corpus 6c333f867e9b, sample root 015837566dac.
- Registered 2026-12-01. Canonical and active since 2026-12-02 (04:30:28 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/597 (saved beside this file as `node-record.json`).

## The package

- Package file: name not recorded. The registered bytes are at the URL below.
- Registered keccak256: 63ca2830525444ca5d4cef13c196d2529d1fd60d18a8b303e604c18e3353d840.
- Registered at https://tga1.zkasuran.dev/_pkg/63ca2830525444ca5d4cef13c196d2529d1fd60d18a8b303e604c18e3353d840.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_academic_search_63ca2830/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (28 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
