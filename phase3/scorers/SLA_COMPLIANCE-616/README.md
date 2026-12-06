# SLA_COMPLIANCE scorer, registration 616 (phase 3)

Intent SLA_COMPLIANCE (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SLA_COMPLIANCE.

Check it: `python3 verify_phase3.py --id 616` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for SLA_COMPLIANCE at 83.33% on 30 pairs (floor 70%, corpus 48aa6e2c54d9)
- Result: 25 of 30 pairs = 83.33% on the node's hidden sample (95% interval 66% to 93%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 13.3 points above it.
- Sample: seed epoch 98, corpus 48aa6e2c54d9, sample root a1aef2616aed.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (06:45:13 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/616 (saved beside this file as `node-record.json`).

## The package

- Package file: r980123-real-v8-SLA_COMPLIANCE.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 4b34ba53732a60b1af10841d05ee547361adbbfb6e3a540a0727491dfd3be7ac.
- Registered at https://tga1.zkasuran.dev/_pkg/4b34ba53732a60b1af10841d05ee547361adbbfb6e3a540a0727491dfd3be7ac.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_sla_compliance_4b34ba53/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v8. Warm start chain, newest first: real-v8, then real-v7, then real-v6, then real-v4b, then real-v4, then real-v3, then real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
