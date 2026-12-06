# SENTIMENT_ANALYSIS scorer, registration 409 (phase 3)

Intent SENTIMENT_ANALYSIS (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SENTIMENT_ANALYSIS.

Check it: `python3 verify_phase3.py --id 409` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for SENTIMENT_ANALYSIS at 93.33% vs incumbent 346 at 90.00% (margin 2.00 points, 30 pairs, corpus 96e0faf81ea7)
- Result: 28 of 30 pairs = 93.33% on the node's hidden sample (95% interval 79% to 98%).
- Won against the incumbent, registration 346 (another wallet's scorer), which scored 90.00% on 30 pairs. This scorer reached 93.33% on 30 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 92, corpus 96e0faf81ea7, sample root 509a3ea3e273.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (08:20:29 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/409 (saved beside this file as `node-record.json`).

## The package

- Package file: name not recorded. The registered bytes are at the URL below.
- Registered keccak256: f4e47fd28bcc1bd7a0202e59dfd84137c2653803f4e38fe01479990e4c627b53.
- Registered at https://tga1.zkasuran.dev/_pkg/f4e47fd28bcc1bd7a0202e59dfd84137c2653803f4e38fe01479990e4c627b53.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_sentiment_analysis_f4e47fd2/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter sent-g4b, a single-family specialist trained on public sentiment data. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
