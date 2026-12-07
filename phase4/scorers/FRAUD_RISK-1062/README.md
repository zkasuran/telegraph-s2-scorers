# FRAUD_RISK scorer, registration 1062 (phase 4)

Intent FRAUD_RISK (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family FRAUD_RISK.

Check it: `python3 verify_phase4.py --id 1062` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for FRAUD_RISK at 21 of 24 pairs, beating the foundation (its own score, no adapter) at 16 of 24 (margin 2 pairs, corpus e4644f30d740)
- Result: 21 of 24 pairs = 87.50% on the node's hidden sample (95% interval 69% to 96%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 66.67% on 24 pairs. This scorer reached 87.50% on 24 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 137, corpus e4644f30d740, sample root 2b4b12e16453.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (19:00:34 UTC). Status when this folder was written (2026-12-07 22:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1062 (saved beside this file as `node-record.json`).

## The package

- Package file: R4-e3-prod-e5-FRAUD_RISK.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 194b3a048fb4900cd562f8e4289d8d4f7cb9f74fa86420ecc52ed74314207b4c.
- Registered at https://tga1.zkasuran.dev/_pkg/194b3a048fb4900cd562f8e4289d8d4f7cb9f74fa86420ecc52ed74314207b4c.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_fraud_risk_194b3a04/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (24 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
