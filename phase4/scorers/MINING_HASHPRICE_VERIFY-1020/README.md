# MINING_HASHPRICE_VERIFY scorer, registration 1020 (phase 4)

Intent MINING_HASHPRICE_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family MINING_HASHPRICE_VERIFY.

Check it: `python3 verify_phase4.py --id 1020` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for MINING_HASHPRICE_VERIFY at 20 of 30 pairs, beating the foundation (its own score, no adapter) at 18 of 30 (margin 2 pairs, corpus fb46f7b56028)
- Result: 20 of 30 pairs = 66.67% on the node's hidden sample (95% interval 49% to 81%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 60.00% on 30 pairs. This scorer reached 66.67% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 136, corpus fb46f7b56028, sample root 1183322b2515.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (06:50:11 UTC). Status when this folder was written (2026-12-07 08:10 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1020 (saved beside this file as `node-record.json`).

## The package

- Package file: R2-s34-MINING_HASHPRICE_VERIFY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 257e00644d86b555c8d29a5336d984b8460b68cee9114410f86548138cbe2e21.
- Registered at https://tga1.zkasuran.dev/_pkg/257e00644d86b555c8d29a5336d984b8460b68cee9114410f86548138cbe2e21.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_mining_hashprice_verify_257e0064/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
