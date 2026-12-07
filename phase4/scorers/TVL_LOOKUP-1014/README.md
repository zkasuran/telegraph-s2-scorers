# TVL_LOOKUP scorer, registration 1014 (phase 4)

Intent TVL_LOOKUP (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family TVL_LOOKUP.

Check it: `python3 verify_phase4.py --id 1014` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for TVL_LOOKUP at 17 of 20 pairs, beating the foundation (its own score, no adapter) at 11 of 20 (margin 2 pairs, corpus 306e777f0fd9)
- Result: 17 of 20 pairs = 85.00% on the node's hidden sample (95% interval 64% to 95%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 55.00% on 20 pairs. This scorer reached 85.00% on 20 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 135, corpus 306e777f0fd9, sample root ac7ec08f6a77.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (03:57:09 UTC). Status when this folder was written (2026-12-07 14:39 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1014 (saved beside this file as `node-record.json`).

## The package

- Package file: R1-e3-prod-e5-TVL_LOOKUP.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 6626e2aec75806cca64520628cf8ba0f9850533cc5b87bcc93504adcf0acf48b.
- Registered at https://tga1.zkasuran.dev/_pkg/6626e2aec75806cca64520628cf8ba0f9850533cc5b87bcc93504adcf0acf48b.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_tvl_lookup_6626e2ae/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (20 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
