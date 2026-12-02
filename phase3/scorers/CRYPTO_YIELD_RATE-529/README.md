# CRYPTO_YIELD_RATE scorer, registration 529 (phase 3)

Intent CRYPTO_YIELD_RATE (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family CRYPTO_YIELD_RATE.

Check it: `python3 verify_phase3.py --id 529` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for CRYPTO_YIELD_RATE at 73.33% vs incumbent 525 at 70.00% (margin 2.00 points, 30 pairs, corpus 809faaae01fd)
- Result: 22 of 30 pairs = 73.33% on the node's hidden sample (95% interval 56% to 86%).
- Won against the incumbent, registration 525 (our own earlier scorer for this Intent), which scored 70.00% on 30 pairs. This scorer reached 73.33% on 30 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 95, corpus 809faaae01fd, sample root 793c58bb4cde.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (22:33:01 UTC). Status when this folder was written (2026-12-02 16:09 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/529 (saved beside this file as `node-record.json`).

## The package

- File on our laptop: f3-real-v4b-CRYPTO_YIELD_RATE.safetensors, 12.6 MB.
- Registered keccak256: e46d2554fa6dc1c0f2867c98a8e8d1172f979e92bafd4a1b21c176e366d6d990.
- Registered at https://tga1.zkasuran.dev/_pkg/e46d2554fa6dc1c0f2867c98a8e8d1172f979e92bafd4a1b21c176e366d6d990.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_crypto_yield_rate_e46d2554/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v4b. Warm start chain, newest first: real-v4b, then real-v4, then real-v3, then real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
