# QUESTION_ANSWERING scorer, registration 445 (phase 3)

Intent QUESTION_ANSWERING (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family QUESTION_ANSWERING.

Check it: `python3 verify_phase3.py --id 445` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for QUESTION_ANSWERING at 90.00% on 30 pairs (floor 70%, corpus 1afc062161a7)
- Result: 27 of 30 pairs = 90.00% on the node's hidden sample (95% interval 74% to 96%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 20.0 points above it.
- Sample: seed epoch 93, corpus 1afc062161a7, sample root ba9c16addf9a.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (12:57:56 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/445 (saved beside this file as `node-record.json`).

## The package

- Package file: r1-QUESTION_ANSWERING.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 54cff93ce8ba90922be0a09e5fd7cfda1943df15bb5c3f6ef3356dde2b8191b7.
- Registered at https://tga1.zkasuran.dev/_pkg/54cff93ce8ba90922be0a09e5fd7cfda1943df15bb5c3f6ef3356dde2b8191b7.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_question_answering_54cff93c/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
