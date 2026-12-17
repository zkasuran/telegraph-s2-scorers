# REGULATORY_FILING_MONITOR scorer, registration 1445 (phase 4)

Intent REGULATORY_FILING_MONITOR (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family REGULATORY_FILING_MONITOR.

Check it: `python3 verify_phase4.py --id 1445` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for REGULATORY_FILING_MONITOR at 25 of 26 pairs, beating the foundation (its own score, no adapter) at 23 of 26 (margin 2 pairs, corpus cef83666ee56)
- Result: 25 of 26 pairs = 96.15% on the node's hidden sample (95% interval 81% to 99%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 88.46% on 26 pairs. This scorer reached 96.15% on 26 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 207, corpus cef83666ee56, sample root cf8a644a999b.
- Registered 2026-12-15. Canonical and active since 2026-12-17 (06:37:24 UTC). Status when this folder was written (2026-12-17 07:15 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1445 (saved beside this file as `node-record.json`).

## The package

- Package file: R9-RE1271-REGULATORY_FILING_MONITOR.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 3643fe932c17f6491ba110bfa87405f7c08b0eebe1052aa6087785f446bacee3.
- Registered at https://tga1.zkasuran.dev/_pkg/3643fe932c17f6491ba110bfa87405f7c08b0eebe1052aa6087785f446bacee3.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_regulatory_filing_monitor_3643fe93/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (26 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
