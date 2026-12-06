# RESEARCH_QUERY scorer, registration 677 (phase 3)

Intent RESEARCH_QUERY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family RESEARCH_QUERY.

Check it: `python3 verify_phase3.py --id 677` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for RESEARCH_QUERY at 86.67% on 30 pairs (floor 70%, corpus 7ea9e829b5c6)
- Result: 26 of 30 pairs = 86.67% on the node's hidden sample (95% interval 70% to 95%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 16.7 points above it.
- Sample: seed epoch 100, corpus 7ea9e829b5c6, sample root 5a9315a3b0b8.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (16:47:21 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/677 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000938-real-c5-RESEARCH_QUERY.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 77c8a0e572debe0dde2c9a093155fa2ee8cda3069919687d4e492001ba9357cc.
- Registered at https://tga1.zkasuran.dev/_pkg/77c8a0e572debe0dde2c9a093155fa2ee8cda3069919687d4e492001ba9357cc.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_research_query_77c8a0e5/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c5. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
