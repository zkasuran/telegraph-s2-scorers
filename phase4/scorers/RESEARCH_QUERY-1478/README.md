# RESEARCH_QUERY scorer, registration 1478 (phase 4)

Intent RESEARCH_QUERY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family RESEARCH_QUERY.

Check it: `python3 verify_phase4.py --id 1478` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for RESEARCH_QUERY at 25 of 30 pairs, beating the foundation (its own score, no adapter) at 22 of 30 (margin 2 pairs, corpus 7ea9e829b5c6)
- Result: 25 of 30 pairs = 83.33% on the node's hidden sample (95% interval 66% to 93%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 73.33% on 30 pairs. This scorer reached 83.33% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 200, corpus 7ea9e829b5c6, sample root fd7e4def9f78.
- Registered 2026-12-16. Canonical and active since 2026-12-16 (13:15:46 UTC). Status when this folder was written (2026-12-17 07:15 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1478 (saved beside this file as `node-record.json`).

## The package

- Package file: A1604-bag2-RESEARCH_QUERY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 66aad2f3c0c946e78b6216df43dbac5e8eeb55bbbe3ed2f1c444400f6c41f147.
- Registered at https://tga1.zkasuran.dev/_pkg/66aad2f3c0c946e78b6216df43dbac5e8eeb55bbbe3ed2f1c444400f6c41f147.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_research_query_66aad2f3/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
