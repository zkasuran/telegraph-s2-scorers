# PLAGIARISM_DETECTION scorer, registration 1476 (phase 4)

Intent PLAGIARISM_DETECTION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family PLAGIARISM_DETECTION.

Check it: `python3 verify_phase4.py --id 1476` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for PLAGIARISM_DETECTION at 17 of 25 pairs, beating the foundation (its own score, no adapter) at 11 of 25 (margin 2 pairs, corpus f1f95d23adfe)
- Result: 17 of 25 pairs = 68.00% on the node's hidden sample (95% interval 48% to 83%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 44.00% on 25 pairs. This scorer reached 68.00% on 25 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 200, corpus f1f95d23adfe, sample root e5f1a8fa4e91.
- Registered 2026-12-16. Canonical and active since 2026-12-16 (10:27:56 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1476 (saved beside this file as `node-record.json`).

## The package

- Package file: A1604-bag2-PLAGIARISM_DETECTION.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 7a1656a87f4e5c29631895b875c48f8daa8c6c8e705dc187aa9380e8a4d53e3d.
- Registered at https://tga1.zkasuran.dev/_pkg/7a1656a87f4e5c29631895b875c48f8daa8c6c8e705dc187aa9380e8a4d53e3d.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_plagiarism_detection_7a1656a8/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (25 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
