# GRAMMAR_SPELL_CHECK scorer, registration 1109 (phase 4)

Intent GRAMMAR_SPELL_CHECK (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family GRAMMAR_SPELL_CHECK.

Check it: `python3 verify_phase4.py --id 1109` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: first Canonical for GRAMMAR_SPELL_CHECK at 10 of 16 pairs, beating the foundation (its own score, no adapter) at 8 of 16 (margin 2 pairs, corpus c4871a38463c)
- Result: 10 of 16 pairs = 62.50% on the node's hidden sample (95% interval 39% to 82%).
- First Canonical for this Intent. The baseline is the foundation model scoring on its own, with no adapter: it reached 50.00% on 16 pairs. This scorer reached 62.50% on 16 pairs. The node needs a margin of 2 pairs over that baseline.
- Sample: seed epoch 138, corpus c4871a38463c, sample root ae035d870026.
- Registered 2026-12-07. Canonical and active since 2026-12-08 (04:20:34 UTC). Status when this folder was written (2026-12-08 16:13 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-08 at 18:28:12 UTC.
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/1109 (saved beside this file as `node-record.json`).

## The package

- Package file: R6-e3-prod-e5-GRAMMAR_SPELL_CHECK.safetensors, 6.3 MB. The registered bytes are at the URL below.
- Registered keccak256: 9cf364502892a7a2992c4ad0d71426043d559523b41ac2b97aa9464a26c5dec5.
- Registered at https://tga1.zkasuran.dev/_pkg/9cf364502892a7a2992c4ad0d71426043d559523b41ac2b97aa9464a26c5dec5.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_grammar_spell_check_9cf36450/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 8, alpha 16, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- The package file is not on this laptop and its lineage is not recorded here, so none is claimed.
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (16 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase4.py` says so when that happens.
