# VESSEL_TELEMETRY_VERIFY scorer, registration 1103 (phase 4)

Intent VESSEL_TELEMETRY_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family VESSEL_TELEMETRY_VERIFY.

Check it: `python3 verify_phase4.py --id 1103` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for VESSEL_TELEMETRY_VERIFY at 15 of 16 pairs, beating the foundation (its own score, no adapter) at 11 of 16 (margin 2 pairs, corpus ecaa5e6b64fd)
- Result: 15 of 16 pairs = 93.75% on the node's hidden sample (95% interval 72% to 99%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 68.75% on 16 pairs. This scorer reached 93.75% on 16 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 138, corpus ecaa5e6b64fd, sample root 3c17fa04b1ff.
- Registered 2026-12-07. Canonical and active since 2026-12-08 (03:43:31 UTC). Status when this folder was written (2026-12-17 07:15 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1103 (saved beside this file as `node-record.json`).

## The package

- Package file: R6-s345-VESSEL_TELEMETRY_VERIFY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 66c8a99452db9007bd5f46ecd90591613a42110f1224b6401d3273e94f28d4c9.
- Registered at https://tga1.zkasuran.dev/_pkg/66c8a99452db9007bd5f46ecd90591613a42110f1224b6401d3273e94f28d4c9.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_vessel_telemetry_verify_66c8a994/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (16 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
