# WALLET_BALANCE_CHECK scorer, registration 642 (phase 3)

Intent WALLET_BALANCE_CHECK (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family WALLET_BALANCE_CHECK.

Check it: `python3 verify_phase3.py --id 642` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for WALLET_BALANCE_CHECK at 84.00% on 25 pairs (floor 70%, corpus 490f5632372d)
- Result: 21 of 25 pairs = 84.00% on the node's hidden sample (95% interval 65% to 94%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 14.0 points above it.
- Sample: seed epoch 99, corpus 490f5632372d, sample root 1276a0ca78b8.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (10:16:02 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/642 (saved beside this file as `node-record.json`).

## The package

- Package file: r990313-real-v8-WALLET_BALANCE_CHECK.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 44fc582d9f69e5cb81206864b660bec23499b136b72027da1efeebd54be283c8.
- Registered at https://tga1.zkasuran.dev/_pkg/44fc582d9f69e5cb81206864b660bec23499b136b72027da1efeebd54be283c8.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_wallet_balance_check_44fc582d/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v8. Warm start chain, newest first: real-v8, then real-v7, then real-v6, then real-v4b, then real-v4, then real-v3, then real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (25 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
