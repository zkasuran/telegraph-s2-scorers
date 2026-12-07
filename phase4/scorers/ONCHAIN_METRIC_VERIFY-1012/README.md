# ONCHAIN_METRIC_VERIFY scorer, registration 1012 (phase 4)

Intent ONCHAIN_METRIC_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family ONCHAIN_METRIC_VERIFY.

Check it: `python3 verify_phase4.py --id 1012` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for ONCHAIN_METRIC_VERIFY at 19 of 25 pairs, beating the foundation (its own score, no adapter) at 14 of 25 (margin 2 pairs, corpus a358e54ed689)
- Result: 19 of 25 pairs = 76.00% on the node's hidden sample (95% interval 57% to 88%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 56.00% on 25 pairs. This scorer reached 76.00% on 25 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 135, corpus a358e54ed689, sample root 2dd9b2fd42bf.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (04:14:27 UTC). Status when this folder was written (2026-12-07 14:39 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1012 (saved beside this file as `node-record.json`).

## The package

- Package file: R1-e3-prod-e5-ONCHAIN_METRIC_VERIFY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 5f2326292f607f8b7c1ce83ad647e27dbbd0e46188813247e1e7b39e69814e6f.
- Registered at https://tga1.zkasuran.dev/_pkg/5f2326292f607f8b7c1ce83ad647e27dbbd0e46188813247e1e7b39e69814e6f.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_onchain_metric_verify_5f232629/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (25 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
