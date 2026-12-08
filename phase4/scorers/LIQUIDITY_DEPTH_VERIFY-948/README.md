# LIQUIDITY_DEPTH_VERIFY scorer, registration 948 (phase 4)

Intent LIQUIDITY_DEPTH_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family LIQUIDITY_DEPTH_VERIFY.

Check it: `python3 verify_phase4.py --id 948` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for LIQUIDITY_DEPTH_VERIFY at 23 of 30 pairs, beating the foundation (its own score, no adapter) at 21 of 30 (margin 2 pairs, corpus 8c2f5e30b62b)
- Result: 23 of 30 pairs = 76.67% on the node's hidden sample (95% interval 59% to 88%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 70.00% on 30 pairs. This scorer reached 76.67% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 129, corpus 8c2f5e30b62b, sample root 38a6c3dff27a.
- Registered 2026-12-06. Canonical and active since 2026-12-06 (10:44:26 UTC). Status when this folder was written (2026-12-08 07:31 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/948 (saved beside this file as `node-record.json`).

## The package

- Package file: TA3-synth-g1b-LIQUIDITY_DEPTH_VERIFY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: d97e47d035cac37e66be5824c2ba7cb0d6d015d774582f9b73c30b56c14d62c7.
- Registered at https://tga1.zkasuran.dev/_pkg/d97e47d035cac37e66be5824c2ba7cb0d6d015d774582f9b73c30b56c14d62c7.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_liquidity_depth_verify_d97e47d0/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter synth-g1b, a generalist for all Intents, trained on 1,300 pairs from the synth pair set for 2 epochs and started from synth-g1a. Warm start chain, newest first: synth-g1b, then synth-g1a. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
