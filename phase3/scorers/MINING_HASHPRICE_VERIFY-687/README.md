# MINING_HASHPRICE_VERIFY scorer, registration 687 (phase 3)

Intent MINING_HASHPRICE_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family MINING_HASHPRICE_VERIFY.

Check it: `python3 verify_phase3.py --id 687` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for MINING_HASHPRICE_VERIFY at 70.00% on 30 pairs (floor 70%, corpus fb46f7b56028)
- Result: 21 of 30 pairs = 70.00% on the node's hidden sample (95% interval 52% to 83%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 0.0 points above it.
- Sample: seed epoch 100, corpus fb46f7b56028, sample root 1520467a729e.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (17:09:33 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/687 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000938-real-c5-MINING_HASHPRICE_VERIFY.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: b92ae8ac4ab85b87ff2ab1717a39bc9bdcd01a5f58129361e0e9c7bd57a85565.
- Registered at https://tga1.zkasuran.dev/_pkg/b92ae8ac4ab85b87ff2ab1717a39bc9bdcd01a5f58129361e0e9c7bd57a85565.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_mining_hashprice_verify_b92ae8ac/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c5. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
