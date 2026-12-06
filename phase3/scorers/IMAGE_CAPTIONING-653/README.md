# IMAGE_CAPTIONING scorer, registration 653 (phase 3)

Intent IMAGE_CAPTIONING (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family IMAGE_CAPTIONING.

Check it: `python3 verify_phase3.py --id 653` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for IMAGE_CAPTIONING at 70.83% vs incumbent 623 at 66.67% (margin 2.00 points, 24 pairs, corpus 2c207d8ce2ba)
- Result: 17 of 24 pairs = 70.83% on the node's hidden sample (95% interval 51% to 85%).
- Won against the incumbent, registration 623 (our own earlier scorer for this Intent), which scored 66.67% on 24 pairs. This scorer reached 70.83% on 24 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 100, corpus 2c207d8ce2ba, sample root 2efbbca3ec73.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (12:59:00 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/653 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000938-real-c5-IMAGE_CAPTIONING.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: eb0bb1b9245df65ac98f2bfb229f9efce20b851c66cb8a238d22b05461499905.
- Registered at https://tga1.zkasuran.dev/_pkg/eb0bb1b9245df65ac98f2bfb229f9efce20b851c66cb8a238d22b05461499905.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_image_captioning_eb0bb1b9/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c5. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (24 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
