# CHAT_COMPLETION scorer, registration 411 (phase 3)

Intent CHAT_COMPLETION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family CHAT_COMPLETION.

Check it: `python3 verify_phase3.py --id 411` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for CHAT_COMPLETION at 95.65% on 23 pairs (floor 70%, corpus 71ca5c47dd0f)
- Result: 22 of 23 pairs = 95.65% on the node's hidden sample (95% interval 79% to 99%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 25.7 points above it.
- Sample: seed epoch 92, corpus 71ca5c47dd0f, sample root 10a116cd3f71.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (08:26:13 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/411 (saved beside this file as `node-record.json`).

## The package

- Package file: r1-CHAT_COMPLETION.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: c27d5b153a7df7d675b6f5f14d46f850614d9fcf5d42fb3fe4560ebe3c0d5b05.
- Registered at https://tga1.zkasuran.dev/_pkg/c27d5b153a7df7d675b6f5f14d46f850614d9fcf5d42fb3fe4560ebe3c0d5b05.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_chat_completion_c27d5b15/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (23 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
