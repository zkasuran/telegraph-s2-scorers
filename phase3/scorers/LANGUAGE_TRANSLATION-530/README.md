# LANGUAGE_TRANSLATION scorer, registration 530 (phase 3)

Intent LANGUAGE_TRANSLATION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family LANGUAGE_TRANSLATION.

Check it: `python3 verify_phase3.py --id 530` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for LANGUAGE_TRANSLATION at 96.30% vs incumbent 405 at 74.07% (margin 2.00 points, 27 pairs, corpus 7739ae24db53)
- Result: 26 of 27 pairs = 96.30% on the node's hidden sample (95% interval 82% to 99%).
- Won against the incumbent, registration 405 (another wallet's scorer), which scored 74.07% on 27 pairs. This scorer reached 96.30% on 27 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 95, corpus 7739ae24db53, sample root d81e1abdaf50.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (22:38:10 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:05 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/530 (saved beside this file as `node-record.json`).

## The package

- Package file: f3-real-v4b-LANGUAGE_TRANSLATION.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 4614702fee24127a765e009df236693aed6d5be0ff08bbaad39b9dff05ad664a.
- Registered at https://tga1.zkasuran.dev/_pkg/4614702fee24127a765e009df236693aed6d5be0ff08bbaad39b9dff05ad664a.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_language_translation_4614702f/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v4b. Warm start chain, newest first: real-v4b, then real-v4, then real-v3, then real-v2, then real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (27 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
