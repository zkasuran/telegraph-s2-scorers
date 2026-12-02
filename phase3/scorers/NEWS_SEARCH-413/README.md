# NEWS_SEARCH scorer, registration 413 (phase 3)

Intent NEWS_SEARCH (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family NEWS_SEARCH.

Check it: `python3 verify_phase3.py --id 413` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for NEWS_SEARCH at 75.86% on 29 pairs (floor 70%, corpus e160c4582a4d)
- Result: 22 of 29 pairs = 75.86% on the node's hidden sample (95% interval 58% to 88%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 5.9 points above it.
- Sample: seed epoch 92, corpus e160c4582a4d, sample root 6905b0d260a5.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (08:29:01 UTC). Status when this folder was written (2026-12-02 15:51 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/413 (saved beside this file as `node-record.json`).

## The package

- File on our laptop: r1-NEWS_SEARCH.safetensors, 12.6 MB.
- Registered keccak256: 3f7df081948f8d650bc03af86a5d9c1bdf3a8096579f44d8b038ade3a6988473.
- Registered at https://tga1.zkasuran.dev/_pkg/3f7df081948f8d650bc03af86a5d9c1bdf3a8096579f44d8b038ade3a6988473.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_news_search_3f7df081/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (29 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
