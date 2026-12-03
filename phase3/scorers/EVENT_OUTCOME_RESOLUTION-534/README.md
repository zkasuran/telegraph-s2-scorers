# EVENT_OUTCOME_RESOLUTION scorer, registration 534 (phase 3)

> Integrity flag: the lineage of this adapter holds 1 row(s) of our own uploads for this Intent. See [INTEGRITY.md](../../INTEGRITY.md).

Intent EVENT_OUTCOME_RESOLUTION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family EVENT_OUTCOME_RESOLUTION.

Check it: `python3 verify_phase3.py --id 534` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for EVENT_OUTCOME_RESOLUTION at 80.00% on 30 pairs (floor 70%, corpus b8124db4b27e)
- Result: 24 of 30 pairs = 80.00% on the node's hidden sample (95% interval 63% to 90%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 10.0 points above it.
- Sample: seed epoch 96, corpus b8124db4b27e, sample root d927fc87c6c0.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (23:00:29 UTC). Status when this folder was written (2026-12-03 03:34 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/534 (saved beside this file as `node-record.json`).

## The package

- File on our laptop: f4-real-v4b-EVENT_OUTCOME_RESOLUTION.safetensors, 12.6 MB.
- Registered keccak256: 6759fdf56b3a286c2b60859aeceb48a4dbc494f381a47bb2731b903cfb98744c.
- Registered at https://tga1.zkasuran.dev/_pkg/6759fdf56b3a286c2b60859aeceb48a4dbc494f381a47bb2731b903cfb98744c.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_event_outcome_resolution_6759fdf5/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v4b. Warm start chain, newest first: real-v4b, then real-v4, then real-v3, then real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 1. Read INTEGRITY.md before relying on this result.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
