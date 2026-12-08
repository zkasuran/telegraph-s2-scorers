# SENSOR_TELEMETRY_VERIFY scorer, registration 1034 (phase 4)

Intent SENSOR_TELEMETRY_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SENSOR_TELEMETRY_VERIFY.

Check it: `python3 verify_phase4.py --id 1034` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for SENSOR_TELEMETRY_VERIFY at 26 of 30 pairs, beating the foundation (its own score, no adapter) at 18 of 30 (margin 2 pairs, corpus 5b90bd43e6f9)
- Result: 26 of 30 pairs = 86.67% on the node's hidden sample (95% interval 70% to 95%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 60.00% on 30 pairs. This scorer reached 86.67% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 137, corpus 5b90bd43e6f9, sample root 8919374ac515.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (15:00:29 UTC). Status when this folder was written (2026-12-08 05:14 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1034 (saved beside this file as `node-record.json`).

## The package

- Package file: R1B-s34-SENSOR_TELEMETRY_VERIFY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 307bf66b7dfc1a78497069451b488007ed64ac65a2590bccfb5a0586488c3e50.
- Registered at https://tga1.zkasuran.dev/_pkg/307bf66b7dfc1a78497069451b488007ed64ac65a2590bccfb5a0586488c3e50.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_sensor_telemetry_verify_307bf66b/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
