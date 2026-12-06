# SMART_CONTRACT_AUDIT scorer, registration 668 (phase 3)

Intent SMART_CONTRACT_AUDIT (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SMART_CONTRACT_AUDIT.

Check it: `python3 verify_phase3.py --id 668` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for SMART_CONTRACT_AUDIT at 100.00% vs incumbent 312 at 75.86% (margin 2.00 points, 29 pairs, corpus 6a65ace8b284)
- Result: 29 of 29 pairs = 100.00% on the node's hidden sample (95% interval 88% to 100%).
- Won against the incumbent, registration 312 (another wallet's scorer), which scored 75.86% on 29 pairs. This scorer reached 100.00% on 29 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 100, corpus 6a65ace8b284, sample root 0aa387204871.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (16:16:06 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/668 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000938-real-c5-SMART_CONTRACT_AUDIT.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 8217696fc3d6b007388a3881359d3516c409745a975dfe13d71851799d87a69e.
- Registered at https://tga1.zkasuran.dev/_pkg/8217696fc3d6b007388a3881359d3516c409745a975dfe13d71851799d87a69e.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_smart_contract_audit_8217696f/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c5. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (29 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
