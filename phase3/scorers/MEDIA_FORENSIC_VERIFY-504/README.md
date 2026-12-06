# MEDIA_FORENSIC_VERIFY scorer, registration 504 (phase 3)

Intent MEDIA_FORENSIC_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family MEDIA_FORENSIC_VERIFY.

Check it: `python3 verify_phase3.py --id 504` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for MEDIA_FORENSIC_VERIFY at 80.00% on 25 pairs (floor 70%, corpus a7cdab2c3fb7)
- Result: 20 of 25 pairs = 80.00% on the node's hidden sample (95% interval 61% to 91%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 10.0 points above it.
- Sample: seed epoch 95, corpus a7cdab2c3fb7, sample root ba9758c01458.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (20:25:18 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:05 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/504 (saved beside this file as `node-record.json`).

## The package

- Package file: f1-real-v4-MEDIA_FORENSIC_VERIFY.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: eb82a71f95a27fd8b458d135fcd0300d2ed36a50ba8de1171534c92b073a0840.
- Registered at https://tga1.zkasuran.dev/_pkg/eb82a71f95a27fd8b458d135fcd0300d2ed36a50ba8de1171534c92b073a0840.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_media_forensic_verify_eb82a71f/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v4. Warm start chain, newest first: real-v4, then real-v3, then real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (25 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
