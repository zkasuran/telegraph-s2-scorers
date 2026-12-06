# STORM_ALERT scorer, registration 657 (phase 3)

Intent STORM_ALERT (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family STORM_ALERT.

Check it: `python3 verify_phase3.py --id 657` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for STORM_ALERT at 80.00% vs incumbent 607 at 70.00% (margin 2.00 points, 30 pairs, corpus 68f59cb92cff)
- Result: 24 of 30 pairs = 80.00% on the node's hidden sample (95% interval 63% to 90%).
- Won against the incumbent, registration 607 (another wallet's scorer), which scored 70.00% on 30 pairs. This scorer reached 80.00% on 30 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 100, corpus 68f59cb92cff, sample root 0a74c9c2ddb5.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (13:27:49 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/657 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000938-real-c5-STORM_ALERT.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: b0a213859e0c5a0c996421bf1727e66ef6179cdba000a0241246d9cb5e532b7b.
- Registered at https://tga1.zkasuran.dev/_pkg/b0a213859e0c5a0c996421bf1727e66ef6179cdba000a0241246d9cb5e532b7b.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_storm_alert_b0a21385/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c5. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
