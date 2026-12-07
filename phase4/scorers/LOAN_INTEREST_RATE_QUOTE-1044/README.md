# LOAN_INTEREST_RATE_QUOTE scorer, registration 1044 (phase 4)

Intent LOAN_INTEREST_RATE_QUOTE (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family LOAN_INTEREST_RATE_QUOTE.

Check it: `python3 verify_phase4.py --id 1044` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for LOAN_INTEREST_RATE_QUOTE at 18 of 24 pairs, beating the foundation (its own score, no adapter) at 14 of 24 (margin 2 pairs, corpus cccfa87b3eb8)
- Result: 18 of 24 pairs = 75.00% on the node's hidden sample (95% interval 55% to 88%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 58.33% on 24 pairs. This scorer reached 75.00% on 24 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 137, corpus cccfa87b3eb8, sample root ddae0f126b88.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (16:31:12 UTC). Status when this folder was written (2026-12-07 22:53 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1044 (saved beside this file as `node-record.json`).

## The package

- Package file: R3-s34-LOAN_INTEREST_RATE_QUOTE.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 5711abceb6a6ae6bf121e2174a411bc041e376340a756020cb425b6b31de8e45.
- Registered at https://tga1.zkasuran.dev/_pkg/5711abceb6a6ae6bf121e2174a411bc041e376340a756020cb425b6b31de8e45.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_loan_interest_rate_quote_5711abce/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (24 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
