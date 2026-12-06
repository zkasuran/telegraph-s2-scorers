# SANCTIONS_SCREENING_MATCH scorer, registration 780 (phase 3)

Intent SANCTIONS_SCREENING_MATCH (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SANCTIONS_SCREENING_MATCH.

Check it: `python3 verify_phase3.py --id 780` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for SANCTIONS_SCREENING_MATCH at 79.31% vs incumbent 369 at 75.86% (margin 2.00 points, 29 pairs, corpus d018e784093b)
- Result: 23 of 29 pairs = 79.31% on the node's hidden sample (95% interval 62% to 90%).
- Won against the incumbent, registration 369 (another wallet's scorer), which scored 75.86% on 29 pairs. This scorer reached 79.31% on 29 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 107, corpus d018e784093b, sample root 2b6a23e51e39.
- Registered 2026-12-03. Canonical and active since 2026-12-03 (11:42:28 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/780 (saved beside this file as `node-record.json`).

## The package

- Package file: r1070717-real-c6-SANCTIONS_SCREENING_MATCH.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 48dc5cc95f93132ea5eeb1601446ec646fb85903dcc1420950ed2033abf29c5a.
- Registered at https://tga1.zkasuran.dev/_pkg/48dc5cc95f93132ea5eeb1601446ec646fb85903dcc1420950ed2033abf29c5a.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_sanctions_screening_match_48dc5cc9/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c6. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (29 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
