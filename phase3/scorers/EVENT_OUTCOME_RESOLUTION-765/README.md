# EVENT_OUTCOME_RESOLUTION scorer, registration 765 (phase 3)

Intent EVENT_OUTCOME_RESOLUTION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family EVENT_OUTCOME_RESOLUTION.

Check it: `python3 verify_phase3.py --id 765` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for EVENT_OUTCOME_RESOLUTION at 73.33% vs incumbent 534 at 53.33% (margin 2.00 points, 30 pairs, corpus b8124db4b27e)
- Result: 22 of 30 pairs = 73.33% on the node's hidden sample (95% interval 56% to 86%).
- Won against the incumbent, registration 534 (our own earlier scorer for this Intent), which scored 53.33% on 30 pairs. This scorer reached 73.33% on 30 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 106, corpus b8124db4b27e, sample root bbc268e4434d.
- Registered 2026-12-03. Canonical and active since 2026-12-03 (10:09:04 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/765 (saved beside this file as `node-record.json`).

## The package

- Package file: r1060401-real-c6-EVENT_OUTCOME_RESOLUTION.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: d4648d39d6f09d00089b7688cd9bc64abf3248443e3ff12dff003c81f78ef4aa.
- Registered at https://tga1.zkasuran.dev/_pkg/d4648d39d6f09d00089b7688cd9bc64abf3248443e3ff12dff003c81f78ef4aa.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_event_outcome_resolution_d4648d39/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c6. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
