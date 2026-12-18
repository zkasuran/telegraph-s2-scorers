# CODE_REVIEW scorer, registration 1512 (phase 4)

Intent CODE_REVIEW (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family CODE_REVIEW.

Check it: `python3 verify_phase4.py --id 1512` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for CODE_REVIEW at 28 of 29 pairs, beating the foundation (its own score, no adapter) at 28 of 29 (margin 1 pairs, corpus fe21e59ae518); tied the foundation (its own score, no adapter) on the main sample, then won tie-break round 1 at 28 of 29 vs 26 of 29
- Result: 28 of 29 pairs = 96.55% on the node's hidden sample (95% interval 83% to 99%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 96.55% on 29 pairs. This scorer reached 96.55% on 29 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 209, corpus fe21e59ae518, sample root 4bdc77d621e5.
- Registered 2026-12-17. Canonical and active since 2026-12-17 (19:37:38 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1512 (saved beside this file as `node-record.json`).

## The package

- Package file: A1709R-bag4-CODE_REVIEW.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: f8f5594686df5bffd773259cabed570f91025ab7172569e26bdab837ebb2d33e.
- Registered at https://tga1.zkasuran.dev/_pkg/f8f5594686df5bffd773259cabed570f91025ab7172569e26bdab837ebb2d33e.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_code_review_f8f55946/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (29 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
