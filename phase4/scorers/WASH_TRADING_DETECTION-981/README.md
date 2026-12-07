# WASH_TRADING_DETECTION scorer, registration 981 (phase 4)

Intent WASH_TRADING_DETECTION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family WASH_TRADING_DETECTION.

Check it: `python3 verify_phase4.py --id 981` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for WASH_TRADING_DETECTION at 27 of 30 pairs, beating the foundation (its own score, no adapter) at 23 of 30 (margin 2 pairs, corpus a79dddd3b165)
- Result: 27 of 30 pairs = 90.00% on the node's hidden sample (95% interval 74% to 96%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 76.67% on 30 pairs. This scorer reached 90.00% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 132, corpus a79dddd3b165, sample root 1b0e34ea19f3.
- Registered 2026-12-06. Canonical and active since 2026-12-07 (05:16:30 UTC). Status when this folder was written (2026-12-07 08:10 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/981 (saved beside this file as `node-record.json`).

## The package

- Package file: B2-synth-g3b-e4-WASH_TRADING_DETECTION.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 079a82ca326244a568b0d3ba9fb6e2bd28c2dc61d8522dd019efed34b2410ee4.
- Registered at https://tga1.zkasuran.dev/_pkg/079a82ca326244a568b0d3ba9fb6e2bd28c2dc61d8522dd019efed34b2410ee4.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_wash_trading_detection_079a82ca/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
