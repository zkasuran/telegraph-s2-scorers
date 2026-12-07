# URL_SAFE scorer, registration 954 (phase 4)

Intent URL_SAFE (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family URL_SAFE.

Check it: `python3 verify_phase4.py --id 954` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for URL_SAFE at 20 of 23 pairs vs the incumbent (registration 956) at 18 of 23 (margin 2 pairs, corpus ec967c55113e)
- Result: 20 of 23 pairs = 86.96% on the node's hidden sample (95% interval 68% to 96%).
- Won against the incumbent, registration 956 (our own earlier scorer for this Intent), which scored 78.26% on 23 pairs. This scorer reached 86.96% on 23 pairs. The node needs the incumbent's score plus 2 pairs.
- Sample: seed epoch 129, corpus ec967c55113e, sample root dbb2d2568e01.
- Registered 2026-12-06. Canonical and active since 2026-12-06 (10:10:16 UTC). Status when this folder was written (2026-12-07 11:26 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/954 (saved beside this file as `node-record.json`).

## The package

- Package file: TA2-synth-g1a-URL_SAFE.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 52b124821f9f24e44e1b1d80fbf14d25524392065e3bd771be609964752ee984.
- Registered at https://tga1.zkasuran.dev/_pkg/52b124821f9f24e44e1b1d80fbf14d25524392065e3bd771be609964752ee984.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_url_safe_52b12482/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter synth-g1a, a generalist for all Intents, trained on 1,300 pairs from the synth pair set for 2 epochs. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (23 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
