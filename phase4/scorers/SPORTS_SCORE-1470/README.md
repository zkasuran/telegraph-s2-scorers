# SPORTS_SCORE scorer, registration 1470 (phase 4)

Intent SPORTS_SCORE (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SPORTS_SCORE.

Check it: `python3 verify_phase4.py --id 1470` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for SPORTS_SCORE at 27 of 30 pairs, beating the foundation (its own score, no adapter) at 23 of 30 (margin 2 pairs, corpus 25d6f9e849b2)
- Result: 27 of 30 pairs = 90.00% on the node's hidden sample (95% interval 74% to 96%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 76.67% on 30 pairs. This scorer reached 90.00% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 207, corpus 25d6f9e849b2, sample root 5ad1840c808a.
- Registered 2026-12-16. Canonical and active since 2026-12-17 (06:36:37 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1470 (saved beside this file as `node-record.json`).

## The package

- Package file: R10-nm3-SPORTS_SCORE.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 112384a49cd18b0c26d24af334b19d6fae2b105a0d321769aaca70ea08a42024.
- Registered at https://tga1.zkasuran.dev/_pkg/112384a49cd18b0c26d24af334b19d6fae2b105a0d321769aaca70ea08a42024.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_sports_score_112384a4/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
