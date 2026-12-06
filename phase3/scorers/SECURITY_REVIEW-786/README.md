# SECURITY_REVIEW scorer, registration 786 (phase 3)

Intent SECURITY_REVIEW (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SECURITY_REVIEW.

Check it: `python3 verify_phase3.py --id 786` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for SECURITY_REVIEW at 78.57% on 28 pairs (floor 70%, corpus bdf39002e458)
- Result: 22 of 28 pairs = 78.57% on the node's hidden sample (95% interval 60% to 90%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 8.6 points above it.
- Sample: seed epoch 107, corpus bdf39002e458, sample root 98916b32d0fb.
- Registered 2026-12-03. Canonical and active since 2026-12-03 (11:52:03 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/786 (saved beside this file as `node-record.json`).

## The package

- Package file: r1070734-real-c6-SECURITY_REVIEW.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: e7695d3c62820b2e973c5ba0c1ed440e9a47fce652a6c4023b99d3d5b2227c9f.
- Registered at https://tga1.zkasuran.dev/_pkg/e7695d3c62820b2e973c5ba0c1ed440e9a47fce652a6c4023b99d3d5b2227c9f.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_security_review_e7695d3c/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c6. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (28 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
