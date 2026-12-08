# SMART_CONTRACT_AUDIT scorer, registration 939 (phase 4)

Intent SMART_CONTRACT_AUDIT (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SMART_CONTRACT_AUDIT.

Check it: `python3 verify_phase4.py --id 939` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for SMART_CONTRACT_AUDIT at 27 of 29 pairs, beating the foundation (its own score, no adapter) at 23 of 29 (margin 2 pairs, corpus 6a65ace8b284)
- Result: 27 of 29 pairs = 93.10% on the node's hidden sample (95% interval 78% to 98%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 79.31% on 29 pairs. This scorer reached 93.10% on 29 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 129, corpus 6a65ace8b284, sample root af3e81477b8f.
- Registered 2026-12-06. Canonical and active since 2026-12-06 (13:31:56 UTC). Status when this folder was written (2026-12-08 13:43 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/939 (saved beside this file as `node-record.json`).

## The package

- Package file: TA2-synth-g1a-SMART_CONTRACT_AUDIT.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 86e339ee56dee3301ee5bbc23c4b38c0c578d337420a86f15583882920e3380f.
- Registered at https://tga1.zkasuran.dev/_pkg/86e339ee56dee3301ee5bbc23c4b38c0c578d337420a86f15583882920e3380f.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_smart_contract_audit_86e339ee/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter synth-g1a, a generalist for all Intents, trained on 1,300 pairs from the synth pair set for 2 epochs. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (29 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
