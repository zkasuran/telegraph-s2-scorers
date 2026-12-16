# VENDOR_VERIFY scorer, registration 1432 (phase 4)

Intent VENDOR_VERIFY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family VENDOR_VERIFY.

Check it: `python3 verify_phase4.py --id 1432` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for VENDOR_VERIFY at 25 of 30 pairs vs the incumbent (registration 1112) at 19 of 30 (margin 2 pairs, corpus 2642db6d3098)
- Result: 25 of 30 pairs = 83.33% on the node's hidden sample (95% interval 66% to 93%).
- Won against the incumbent, registration 1112 (another wallet's scorer), which scored 63.33% on 30 pairs. This scorer reached 83.33% on 30 pairs. The node needs the incumbent's score plus 2 pairs.
- Sample: seed epoch 197, corpus 2642db6d3098, sample root 02e20c1f7be8.
- Registered 2026-12-15. Canonical and active since 2026-12-16 (01:18:17 UTC). Status when this folder was written (2026-12-16 05:59 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1432 (saved beside this file as `node-record.json`).

## The package

- Package file: R9-RE1263-VENDOR_VERIFY.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 61306983e2b4565fdbdbc0d84008ed53f6279dfd1bb18ccfd8f0f037ea7dba61.
- Registered at https://tga1.zkasuran.dev/_pkg/61306983e2b4565fdbdbc0d84008ed53f6279dfd1bb18ccfd8f0f037ea7dba61.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_vendor_verify_61306983/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
