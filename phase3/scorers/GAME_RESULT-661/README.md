# GAME_RESULT scorer, registration 661 (phase 3)

Intent GAME_RESULT (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family GAME_RESULT.

Check it: `python3 verify_phase3.py --id 661` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for GAME_RESULT at 70.00% vs incumbent 577 at 63.33% (margin 2.00 points, 30 pairs, corpus a9295f566c5a)
- Result: 21 of 30 pairs = 70.00% on the node's hidden sample (95% interval 52% to 83%).
- Won against the incumbent, registration 577 (our own earlier scorer for this Intent), which scored 63.33% on 30 pairs. This scorer reached 70.00% on 30 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 100, corpus a9295f566c5a, sample root fc1eb588706d.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (14:01:49 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/661 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000938-real-c5-GAME_RESULT.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: 869b03bbfc61b4788b8946804f70cfc6cc18e510aab51735f89ac5fa9dea445e.
- Registered at https://tga1.zkasuran.dev/_pkg/869b03bbfc61b4788b8946804f70cfc6cc18e510aab51735f89ac5fa9dea445e.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_game_result_869b03bb/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c5. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (30 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
