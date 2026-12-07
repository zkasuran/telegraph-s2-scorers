# DNS_RECORD_LOOKUP scorer, registration 1023 (phase 4)

Intent DNS_RECORD_LOOKUP (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family DNS_RECORD_LOOKUP.

Check it: `python3 verify_phase4.py --id 1023` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for DNS_RECORD_LOOKUP at 19 of 24 pairs, beating the foundation (its own score, no adapter) at 14 of 24 (margin 2 pairs, corpus c4f19b50bb2d)
- Result: 19 of 24 pairs = 79.17% on the node's hidden sample (95% interval 60% to 91%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 58.33% on 24 pairs. This scorer reached 79.17% on 24 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 136, corpus c4f19b50bb2d, sample root a1c4bf1b070d.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (07:17:14 UTC). Status when this folder was written (2026-12-07 22:53 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1023 (saved beside this file as `node-record.json`).

## The package

- Package file: R2-s34-DNS_RECORD_LOOKUP.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 5d7ef95964de80562378e7a2ff442c44e1885a4d002495397b7836e5bf7e41b7.
- Registered at https://tga1.zkasuran.dev/_pkg/5d7ef95964de80562378e7a2ff442c44e1885a4d002495397b7836e5bf7e41b7.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_dns_record_lookup_5d7ef959/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (24 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
