# CHATBOT_CONVERSATION scorer, registration 360 (phase 3)

Intent CHATBOT_CONVERSATION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family CHATBOT_CONVERSATION.

Check it: `python3 verify_phase3.py --id 360` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for CHATBOT_CONVERSATION at 83.33% on 24 pairs (floor 70%, corpus f7ac5233e5dc)
- Result: 20 of 24 pairs = 83.33% on the node's hidden sample (95% interval 64% to 93%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 13.3 points above it.
- Sample: seed epoch 91, corpus f7ac5233e5dc, sample root 8d05013e029c.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (05:36:43 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/360 (saved beside this file as `node-record.json`).

## The package

- Package file: CHATBOT_CONVERSATION.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 74f8b9a808206886bca03e59d46f4795d66942535a4ae7f5495240b6582c3662.
- Registered at https://tga1.zkasuran.dev/_pkg/74f8b9a808206886bca03e59d46f4795d66942535a4ae7f5495240b6582c3662.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_chatbot_conversation_74f8b9a8/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter zero-lora, the foundation's own head with an all-zero LoRA: nothing was trained. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (24 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
