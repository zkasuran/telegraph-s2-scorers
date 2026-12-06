# CORPORATE_REGISTRY_LOOKUP scorer, registration 665 (phase 3)

Intent CORPORATE_REGISTRY_LOOKUP (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family CORPORATE_REGISTRY_LOOKUP.

Check it: `python3 verify_phase3.py --id 665` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for CORPORATE_REGISTRY_LOOKUP at 83.33% vs incumbent 316 at 80.00% (margin 2.00 points, 30 pairs, corpus 4986cd1af03c)
- Result: 25 of 30 pairs = 83.33% on the node's hidden sample (95% interval 66% to 93%).
- Won against the incumbent, registration 316 (another wallet's scorer), which scored 80.00% on 30 pairs. This scorer reached 83.33% on 30 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 100, corpus 4986cd1af03c, sample root 2d47cb01c427.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (19:14:51 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/665 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000938-real-c5-CORPORATE_REGISTRY_LOOKUP.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 7336e68f2599f3870a2dd92bbbdef06282f5439b256a0933a7374adb324779ba.
- Registered at https://tga1.zkasuran.dev/_pkg/7336e68f2599f3870a2dd92bbbdef06282f5439b256a0933a7374adb324779ba.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_corporate_registry_lookup_7336e68f/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c5. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
