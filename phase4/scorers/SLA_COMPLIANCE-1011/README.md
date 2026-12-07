# SLA_COMPLIANCE scorer, registration 1011 (phase 4)

Intent SLA_COMPLIANCE (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SLA_COMPLIANCE.

Check it: `python3 verify_phase4.py --id 1011` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for SLA_COMPLIANCE at 20 of 24 pairs, beating the foundation (its own score, no adapter) at 17 of 24 (margin 2 pairs, corpus e4eb6b6cef76)
- Result: 20 of 24 pairs = 83.33% on the node's hidden sample (95% interval 64% to 93%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 70.83% on 24 pairs. This scorer reached 83.33% on 24 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 135, corpus e4eb6b6cef76, sample root abe340a9b966.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (04:45:38 UTC). Status when this folder was written (2026-12-07 06:10 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1011 (saved beside this file as `node-record.json`).

## The package

- Package file: R1-e3-prod-e5-SLA_COMPLIANCE.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 611e83799c9d40ead7e79ee1df875d9a46bc79ad3039ac72677ad931142ac545.
- Registered at https://tga1.zkasuran.dev/_pkg/611e83799c9d40ead7e79ee1df875d9a46bc79ad3039ac72677ad931142ac545.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_sla_compliance_611e8379/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (24 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
