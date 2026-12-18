# INVOICE_LEDGER_RECONCILE scorer, registration 1442 (phase 4)

Intent INVOICE_LEDGER_RECONCILE (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family INVOICE_LEDGER_RECONCILE.

Check it: `python3 verify_phase4.py --id 1442` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for INVOICE_LEDGER_RECONCILE at 15 of 21 pairs, beating the foundation (its own score, no adapter) at 12 of 21 (margin 2 pairs, corpus a4061b871e9f)
- Result: 15 of 21 pairs = 71.43% on the node's hidden sample (95% interval 50% to 86%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 57.14% on 21 pairs. This scorer reached 71.43% on 21 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 197, corpus a4061b871e9f, sample root 2c3cb008d053.
- Registered 2026-12-15. Canonical and active since 2026-12-16 (04:05:29 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1442 (saved beside this file as `node-record.json`).

## The package

- Package file: R9-RE1259-INVOICE_LEDGER_RECONCILE.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 3a6a5ebbfdf245c460c7692c455651e0f1bb694d35488ab2a02ab7ed6ce74b9b.
- Registered at https://tga1.zkasuran.dev/_pkg/3a6a5ebbfdf245c460c7692c455651e0f1bb694d35488ab2a02ab7ed6ce74b9b.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_invoice_ledger_reconcile_3a6a5ebb/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (21 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
