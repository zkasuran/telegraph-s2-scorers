# WEB_SEARCH scorer, registration 645 (phase 3)

Intent WEB_SEARCH (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family WEB_SEARCH.

Check it: `python3 verify_phase3.py --id 645` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for WEB_SEARCH at 73.33% on 30 pairs (floor 70%, corpus 284bea2a8e5a)
- Result: 22 of 30 pairs = 73.33% on the node's hidden sample (95% interval 56% to 86%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 3.3 points above it.
- Sample: seed epoch 99, corpus 284bea2a8e5a, sample root a2845f96578f.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (10:35:38 UTC). Status when this folder was written (2026-12-03 03:34 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/645 (saved beside this file as `node-record.json`).

## The package

- File on our laptop: r990337-real-c2-WEB_SEARCH.safetensors, 12.6 MB.
- Registered keccak256: 7a4be8e630c7308452a6a9a39f359bee2b2013a85b11d700802bfe8c599bea5e.
- Registered at https://tga1.zkasuran.dev/_pkg/7a4be8e630c7308452a6a9a39f359bee2b2013a85b11d700802bfe8c599bea5e.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_web_search_7a4be8e6/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c2. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
