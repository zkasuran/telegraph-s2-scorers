# GAME_RESULT scorer, registration 1200 (phase 4)

Intent GAME_RESULT (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family GAME_RESULT.

Check it: `python3 verify_phase4.py --id 1200` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for GAME_RESULT at 23 of 30 pairs, beating the foundation (its own score, no adapter) at 18 of 30 (margin 2 pairs, corpus a9295f566c5a)
- Result: 23 of 30 pairs = 76.67% on the node's hidden sample (95% interval 59% to 88%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 60.00% on 30 pairs. This scorer reached 76.67% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 139, corpus a9295f566c5a, sample root 301ea8d74710.
- Registered 2026-12-07. Canonical and active since 2026-12-08 (09:37:27 UTC). Status when this folder was written (2026-12-17 07:15 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1200 (saved beside this file as `node-record.json`).

## The package

- Package file: R7-e7a-e1-GAME_RESULT.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: f0c526accc0acff058df7eee235dec2e3b275b5d73909a2e54cd74b674366e89.
- Registered at https://tga1.zkasuran.dev/_pkg/f0c526accc0acff058df7eee235dec2e3b275b5d73909a2e54cd74b674366e89.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_game_result_f0c526ac/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
