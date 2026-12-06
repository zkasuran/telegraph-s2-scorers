# CONTENT_EXTRACTION scorer, registration 410 (phase 3)

Intent CONTENT_EXTRACTION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family CONTENT_EXTRACTION.

Check it: `python3 verify_phase3.py --id 410` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for CONTENT_EXTRACTION at 86.36% on 22 pairs (floor 70%, corpus 3692ee837381)
- Result: 19 of 22 pairs = 86.36% on the node's hidden sample (95% interval 67% to 95%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 16.4 points above it.
- Sample: seed epoch 92, corpus 3692ee837381, sample root f578104d27c7.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (08:22:50 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/410 (saved beside this file as `node-record.json`).

## The package

- Package file: r1-CONTENT_EXTRACTION.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 3aeb577d5837f6d2929c20574f4c150082b92cc38803ab87b9dd8ce669e2aa17.
- Registered at https://tga1.zkasuran.dev/_pkg/3aeb577d5837f6d2929c20574f4c150082b92cc38803ab87b9dd8ce669e2aa17.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_content_extraction_3aeb577d/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (22 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
