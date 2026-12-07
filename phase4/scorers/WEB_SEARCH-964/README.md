# WEB_SEARCH scorer, registration 964 (phase 4)

Intent WEB_SEARCH (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family WEB_SEARCH.

Check it: `python3 verify_phase4.py --id 964` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for WEB_SEARCH at 25 of 30 pairs, beating the foundation (its own score, no adapter) at 21 of 30 (margin 2 pairs, corpus 284bea2a8e5a)
- Result: 25 of 30 pairs = 83.33% on the node's hidden sample (95% interval 66% to 93%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 70.00% on 30 pairs. This scorer reached 83.33% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 130, corpus 284bea2a8e5a, sample root a3cabb22120b.
- Registered 2026-12-06. Canonical and active since 2026-12-06 (19:47:19 UTC). Status when this folder was written (2026-12-07 10:56 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/964 (saved beside this file as `node-record.json`).

## The package

- Package file: TA2-synth-g1a-WEB_SEARCH.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 9b5dc1f0410066ec2265b49edb6192d50867ea47cf6b8ec69dd1d87f80aeed80.
- Registered at https://tga1.zkasuran.dev/_pkg/9b5dc1f0410066ec2265b49edb6192d50867ea47cf6b8ec69dd1d87f80aeed80.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_web_search_9b5dc1f0/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter synth-g1a, a generalist for all Intents, trained on 1,300 pairs from the synth pair set for 2 epochs. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
