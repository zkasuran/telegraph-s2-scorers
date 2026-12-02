# TWITTER_SEARCH scorer, registration 490 (phase 3)

> Integrity flag: the lineage of this adapter holds 8 row(s) of our own uploads for this Intent. See [INTEGRITY.md](../../INTEGRITY.md).

Intent TWITTER_SEARCH (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family TWITTER_SEARCH.

Check it: `python3 verify_phase3.py --id 490` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for TWITTER_SEARCH at 76.00% on 25 pairs (floor 70%, corpus 4c53342a5b8e)
- Result: 19 of 25 pairs = 76.00% on the node's hidden sample (95% interval 57% to 88%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 6.0 points above it.
- Sample: seed epoch 94, corpus 4c53342a5b8e, sample root b07f806a4166.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (17:41:03 UTC). Status when this folder was written (2026-12-02 16:25 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/490 (saved beside this file as `node-record.json`).

## The package

- File on our laptop: v3-TWITTER_SEARCH.safetensors, 12.6 MB.
- Registered keccak256: feb4ec61da93354bd112e5f4836fc3ed07d9d8f66e51ceae29a5213baa56ce7c.
- Registered at https://tga1.zkasuran.dev/_pkg/feb4ec61da93354bd112e5f4836fc3ed07d9d8f66e51ceae29a5213baa56ce7c.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_twitter_search_feb4ec61/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v3. Warm start chain, newest first: real-v3, then real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 8. Read INTEGRITY.md before relying on this result.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (25 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
