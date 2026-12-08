# WALLET_BALANCE_CHECK scorer, registration 965 (phase 4)

Intent WALLET_BALANCE_CHECK (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family WALLET_BALANCE_CHECK.

Check it: `python3 verify_phase4.py --id 965` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for WALLET_BALANCE_CHECK at 21 of 25 pairs, beating the foundation (its own score, no adapter) at 14 of 25 (margin 2 pairs, corpus 490f5632372d)
- Result: 21 of 25 pairs = 84.00% on the node's hidden sample (95% interval 65% to 94%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 56.00% on 25 pairs. This scorer reached 84.00% on 25 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 130, corpus 490f5632372d, sample root 9bc76093af70.
- Registered 2026-12-06. Canonical and active since 2026-12-06 (19:53:10 UTC). Status when this folder was written (2026-12-08 05:14 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/965 (saved beside this file as `node-record.json`).

## The package

- Package file: TA2-synth-g1a-WALLET_BALANCE_CHECK.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: ad68e8a8f0e42d1362347697bbbcf3730a284706b28320d680f9b485d1e9ea5f.
- Registered at https://tga1.zkasuran.dev/_pkg/ad68e8a8f0e42d1362347697bbbcf3730a284706b28320d680f9b485d1e9ea5f.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_wallet_balance_check_ad68e8a8/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter synth-g1a, a generalist for all Intents, trained on 1,300 pairs from the synth pair set for 2 epochs. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (25 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
