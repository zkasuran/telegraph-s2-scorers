# EMAIL_SECURITY scorer, registration 630 (phase 3)

Intent EMAIL_SECURITY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family EMAIL_SECURITY.

Check it: `python3 verify_phase3.py --id 630` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for EMAIL_SECURITY at 85.71% on 28 pairs (floor 70%, corpus 16cba76579ba)
- Result: 24 of 28 pairs = 85.71% on the node's hidden sample (95% interval 68% to 94%).
- No incumbent existed for this Intent, so this is new coverage: the first Canonical. The baseline is the node's floor of 70%. This result is 15.7 points above it.
- Sample: seed epoch 98, corpus 16cba76579ba, sample root 98eedd9f4719.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (07:52:19 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/630 (saved beside this file as `node-record.json`).

## The package

- Package file: r980227-real-c1-EMAIL_SECURITY.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: aa65c7f54fedc9d43b64b3f06dce7eccc580648fcc797dd02fd0f216a0cff26e.
- Registered at https://tga1.zkasuran.dev/_pkg/aa65c7f54fedc9d43b64b3f06dce7eccc580648fcc797dd02fd0f216a0cff26e.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_email_security_aa65c7f5/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c1. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (28 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
