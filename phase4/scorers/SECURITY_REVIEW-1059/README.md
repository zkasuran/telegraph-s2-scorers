# SECURITY_REVIEW scorer, registration 1059 (phase 4)

Intent SECURITY_REVIEW (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SECURITY_REVIEW.

Check it: `python3 verify_phase4.py --id 1059` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for SECURITY_REVIEW at 20 of 28 pairs, beating the foundation (its own score, no adapter) at 15 of 28 (margin 2 pairs, corpus bdf39002e458)
- Result: 20 of 28 pairs = 71.43% on the node's hidden sample (95% interval 53% to 85%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 53.57% on 28 pairs. This scorer reached 71.43% on 28 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 137, corpus bdf39002e458, sample root 8e585ee61666.
- Registered 2026-12-07. Canonical and active since 2026-12-07 (18:41:56 UTC). Status when this folder was written (2026-12-08 07:31 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1059 (saved beside this file as `node-record.json`).

## The package

- Package file: R4-e3-prod-e5-SECURITY_REVIEW.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 515bf7eb34315d92d214711706bb76344888727e2767bc9aa782e35f68d00261.
- Registered at https://tga1.zkasuran.dev/_pkg/515bf7eb34315d92d214711706bb76344888727e2767bc9aa782e35f68d00261.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_security_review_515bf7eb/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (28 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
