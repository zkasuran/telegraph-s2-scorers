# IP_GEOLOCATION scorer, registration 475 (phase 3)

Intent IP_GEOLOCATION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family IP_GEOLOCATION.

Check it: `python3 verify_phase3.py --id 475` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for IP_GEOLOCATION at 92.86% on 14 pairs (floor 70%, corpus 267dc065a332)
- Result: 13 of 14 pairs = 92.86% on the node's hidden sample (95% interval 68% to 99%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 22.9 points above it.
- Sample: seed epoch 93, corpus 267dc065a332, sample root 6e0976e430da.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (14:13:20 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/475 (saved beside this file as `node-record.json`).

## The package

- Package file: w2-IP_GEOLOCATION.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 2f7a32b2ba287f96fc13b10c303aa1ac0c440141f30b3e75c8074af09c5a408b.
- Registered at https://tga1.zkasuran.dev/_pkg/2f7a32b2ba287f96fc13b10c303aa1ac0c440141f30b3e75c8074af09c5a408b.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_ip_geolocation_2f7a32b2/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v2. Warm start chain, newest first: real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (14 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
