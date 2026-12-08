# LLM_OUTPUT_EVALUATION scorer, registration 951 (phase 4)

Intent LLM_OUTPUT_EVALUATION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family LLM_OUTPUT_EVALUATION.

Check it: `python3 verify_phase4.py --id 951` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for LLM_OUTPUT_EVALUATION at 26 of 28 pairs, beating the foundation (its own score, no adapter) at 15 of 28 (margin 2 pairs, corpus 141a62f082b3)
- Result: 26 of 28 pairs = 92.86% on the node's hidden sample (95% interval 77% to 98%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 53.57% on 28 pairs. This scorer reached 92.86% on 28 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 129, corpus 141a62f082b3, sample root 98b230992a16.
- Registered 2026-12-06. Canonical and active since 2026-12-06 (10:14:19 UTC). Status when this folder was written (2026-12-08 05:14 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/951 (saved beside this file as `node-record.json`).

## The package

- Package file: TA3-synth-g1b-LLM_OUTPUT_EVALUATION.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 0415bd074ec74d142da8122bf44db76eb725fcdd575132daccb36f1b5aac2a49.
- Registered at https://tga1.zkasuran.dev/_pkg/0415bd074ec74d142da8122bf44db76eb725fcdd575132daccb36f1b5aac2a49.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_llm_output_evaluation_0415bd07/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter synth-g1b, a generalist for all Intents, trained on 1,300 pairs from the synth pair set for 2 epochs and started from synth-g1a. Warm start chain, newest first: synth-g1b, then synth-g1a. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (28 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
