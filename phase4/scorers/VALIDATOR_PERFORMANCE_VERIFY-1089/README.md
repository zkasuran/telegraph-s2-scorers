# VALIDATOR_PERFORMANCE_VERIFY scorer, registration 1089 (phase 4)

Intent VALIDATOR_PERFORMANCE_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family VALIDATOR_PERFORMANCE_VERIFY.

Check it: `python3 verify_phase4.py --id 1089` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for VALIDATOR_PERFORMANCE_VERIFY at 21 of 26 pairs, beating the foundation (its own score, no adapter) at 17 of 26 (margin 2 pairs, corpus d65bea49f152)
- Result: 21 of 26 pairs = 80.77% on the node's hidden sample (95% interval 62% to 92%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 65.38% on 26 pairs. This scorer reached 80.77% on 26 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 138, corpus d65bea49f152, sample root 382a29f16ec4.
- Registered 2026-12-07. Canonical and active since 2026-12-08 (00:47:59 UTC). Status when this folder was written (2026-12-08 13:43 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1089 (saved beside this file as `node-record.json`).

## The package

- Package file: R5A-s34-VALIDATOR_PERFORMANCE_VERIFY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 19d353452cabf1ac35480d3a8c390cf1423d954dd307024ab3485d165a3f8d29.
- Registered at https://tga1.zkasuran.dev/_pkg/19d353452cabf1ac35480d3a8c390cf1423d954dd307024ab3485d165a3f8d29.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_validator_performance_verify_19d35345/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (26 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
