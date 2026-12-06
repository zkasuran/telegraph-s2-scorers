# THREAT_IP_REPUTATION scorer, registration 465 (phase 3)

Intent THREAT_IP_REPUTATION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family THREAT_IP_REPUTATION.

Check it: `python3 verify_phase3.py --id 465` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for THREAT_IP_REPUTATION at 83.33% on 24 pairs (floor 70%, corpus 6e17f1d22af8)
- Result: 20 of 24 pairs = 83.33% on the node's hidden sample (95% interval 64% to 93%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 13.3 points above it.
- Sample: seed epoch 93, corpus 6e17f1d22af8, sample root fde08b65e814.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (13:38:48 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/465 (saved beside this file as `node-record.json`).

## The package

- Package file: v2-THREAT_IP_REPUTATION.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 24be7d146a9df20e636834cde218143e3d358c1c3c96696ed4e64afdf2b90f01.
- Registered at https://tga1.zkasuran.dev/_pkg/24be7d146a9df20e636834cde218143e3d358c1c3c96696ed4e64afdf2b90f01.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_threat_ip_reputation_24be7d14/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v2. Warm start chain, newest first: real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (24 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
