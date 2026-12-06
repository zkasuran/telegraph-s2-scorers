# REGRESSION_VERIFY scorer, registration 602 (phase 3)

Intent REGRESSION_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family REGRESSION_VERIFY.

Check it: `python3 verify_phase3.py --id 602` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for REGRESSION_VERIFY at 95.45% vs incumbent 493 at 77.27% (margin 2.00 points, 22 pairs, corpus 8bf8032ac4fa)
- Result: 21 of 22 pairs = 95.45% on the node's hidden sample (95% interval 78% to 99%).
- Won against the incumbent, registration 493 (our own earlier scorer for this Intent), which scored 77.27% on 22 pairs. This scorer reached 95.45% on 22 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 97, corpus 8bf8032ac4fa, sample root ee0be541c03e.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (05:01:08 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/602 (saved beside this file as `node-record.json`).

## The package

- Package file: r972349-real-v7-REGRESSION_VERIFY.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: d897929a733e8fbd2abcb3203bb2c133eb3a50a1f6dbaf06fe5316e286d99eae.
- Registered at https://tga1.zkasuran.dev/_pkg/d897929a733e8fbd2abcb3203bb2c133eb3a50a1f6dbaf06fe5316e286d99eae.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_regression_verify_d897929a/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v7. Warm start chain, newest first: real-v7, then real-v6, then real-v4b, then real-v4, then real-v3, then real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (22 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
