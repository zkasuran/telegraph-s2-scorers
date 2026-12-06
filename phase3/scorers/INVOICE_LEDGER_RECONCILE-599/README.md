# INVOICE_LEDGER_RECONCILE scorer, registration 599 (phase 3)

Intent INVOICE_LEDGER_RECONCILE (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family INVOICE_LEDGER_RECONCILE.

Check it: `python3 verify_phase3.py --id 599` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for INVOICE_LEDGER_RECONCILE at 85.71% on 21 pairs (floor 70%, corpus a4061b871e9f)
- Result: 18 of 21 pairs = 85.71% on the node's hidden sample (95% interval 65% to 95%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 15.7 points above it.
- Sample: seed epoch 97, corpus a4061b871e9f, sample root fd188144624a.
- Registered 2026-12-01. Canonical and active since 2026-12-02 (04:42:19 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/599 (saved beside this file as `node-record.json`).

## The package

- Package file: r972313-real-v7-INVOICE_LEDGER_RECONCILE.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 8836b126069d76e4de378dff9293ad93fb0a9694555e2c173f5b86767fe6fc90.
- Registered at https://tga1.zkasuran.dev/_pkg/8836b126069d76e4de378dff9293ad93fb0a9694555e2c173f5b86767fe6fc90.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_invoice_ledger_reconcile_8836b126/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v7. Warm start chain, newest first: real-v7, then real-v6, then real-v4b, then real-v4, then real-v3, then real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (21 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
