# SANCTIONS_SCREENING_MATCH scorer, registration 1453 (phase 4)

Intent SANCTIONS_SCREENING_MATCH (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SANCTIONS_SCREENING_MATCH.

Check it: `python3 verify_phase4.py --id 1453` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for SANCTIONS_SCREENING_MATCH at 22 of 29 pairs, beating the foundation (its own score, no adapter) at 17 of 29 (margin 2 pairs, corpus 802b8d708c42)
- Result: 22 of 29 pairs = 75.86% on the node's hidden sample (95% interval 58% to 88%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 58.62% on 29 pairs. This scorer reached 75.86% on 29 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 198, corpus 802b8d708c42, sample root 5bc259a6e6bb.
- Registered 2026-12-15. Canonical and active since 2026-12-16 (07:34:06 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1453 (saved beside this file as `node-record.json`).

## The package

- Package file: R9B-nm1-SANCTIONS_SCREENING_MATCH.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 231a33efd5b496e05f6fa40970ea7c2cd7a6eb9239d1be4b9cf4f628cc3f074b.
- Registered at https://tga1.zkasuran.dev/_pkg/231a33efd5b496e05f6fa40970ea7c2cd7a6eb9239d1be4b9cf4f628cc3f074b.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_sanctions_screening_match_231a33ef/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (29 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
