# API_HEALTH_CHECK scorer, registration 885 (phase 4)

Intent API_HEALTH_CHECK (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family API_HEALTH_CHECK.

Check it: `python3 verify_phase4.py --id 885` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for API_HEALTH_CHECK at 27 of 30 pairs, beating the foundation (its own score, no adapter) at 24 of 30 (margin 2 pairs, corpus c2489e4bcac4)
- Result: 27 of 30 pairs = 90.00% on the node's hidden sample (95% interval 74% to 96%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 80.00% on 30 pairs. This scorer reached 90.00% on 30 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 129, corpus c2489e4bcac4, sample root 755efd0086df.
- Registered 2026-12-06. Canonical and active since 2026-12-06 (16:26:49 UTC). Status when this folder was written (2026-12-10 09:13 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-10 at 16:42:27 UTC.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/885 (saved beside this file as `node-record.json`).

## The package

- Package file: TA1-synth-g1a-API_HEALTH_CHECK.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 06ab6b758a2ee951fbe2989710557675e96631338a33b0625b3465b913f0da7c.
- Registered at https://tga1.zkasuran.dev/_pkg/06ab6b758a2ee951fbe2989710557675e96631338a33b0625b3465b913f0da7c.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_api_health_check_06ab6b75/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter synth-g1a, a generalist for all Intents, trained on 1,300 pairs from the synth pair set for 2 epochs. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
