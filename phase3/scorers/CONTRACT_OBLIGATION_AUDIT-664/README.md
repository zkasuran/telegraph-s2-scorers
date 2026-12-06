# CONTRACT_OBLIGATION_AUDIT scorer, registration 664 (phase 3)

Intent CONTRACT_OBLIGATION_AUDIT (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family CONTRACT_OBLIGATION_AUDIT.

Check it: `python3 verify_phase3.py --id 664` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for CONTRACT_OBLIGATION_AUDIT at 96.55% vs incumbent 349 at 89.66% (margin 2.00 points, 29 pairs, corpus 5dcf1803f8e1)
- Result: 28 of 29 pairs = 96.55% on the node's hidden sample (95% interval 83% to 99%).
- Won against the incumbent, registration 349 (another wallet's scorer), which scored 89.66% on 29 pairs. This scorer reached 96.55% on 29 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 100, corpus 5dcf1803f8e1, sample root d294c78528d8.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (14:22:47 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/664 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000938-real-c5-CONTRACT_OBLIGATION_AUDIT.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 35b6895dbf4a8ecb5f746356d2d0963f776f25e4a93f7508b82447506a0bf770.
- Registered at https://tga1.zkasuran.dev/_pkg/35b6895dbf4a8ecb5f746356d2d0963f776f25e4a93f7508b82447506a0bf770.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_contract_obligation_audit_35b6895d/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c5. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (29 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
