# TOKEN_HOLDER_COUNT scorer, registration 1088 (phase 4)

Intent TOKEN_HOLDER_COUNT (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family TOKEN_HOLDER_COUNT.

Check it: `python3 verify_phase4.py --id 1088` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for TOKEN_HOLDER_COUNT at 22 of 22 pairs, beating the foundation (its own score, no adapter) at 20 of 22 (margin 2 pairs, corpus 65e242cb8400)
- Result: 22 of 22 pairs = 100.00% on the node's hidden sample (95% interval 85% to 100%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 90.91% on 22 pairs. This scorer reached 100.00% on 22 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 138, corpus 65e242cb8400, sample root bad02d4b03ab.
- Registered 2026-12-07. Canonical and active since 2026-12-08 (00:33:23 UTC). Status when this folder was written (2026-12-08 05:14 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1088 (saved beside this file as `node-record.json`).

## The package

- Package file: R5A-e3-prod-e5-TOKEN_HOLDER_COUNT.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 033e113955c65538980c8ebc0a20ece1c80e15df3e086d46f82123b0592f6fac.
- Registered at https://tga1.zkasuran.dev/_pkg/033e113955c65538980c8ebc0a20ece1c80e15df3e086d46f82123b0592f6fac.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_token_holder_count_033e1139/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (22 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
