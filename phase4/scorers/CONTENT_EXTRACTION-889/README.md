# CONTENT_EXTRACTION scorer, registration 889 (phase 4)

Intent CONTENT_EXTRACTION (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family CONTENT_EXTRACTION.

Check it: `python3 verify_phase4.py --id 889` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for CONTENT_EXTRACTION at 22 of 22 pairs, beating the foundation (its own score, no adapter) at 18 of 22 (margin 2 pairs, corpus 3692ee837381)
- Result: 22 of 22 pairs = 100.00% on the node's hidden sample (95% interval 85% to 100%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 81.82% on 22 pairs. This scorer reached 100.00% on 22 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 129, corpus 3692ee837381, sample root ac9256f4336e.
- Registered 2026-12-06. Canonical and active since 2026-12-06 (16:35:30 UTC). Status when this folder was written (2026-12-07 10:56 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/889 (saved beside this file as `node-record.json`).

## The package

- Package file: TA1-synth-g1a-CONTENT_EXTRACTION.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: f6c695615ac40bd9669e19caf2f7a3f0ce76ce170e38b9bd7f2b1cd2550a9891.
- Registered at https://tga1.zkasuran.dev/_pkg/f6c695615ac40bd9669e19caf2f7a3f0ce76ce170e38b9bd7f2b1cd2550a9891.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_content_extraction_f6c69561/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter synth-g1a, a generalist for all Intents, trained on 1,300 pairs from the synth pair set for 2 epochs. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (22 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
