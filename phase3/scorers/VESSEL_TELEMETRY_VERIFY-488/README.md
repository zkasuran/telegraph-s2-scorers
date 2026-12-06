# VESSEL_TELEMETRY_VERIFY scorer, registration 488 (phase 3)

Intent VESSEL_TELEMETRY_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family VESSEL_TELEMETRY_VERIFY.

Check it: `python3 verify_phase3.py --id 488` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for VESSEL_TELEMETRY_VERIFY at 82.35% on 17 pairs (floor 70%, corpus ecaa5e6b64fd)
- Result: 14 of 17 pairs = 82.35% on the node's hidden sample (95% interval 59% to 94%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 12.4 points above it.
- Sample: seed epoch 94, corpus ecaa5e6b64fd, sample root 59ee67109329.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (17:21:10 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:05 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/488 (saved beside this file as `node-record.json`).

## The package

- Package file: v3-VESSEL_TELEMETRY_VERIFY.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: e18f2b2b0f282234750e03c5ce4e6f185d3fe764db7154809f06e2256ff7f6e5.
- Registered at https://tga1.zkasuran.dev/_pkg/e18f2b2b0f282234750e03c5ce4e6f185d3fe764db7154809f06e2256ff7f6e5.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_vessel_telemetry_verify_e18f2b2b/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v3. Warm start chain, newest first: real-v3, then real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (17 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
