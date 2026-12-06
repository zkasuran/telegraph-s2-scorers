# GAS_PRICE scorer, registration 695 (phase 3)

Intent GAS_PRICE (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family GAS_PRICE.

Check it: `python3 verify_phase3.py --id 695` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for GAS_PRICE at 84.62% on 26 pairs (floor 70%, corpus 4e9dbba8f9fc)
- Result: 22 of 26 pairs = 84.62% on the node's hidden sample (95% interval 66% to 94%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 14.6 points above it.
- Sample: seed epoch 101, corpus 4e9dbba8f9fc, sample root 7452fdab131a.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (18:54:26 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:05 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/695 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000938-real-c5-GAS_PRICE.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: ee7a83e41a2991d30fb9f7ef4776c47a67140e088de9aebc7835845952ce95ff.
- Registered at https://tga1.zkasuran.dev/_pkg/ee7a83e41a2991d30fb9f7ef4776c47a67140e088de9aebc7835845952ce95ff.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_gas_price_ee7a83e4/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c5. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (26 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
