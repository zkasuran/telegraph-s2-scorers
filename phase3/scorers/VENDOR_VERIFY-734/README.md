# VENDOR_VERIFY scorer, registration 734 (phase 3)

Intent VENDOR_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family VENDOR_VERIFY.

Check it: `python3 verify_phase3.py --id 734` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for VENDOR_VERIFY at 83.33% vs incumbent 669 at 80.00% (margin 2.00 points, 30 pairs, corpus 2642db6d3098)
- Result: 25 of 30 pairs = 83.33% on the node's hidden sample (95% interval 66% to 93%).
- Won against the incumbent, registration 669 (our own earlier scorer for this Intent), which scored 80.00% on 30 pairs. This scorer reached 83.33% on 30 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 106, corpus 2642db6d3098, sample root ecdd441941fd.
- Registered 2026-12-03. Canonical and active since 2026-12-03 (07:16:01 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/734 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000830-real-c4-VENDOR_VERIFY.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 8856da5a77abae0475ab3eabd21bc19633fdb181a7da5e025eaed1e764cec8bb.
- Registered at https://tga1.zkasuran.dev/_pkg/8856da5a77abae0475ab3eabd21bc19633fdb181a7da5e025eaed1e764cec8bb.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_vendor_verify_8856da5a/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c4. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
