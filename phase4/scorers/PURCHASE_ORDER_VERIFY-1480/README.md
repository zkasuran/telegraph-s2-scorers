# PURCHASE_ORDER_VERIFY scorer, registration 1480 (phase 4)

Intent PURCHASE_ORDER_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family PURCHASE_ORDER_VERIFY.

Check it: `python3 verify_phase4.py --id 1480` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for PURCHASE_ORDER_VERIFY at 21 of 21 pairs, beating the foundation (its own score, no adapter) at 18 of 21 (margin 2 pairs, corpus 1778d658d86a)
- Result: 21 of 21 pairs = 100.00% on the node's hidden sample (95% interval 84% to 100%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 85.71% on 21 pairs. This scorer reached 100.00% on 21 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 200, corpus 1778d658d86a, sample root b60fd93e65a4.
- Registered 2026-12-16. Canonical and active since 2026-12-16 (13:10:19 UTC). Status when this folder was written (2026-12-18 01:08 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1480 (saved beside this file as `node-record.json`).

## The package

- Package file: A1604-bag2-PURCHASE_ORDER_VERIFY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 91600426f64f8be97db802259160379029a4c2617af2549af716bb9935ec114c.
- Registered at https://tga1.zkasuran.dev/_pkg/91600426f64f8be97db802259160379029a4c2617af2549af716bb9935ec114c.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_purchase_order_verify_91600426/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (21 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
