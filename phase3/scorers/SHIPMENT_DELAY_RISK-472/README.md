# SHIPMENT_DELAY_RISK scorer, registration 472 (phase 3)

Intent SHIPMENT_DELAY_RISK (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SHIPMENT_DELAY_RISK.

Check it: `python3 verify_phase3.py --id 472` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for SHIPMENT_DELAY_RISK at 100.00% on 21 pairs (floor 70%, corpus ed50f5431bb0)
- Result: 21 of 21 pairs = 100.00% on the node's hidden sample (95% interval 84% to 100%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 30.0 points above it.
- Sample: seed epoch 93, corpus ed50f5431bb0, sample root 1b4c510ce5ad.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (14:03:33 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/472 (saved beside this file as `node-record.json`).

## The package

- Package file: w2-SHIPMENT_DELAY_RISK.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: eef7baeb0d3f05dd5b350bcb397ec38bd4bdde14a2beca21129ac62394da669b.
- Registered at https://tga1.zkasuran.dev/_pkg/eef7baeb0d3f05dd5b350bcb397ec38bd4bdde14a2beca21129ac62394da669b.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_shipment_delay_risk_eef7baeb/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v2. Warm start chain, newest first: real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (21 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
