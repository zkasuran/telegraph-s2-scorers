# CROSS_CHAIN_STATE_VERIFY scorer, registration 1022 (phase 4)

Intent CROSS_CHAIN_STATE_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family CROSS_CHAIN_STATE_VERIFY.

Check it: `python3 verify_phase4.py --id 1022` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for CROSS_CHAIN_STATE_VERIFY at 11 of 12 pairs, beating the foundation (its own score, no adapter) at 7 of 12 (margin 2 pairs, corpus 17e143f61418)
- Result: 11 of 12 pairs = 91.67% on the node's hidden sample (95% interval 65% to 98%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 58.33% on 12 pairs. This scorer reached 91.67% on 12 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 136, corpus 17e143f61418, sample root 073218581571.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (08:40:18 UTC). Status when this folder was written (2026-12-07 22:53 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1022 (saved beside this file as `node-record.json`).

## The package

- Package file: R2-s34-CROSS_CHAIN_STATE_VERIFY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 28f105b2bc71c09c17b97ddc0ec915cbbbe1f09028a60bb0acc6e2f30e5f5210.
- Registered at https://tga1.zkasuran.dev/_pkg/28f105b2bc71c09c17b97ddc0ec915cbbbe1f09028a60bb0acc6e2f30e5f5210.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_cross_chain_state_verify_28f105b2/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (12 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
