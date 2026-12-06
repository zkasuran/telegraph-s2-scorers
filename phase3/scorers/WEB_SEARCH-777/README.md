# WEB_SEARCH scorer, registration 777 (phase 3)

Intent WEB_SEARCH (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family WEB_SEARCH.

Check it: `python3 verify_phase3.py --id 777` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for WEB_SEARCH at 70.00% vs incumbent 645 at 63.33% (margin 2.00 points, 30 pairs, corpus 284bea2a8e5a)
- Result: 21 of 30 pairs = 70.00% on the node's hidden sample (95% interval 52% to 83%).
- Won against the incumbent, registration 645 (our own earlier scorer for this Intent), which scored 63.33% on 30 pairs. This scorer reached 70.00% on 30 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 106, corpus 284bea2a8e5a, sample root da05dec2de1c.
- Registered 2026-12-03. Canonical and active since 2026-12-03 (11:17:18 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:05 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/777 (saved beside this file as `node-record.json`).

## The package

- Package file: r1060439-real-c6-WEB_SEARCH.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: ba1fa1450ec3787bf5c87470b4dae30bcbe1f58b22cb8a246f47160631197a0c.
- Registered at https://tga1.zkasuran.dev/_pkg/ba1fa1450ec3787bf5c87470b4dae30bcbe1f58b22cb8a246f47160631197a0c.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_web_search_ba1fa145/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c6. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
