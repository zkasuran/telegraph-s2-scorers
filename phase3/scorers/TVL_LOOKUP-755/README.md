# TVL_LOOKUP scorer, registration 755 (phase 3)

Intent TVL_LOOKUP (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family TVL_LOOKUP.

Check it: `python3 verify_phase3.py --id 755` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for TVL_LOOKUP at 80.00% on 20 pairs (floor 70%, corpus 306e777f0fd9)
- Result: 16 of 20 pairs = 80.00% on the node's hidden sample (95% interval 58% to 92%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 10.0 points above it.
- Sample: seed epoch 106, corpus 306e777f0fd9, sample root f0c761dd03fb.
- Registered 2026-12-03. Canonical and active since 2026-12-03 (08:07:35 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/755 (saved beside this file as `node-record.json`).

## The package

- Package file: r1011124-real-c4-TVL_LOOKUP.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 3d000c7711e83c423975d472cb3c569fd45b3989d3563f6bece8afe43cfae574.
- Registered at https://tga1.zkasuran.dev/_pkg/3d000c7711e83c423975d472cb3c569fd45b3989d3563f6bece8afe43cfae574.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_tvl_lookup_3d000c77/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c4. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (20 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
