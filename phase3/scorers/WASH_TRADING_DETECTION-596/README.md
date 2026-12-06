# WASH_TRADING_DETECTION scorer, registration 596 (phase 3)

Intent WASH_TRADING_DETECTION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family WASH_TRADING_DETECTION.

Check it: `python3 verify_phase3.py --id 596` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for WASH_TRADING_DETECTION at 100.00% on 30 pairs (floor 70%, corpus a79dddd3b165)
- Result: 30 of 30 pairs = 100.00% on the node's hidden sample (95% interval 89% to 100%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 30.0 points above it.
- Sample: seed epoch 97, corpus a79dddd3b165, sample root 9cde815d78e5.
- Registered 2026-12-01. Canonical and active since 2026-12-02 (04:30:06 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/596 (saved beside this file as `node-record.json`).

## The package

- Package file: h1-real-v6-WASH_TRADING_DETECTION.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 6da4bcdbd5052427093c1c06927a5a3cb18b14db0e40b1bee74887f04da377c9.
- Registered at https://tga1.zkasuran.dev/_pkg/6da4bcdbd5052427093c1c06927a5a3cb18b14db0e40b1bee74887f04da377c9.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_wash_trading_detection_6da4bcdb/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v6. Warm start chain, newest first: real-v6, then real-v4b, then real-v4, then real-v3, then real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
