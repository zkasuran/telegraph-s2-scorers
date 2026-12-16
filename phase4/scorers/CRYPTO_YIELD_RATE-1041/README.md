# CRYPTO_YIELD_RATE scorer, registration 1041 (phase 4)

Intent CRYPTO_YIELD_RATE (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family CRYPTO_YIELD_RATE.

Check it: `python3 verify_phase4.py --id 1041` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for CRYPTO_YIELD_RATE at 26 of 30 pairs, beating the foundation (its own score, no adapter) at 15 of 30 (margin 2 pairs, corpus f130d9863d7b)
- Result: 26 of 30 pairs = 86.67% on the node's hidden sample (95% interval 70% to 95%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 50.00% on 30 pairs. This scorer reached 86.67% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 137, corpus f130d9863d7b, sample root 4a56da65e66f.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (16:16:42 UTC). Status when this folder was written (2026-12-16 05:59 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1041 (saved beside this file as `node-record.json`).

## The package

- Package file: R3-s34-CRYPTO_YIELD_RATE.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: df73399950e84fbb8d8d0cd6eaf42d8a11c2009cfae62a91f9e301525c3f4023.
- Registered at https://tga1.zkasuran.dev/_pkg/df73399950e84fbb8d8d0cd6eaf42d8a11c2009cfae62a91f9e301525c3f4023.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_crypto_yield_rate_df733999/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
