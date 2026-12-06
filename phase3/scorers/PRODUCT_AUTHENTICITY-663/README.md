# PRODUCT_AUTHENTICITY scorer, registration 663 (phase 3)

Intent PRODUCT_AUTHENTICITY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family PRODUCT_AUTHENTICITY.

Check it: `python3 verify_phase3.py --id 663` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for PRODUCT_AUTHENTICITY at 93.33% vs incumbent 351 at 86.67% (margin 2.00 points, 30 pairs, corpus a94517a77dce)
- Result: 28 of 30 pairs = 93.33% on the node's hidden sample (95% interval 79% to 98%).
- Won against the incumbent, registration 351 (another wallet's scorer), which scored 86.67% on 30 pairs. This scorer reached 93.33% on 30 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 100, corpus a94517a77dce, sample root 2b2cf937a832.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (14:18:28 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/663 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000938-real-c5-PRODUCT_AUTHENTICITY.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: b32c29b2ba47287cac48ef403f6ff19512f4813261efd6f6db4a71f7bfc070d3.
- Registered at https://tga1.zkasuran.dev/_pkg/b32c29b2ba47287cac48ef403f6ff19512f4813261efd6f6db4a71f7bfc070d3.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_product_authenticity_b32c29b2/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c5. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
