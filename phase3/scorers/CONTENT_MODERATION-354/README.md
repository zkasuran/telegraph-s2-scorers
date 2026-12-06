# CONTENT_MODERATION scorer, registration 354 (phase 3)

Intent CONTENT_MODERATION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family CONTENT_MODERATION.

Check it: `python3 verify_phase3.py --id 354` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for CONTENT_MODERATION at 88.89% on 27 pairs (floor 70%, corpus 2d1b61162b03)
- Result: 24 of 27 pairs = 88.89% on the node's hidden sample (95% interval 72% to 96%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 18.9 points above it.
- Sample: seed epoch 91, corpus 2d1b61162b03, sample root e7b552ca3878.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (05:27:14 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:05 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/354 (saved beside this file as `node-record.json`).

## The package

- Package file: name not recorded. The registered bytes are at the URL below.
- Registered keccak256: 54663afc9539561a7768f7bbe99d4bfe1326eed7ba465af03bb2ce7c9e9198b6.
- Registered at https://tga1.zkasuran.dev/_pkg/54663afc9539561a7768f7bbe99d4bfe1326eed7ba465af03bb2ce7c9e9198b6.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_content_moderation_54663afc/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter mod-g3, a single-family specialist trained on public data sets. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (27 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
