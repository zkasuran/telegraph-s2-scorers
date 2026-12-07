# WEATHER_FORECAST scorer, registration 980 (phase 4)

Intent WEATHER_FORECAST (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family WEATHER_FORECAST.

Check it: `python3 verify_phase4.py --id 980` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for WEATHER_FORECAST at 24 of 30 pairs, beating the foundation (its own score, no adapter) at 21 of 30 (margin 2 pairs, corpus 689c1b0a8e79)
- Result: 24 of 30 pairs = 80.00% on the node's hidden sample (95% interval 63% to 90%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 70.00% on 30 pairs. This scorer reached 80.00% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 132, corpus 689c1b0a8e79, sample root ff723fbf390a.
- Registered 2026-12-06. Canonical and active since 2026-12-06 (22:10:00 UTC). Status when this folder was written (2026-12-07 22:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/980 (saved beside this file as `node-record.json`).

## The package

- Package file: B2-synth-g3b-e4-WEATHER_FORECAST.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 33bb4a2ff50f26a6da9069028a305b43cbb0bfe30ca7e7b0aec5e71a674c3926.
- Registered at https://tga1.zkasuran.dev/_pkg/33bb4a2ff50f26a6da9069028a305b43cbb0bfe30ca7e7b0aec5e71a674c3926.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_weather_forecast_33bb4a2f/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
