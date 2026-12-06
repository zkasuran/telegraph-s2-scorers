# LLM_OUTPUT_EVALUATION scorer, registration 478 (phase 3)

Intent LLM_OUTPUT_EVALUATION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family LLM_OUTPUT_EVALUATION.

Check it: `python3 verify_phase3.py --id 478` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for LLM_OUTPUT_EVALUATION at 90.00% vs incumbent 292 at 66.67% (margin 2.00 points, 30 pairs, corpus 12141253a2a1)
- Result: 27 of 30 pairs = 90.00% on the node's hidden sample (95% interval 74% to 96%).
- Won against the incumbent, registration 292 (another wallet's scorer), which scored 66.67% on 30 pairs. This scorer reached 90.00% on 30 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 94, corpus 12141253a2a1, sample root ec6f5050316c.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (16:43:51 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:05 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/478 (saved beside this file as `node-record.json`).

## The package

- Package file: w3-LLM_OUTPUT_EVALUATION.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: c8c6479cd5002f173d2da92066f68e5c0043b4927ccb454c65127268c0b8a145.
- Registered at https://tga1.zkasuran.dev/_pkg/c8c6479cd5002f173d2da92066f68e5c0043b4927ccb454c65127268c0b8a145.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_llm_output_evaluation_c8c6479c/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v2. Warm start chain, newest first: real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
