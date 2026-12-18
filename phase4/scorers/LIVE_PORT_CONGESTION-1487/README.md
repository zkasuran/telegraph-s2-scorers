# LIVE_PORT_CONGESTION scorer, registration 1487 (phase 4)

Intent LIVE_PORT_CONGESTION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family LIVE_PORT_CONGESTION.

Check it: `python3 verify_phase4.py --id 1487` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for LIVE_PORT_CONGESTION at 23 of 23 pairs, beating the foundation (its own score, no adapter) at 17 of 23 (margin 2 pairs, corpus 9c6ab6ec301b)
- Result: 23 of 23 pairs = 100.00% on the node's hidden sample (95% interval 86% to 100%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 73.91% on 23 pairs. This scorer reached 100.00% on 23 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 209, corpus 9c6ab6ec301b, sample root 6fc2879c3bc6.
- Registered 2026-12-17. Canonical and active since 2026-12-17 (13:13:37 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1487 (saved beside this file as `node-record.json`).

## The package

- Package file: A1709-bag4-LIVE_PORT_CONGESTION.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 7a4c71f978af49b3ab05dfe666a434ccf4c4bb1b662934886800da30e3dfeccb.
- Registered at https://tga1.zkasuran.dev/_pkg/7a4c71f978af49b3ab05dfe666a434ccf4c4bb1b662934886800da30e3dfeccb.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_live_port_congestion_7a4c71f9/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (23 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
