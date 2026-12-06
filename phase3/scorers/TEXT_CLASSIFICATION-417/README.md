# TEXT_CLASSIFICATION scorer, registration 417 (phase 3)

Intent TEXT_CLASSIFICATION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family TEXT_CLASSIFICATION.

Check it: `python3 verify_phase3.py --id 417` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for TEXT_CLASSIFICATION at 82.61% on 23 pairs (floor 70%, corpus 3e2781499c97)
- Result: 19 of 23 pairs = 82.61% on the node's hidden sample (95% interval 63% to 93%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 12.6 points above it.
- Sample: seed epoch 92, corpus 3e2781499c97, sample root 0096a78a0ac7.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (08:46:58 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/417 (saved beside this file as `node-record.json`).

## The package

- Package file: g1-TEXT_CLASSIFICATION.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 81d158cef440666e38e1469465752127cd376ce15bc992ca7517d250cded72c6.
- Registered at https://tga1.zkasuran.dev/_pkg/81d158cef440666e38e1469465752127cd376ce15bc992ca7517d250cded72c6.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_text_classification_81d158ce/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter gen-v1, a generalist trained on public data sets and synthetic pairs (the clean root of the lineage). Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (23 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
