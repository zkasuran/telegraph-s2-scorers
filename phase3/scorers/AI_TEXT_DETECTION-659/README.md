# AI_TEXT_DETECTION scorer, registration 659 (phase 3)

Intent AI_TEXT_DETECTION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family AI_TEXT_DETECTION.

Check it: `python3 verify_phase3.py --id 659` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for AI_TEXT_DETECTION at 95.24% vs incumbent 502 at 80.95% (margin 2.00 points, 21 pairs, corpus a39e5096eef5)
- Result: 20 of 21 pairs = 95.24% on the node's hidden sample (95% interval 77% to 99%).
- Won against the incumbent, registration 502 (our own earlier scorer for this Intent), which scored 80.95% on 21 pairs. This scorer reached 95.24% on 21 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 100, corpus a39e5096eef5, sample root 5e7095febae7.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (13:58:32 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/659 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000938-real-c5-AI_TEXT_DETECTION.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 7bf7778f8d31c2bce6f44313a7d59172ae741fe6508f36c9354554ba0fa464bc.
- Registered at https://tga1.zkasuran.dev/_pkg/7bf7778f8d31c2bce6f44313a7d59172ae741fe6508f36c9354554ba0fa464bc.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_ai_text_detection_7bf7778f/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c5. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (21 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
