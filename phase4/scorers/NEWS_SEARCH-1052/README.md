# NEWS_SEARCH scorer, registration 1052 (phase 4)

Intent NEWS_SEARCH (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family NEWS_SEARCH.

Check it: `python3 verify_phase4.py --id 1052` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for NEWS_SEARCH at 27 of 30 pairs, beating the foundation (its own score, no adapter) at 24 of 30 (margin 2 pairs, corpus a61ebc347bae)
- Result: 27 of 30 pairs = 90.00% on the node's hidden sample (95% interval 74% to 96%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 80.00% on 30 pairs. This scorer reached 90.00% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 137, corpus a61ebc347bae, sample root 548ac477c507.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (18:01:30 UTC). Status when this folder was written (2026-12-08 13:43 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1052 (saved beside this file as `node-record.json`).

## The package

- Package file: R3-s34-NEWS_SEARCH.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: ce97cbf95445c63bd7fa93a2476de687b537008bf6f965b979cea34d6ec42bc7.
- Registered at https://tga1.zkasuran.dev/_pkg/ce97cbf95445c63bd7fa93a2476de687b537008bf6f965b979cea34d6ec42bc7.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_news_search_ce97cbf9/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
