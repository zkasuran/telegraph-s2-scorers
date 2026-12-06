# TASK_EXECUTION_QUALITY scorer, registration 397 (phase 3)

Intent TASK_EXECUTION_QUALITY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family TASK_EXECUTION_QUALITY.

Check it: `python3 verify_phase3.py --id 397` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for TASK_EXECUTION_QUALITY at 93.33% on 30 pairs (floor 70%, corpus 734d8870739f)
- Result: 28 of 30 pairs = 93.33% on the node's hidden sample (95% interval 79% to 98%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 23.3 points above it.
- Sample: seed epoch 92, corpus 734d8870739f, sample root 7aac50402dfb.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (07:51:13 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/397 (saved beside this file as `node-record.json`).

## The package

- Package file: r1-TASK_EXECUTION_QUALITY.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: e279059820eb0f2dd4fee34d86862e5ddcf33bce65c2418581d845246d1b82f8.
- Registered at https://tga1.zkasuran.dev/_pkg/e279059820eb0f2dd4fee34d86862e5ddcf33bce65c2418581d845246d1b82f8.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_task_execution_quality_e2790598/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
