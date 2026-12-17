# ROUTE_ETA scorer, registration 1102 (phase 4)

Intent ROUTE_ETA (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family ROUTE_ETA.

Check it: `python3 verify_phase4.py --id 1102` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for ROUTE_ETA at 19 of 29 pairs, beating the foundation (its own score, no adapter) at 14 of 29 (margin 2 pairs, corpus e2bbda4109e1)
- Result: 19 of 29 pairs = 65.52% on the node's hidden sample (95% interval 47% to 80%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 48.28% on 29 pairs. This scorer reached 65.52% on 29 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 138, corpus e2bbda4109e1, sample root 5d2d887ffdf4.
- Registered 2026-12-07. Canonical and active since 2026-12-08 (03:27:19 UTC). Status when this folder was written (2026-12-17 07:15 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1102 (saved beside this file as `node-record.json`).

## The package

- Package file: R6-s345-ROUTE_ETA.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 98fc23e7b426440567691f29ea3fdfbc24b1ef49026a2f217e4b31c4dc2701c1.
- Registered at https://tga1.zkasuran.dev/_pkg/98fc23e7b426440567691f29ea3fdfbc24b1ef49026a2f217e4b31c4dc2701c1.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_route_eta_98fc23e7/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (29 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
