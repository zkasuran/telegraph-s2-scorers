# STORM_ALERT scorer, registration 1010 (phase 4)

Intent STORM_ALERT (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family STORM_ALERT.

Check it: `python3 verify_phase4.py --id 1010` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for STORM_ALERT at 25 of 30 pairs, beating the foundation (its own score, no adapter) at 18 of 30 (margin 2 pairs, corpus 68f59cb92cff)
- Result: 25 of 30 pairs = 83.33% on the node's hidden sample (95% interval 66% to 93%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 60.00% on 30 pairs. This scorer reached 83.33% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 135, corpus 68f59cb92cff, sample root 6cacfdaa0f72.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (04:34:11 UTC). Status when this folder was written (2026-12-07 22:53 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1010 (saved beside this file as `node-record.json`).

## The package

- Package file: R1-e3-prod-e5-STORM_ALERT.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 30f90e49cf170c1dbcdf4d4307acf83495cca3ef2c2c0cfdb6c4b5e3f90f7b2a.
- Registered at https://tga1.zkasuran.dev/_pkg/30f90e49cf170c1dbcdf4d4307acf83495cca3ef2c2c0cfdb6c4b5e3f90f7b2a.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_storm_alert_30f90e49/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
