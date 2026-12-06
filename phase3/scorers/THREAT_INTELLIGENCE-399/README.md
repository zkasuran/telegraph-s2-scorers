# THREAT_INTELLIGENCE scorer, registration 399 (phase 3)

Intent THREAT_INTELLIGENCE (class hybrid). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family THREAT_INTELLIGENCE.

Check it: `python3 verify_phase3.py --id 399` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for THREAT_INTELLIGENCE at 96.67% on 30 pairs (floor 70%, corpus 757f613f86db)
- Result: 29 of 30 pairs = 96.67% on the node's hidden sample (95% interval 83% to 99%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 26.7 points above it.
- Sample: seed epoch 92, corpus 757f613f86db, sample root b701139348fe.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (07:52:59 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/399 (saved beside this file as `node-record.json`).

## The package

- Package file: r1-THREAT_INTELLIGENCE.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 7e9313c23a3db201b5d47f165b72e05efb8e5e9e7841810308aa4d258804f5cd.
- Registered at https://tga1.zkasuran.dev/_pkg/7e9313c23a3db201b5d47f165b72e05efb8e5e9e7841810308aa4d258804f5cd.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_threat_intelligence_7e9313c2/runnable).
- Format header of the package: lora-v2, class hybrid, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
