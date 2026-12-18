# MEDIA_FORENSIC_VERIFY scorer, registration 1486 (phase 4)

Intent MEDIA_FORENSIC_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family MEDIA_FORENSIC_VERIFY.

Check it: `python3 verify_phase4.py --id 1486` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for MEDIA_FORENSIC_VERIFY at 18 of 25 pairs, beating the foundation (its own score, no adapter) at 15 of 25 (margin 2 pairs, corpus a7cdab2c3fb7)
- Result: 18 of 25 pairs = 72.00% on the node's hidden sample (95% interval 52% to 86%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 60.00% on 25 pairs. This scorer reached 72.00% on 25 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 209, corpus a7cdab2c3fb7, sample root d5bfaecd45d2.
- Registered 2026-12-17. Canonical and active since 2026-12-17 (13:10:06 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1486 (saved beside this file as `node-record.json`).

## The package

- Package file: A1709-bag4-MEDIA_FORENSIC_VERIFY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 45fc4454d945cc874560eb1dbee2eb53c4621a1b433597d545d00fb5f0ef094b.
- Registered at https://tga1.zkasuran.dev/_pkg/45fc4454d945cc874560eb1dbee2eb53c4621a1b433597d545d00fb5f0ef094b.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_media_forensic_verify_45fc4454/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (25 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
