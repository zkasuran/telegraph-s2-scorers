# URL_SCAN scorer, registration 1110 (phase 4)

Intent URL_SCAN (class hybrid). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family URL_SCAN.

Check it: `python3 verify_phase4.py --id 1110` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for URL_SCAN at 16 of 27 pairs, beating the foundation (its own score, no adapter) at 14 of 27 (margin 2 pairs, corpus 5deeefdf6e9e)
- Result: 16 of 27 pairs = 59.26% on the node's hidden sample (95% interval 41% to 76%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 51.85% on 27 pairs. This scorer reached 59.26% on 27 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 138, corpus 5deeefdf6e9e, sample root c8780373c4a7.
- Registered 2026-12-07. Canonical and active since 2026-12-08 (04:41:56 UTC). Status when this folder was written (2026-12-16 05:59 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1110 (saved beside this file as `node-record.json`).

## The package

- Package file: R6-e3-prod-e5-URL_SCAN.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: e5224126e29fdfd69e1c3a765b45645f605f690c1c1171d4793f9b077b41a429.
- Registered at https://tga1.zkasuran.dev/_pkg/e5224126e29fdfd69e1c3a765b45645f605f690c1c1171d4793f9b077b41a429.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_url_scan_e5224126/runnable).
- Format header of the package: lora-v2, class hybrid, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (27 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
