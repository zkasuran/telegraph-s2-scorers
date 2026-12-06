# ONCHAIN_METRIC_VERIFY scorer, registration 759 (phase 3)

Intent ONCHAIN_METRIC_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family ONCHAIN_METRIC_VERIFY.

Check it: `python3 verify_phase3.py --id 759` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for ONCHAIN_METRIC_VERIFY at 76.00% on 25 pairs (floor 70%, corpus e8c97ba5e577)
- Result: 19 of 25 pairs = 76.00% on the node's hidden sample (95% interval 57% to 88%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 6.0 points above it.
- Sample: seed epoch 106, corpus e8c97ba5e577, sample root fc3329d0fed1.
- Registered 2026-12-03. Canonical and active since 2026-12-03 (08:16:56 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/759 (saved beside this file as `node-record.json`).

## The package

- Package file: r1052327-real-c3-ONCHAIN_METRIC_VERIFY.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 70f6c7c6349cdea049b534afc5a99750f95c814c4cd2f65835de335bd0de8774.
- Registered at https://tga1.zkasuran.dev/_pkg/70f6c7c6349cdea049b534afc5a99750f95c814c4cd2f65835de335bd0de8774.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_onchain_metric_verify_70f6c7c6/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c3. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (25 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
