# SERVER_UPTIME_MONITOR scorer, registration 1431 (phase 4)

Intent SERVER_UPTIME_MONITOR (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family SERVER_UPTIME_MONITOR.

Check it: `python3 verify_phase4.py --id 1431` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for SERVER_UPTIME_MONITOR at 23 of 26 pairs, beating the foundation (its own score, no adapter) at 18 of 26 (margin 2 pairs, corpus beb262bf0e19)
- Result: 23 of 26 pairs = 88.46% on the node's hidden sample (95% interval 71% to 96%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 69.23% on 26 pairs. This scorer reached 88.46% on 26 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 197, corpus beb262bf0e19, sample root a28cddd39e79.
- Registered 2026-12-15. Canonical and active since 2026-12-16 (01:09:21 UTC). Status when this folder was written (2026-12-16 05:59 UTC): canonical and active.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1431 (saved beside this file as `node-record.json`).

## The package

- Package file: R9-RE1258-SERVER_UPTIME_MONITOR.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 8a2568d704578d42ca395152f5db7f89512416f18b99e474c4429dfa42bc0c74.
- Registered at https://tga1.zkasuran.dev/_pkg/8a2568d704578d42ca395152f5db7f89512416f18b99e474c4429dfa42bc0c74.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_server_uptime_monitor_8a2568d7/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (26 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
