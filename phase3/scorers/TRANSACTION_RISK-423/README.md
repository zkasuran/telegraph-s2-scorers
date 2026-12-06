# TRANSACTION_RISK scorer, registration 423 (phase 3)

Intent TRANSACTION_RISK (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family TRANSACTION_RISK.

Check it: `python3 verify_phase3.py --id 423` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for TRANSACTION_RISK at 90.00% vs incumbent 421 at 75.00% (margin 2.00 points, 20 pairs, corpus fbd13bf4712e)
- Result: 18 of 20 pairs = 90.00% on the node's hidden sample (95% interval 70% to 97%).
- Won against the incumbent, registration 421 (our own earlier scorer for this Intent), which scored 75.00% on 20 pairs. This scorer reached 90.00% on 20 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 93, corpus fbd13bf4712e, sample root e6181fcfddfa.
- Registered 2026-12-01. Canonical and active since 2026-12-01 (12:17:26 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/423 (saved beside this file as `node-record.json`).

## The package

- Package file: r1-TRANSACTION_RISK.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 7cfa796280963f3acf92cf116c9a6af58f150ab240094eb8d55fee9e34027f97.
- Registered at https://tga1.zkasuran.dev/_pkg/7cfa796280963f3acf92cf116c9a6af58f150ab240094eb8d55fee9e34027f97.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_transaction_risk_7cfa7962/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-v1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (20 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
