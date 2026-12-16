# REGRESSION_VERIFY scorer, registration 1429 (phase 4)

Intent REGRESSION_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family REGRESSION_VERIFY.

Check it: `python3 verify_phase4.py --id 1429` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for REGRESSION_VERIFY at 21 of 22 pairs, beating the foundation (its own score, no adapter) at 16 of 22 (margin 2 pairs, corpus 8bf8032ac4fa)
- Result: 21 of 22 pairs = 95.45% on the node's hidden sample (95% interval 78% to 99%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 72.73% on 22 pairs. This scorer reached 95.45% on 22 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 197, corpus 8bf8032ac4fa, sample root 56c5c2b8f440.
- Registered 2026-12-15. Canonical and active since 2026-12-16 (00:51:15 UTC). Status when this folder was written (2026-12-16 05:59 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1429 (saved beside this file as `node-record.json`).

## The package

- Package file: R9-RE1256-REGRESSION_VERIFY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 30d62aa32c3a59019dc210db9649be8c6716e1c87904253f55b123b8f2a50d07.
- Registered at https://tga1.zkasuran.dev/_pkg/30d62aa32c3a59019dc210db9649be8c6716e1c87904253f55b123b8f2a50d07.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_regression_verify_30d62aa3/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (22 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
