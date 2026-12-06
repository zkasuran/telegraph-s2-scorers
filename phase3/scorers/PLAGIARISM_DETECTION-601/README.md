# PLAGIARISM_DETECTION scorer, registration 601 (phase 3)

Intent PLAGIARISM_DETECTION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family PLAGIARISM_DETECTION.

Check it: `python3 verify_phase3.py --id 601` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for PLAGIARISM_DETECTION at 76.00% on 25 pairs (floor 70%, corpus f1f95d23adfe)
- Result: 19 of 25 pairs = 76.00% on the node's hidden sample (95% interval 57% to 88%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 6.0 points above it.
- Sample: seed epoch 97, corpus f1f95d23adfe, sample root bae2a02b89f0.
- Registered 2026-12-01. Canonical and active since 2026-12-02 (04:50:45 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/601 (saved beside this file as `node-record.json`).

## The package

- Package file: r972340-real-v7-PLAGIARISM_DETECTION.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 5ab0ea727f3a2e15eeb0ef38dbe80ce0ca1ca17a07bd87bd3849f3210ccdeb2e.
- Registered at https://tga1.zkasuran.dev/_pkg/5ab0ea727f3a2e15eeb0ef38dbe80ce0ca1ca17a07bd87bd3849f3210ccdeb2e.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_plagiarism_detection_5ab0ea72/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v7. Warm start chain, newest first: real-v7, then real-v6, then real-v4b, then real-v4, then real-v3, then real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (25 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
