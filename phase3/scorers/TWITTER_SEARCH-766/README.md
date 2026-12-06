# TWITTER_SEARCH scorer, registration 766 (phase 3)

Intent TWITTER_SEARCH (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family TWITTER_SEARCH.

Check it: `python3 verify_phase3.py --id 766` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for TWITTER_SEARCH at 72.00% vs incumbent 490 at 68.00% (margin 2.00 points, 25 pairs, corpus 4c53342a5b8e)
- Result: 18 of 25 pairs = 72.00% on the node's hidden sample (95% interval 52% to 86%).
- Won against the incumbent, registration 490 (our own earlier scorer for this Intent), which scored 68.00% on 25 pairs. This scorer reached 72.00% on 25 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 106, corpus 4c53342a5b8e, sample root 15a7da003eb1.
- Registered 2026-12-03. Canonical and active since 2026-12-03 (10:44:34 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/766 (saved beside this file as `node-record.json`).

## The package

- Package file: r1060401-real-c6-TWITTER_SEARCH.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 112b14d5ede904e163d916ce91dbe57afb736c4477d9eb7e18efc33b75797deb.
- Registered at https://tga1.zkasuran.dev/_pkg/112b14d5ede904e163d916ce91dbe57afb736c4477d9eb7e18efc33b75797deb.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_twitter_search_112b14d5/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c6. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (25 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
