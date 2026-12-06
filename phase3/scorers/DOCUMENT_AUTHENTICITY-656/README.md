# DOCUMENT_AUTHENTICITY scorer, registration 656 (phase 3)

Intent DOCUMENT_AUTHENTICITY (class judgment). The node's own definition: https://devnode.telegraphprotocol.com/engine/v1/intents, family DOCUMENT_AUTHENTICITY.

Check it: `python3 verify_phase3.py --id 656` from the repository root. Add `--download` to fetch the package and compare its hash.

## The node's result

- Decision: promoted: won the competition for DOCUMENT_AUTHENTICITY at 78.57% vs incumbent 544 at 71.43% (margin 2.00 points, 28 pairs, corpus 0535e3e0e8c2)
- Result: 22 of 28 pairs = 78.57% on the node's hidden sample (95% interval 60% to 90%).
- Won against the incumbent, registration 544 (our own earlier scorer for this Intent), which scored 71.43% on 28 pairs. This scorer reached 78.57% on 28 pairs. The node needs the incumbent's score plus 2 points.
- Sample: seed epoch 100, corpus 0535e3e0e8c2, sample root 113808864c0b.
- Registered 2026-12-02. Canonical and active since 2026-12-02 (13:33:09 UTC). Status when this folder was written (2026-12-04 17:20 UTC): canonical and active.
- Status today: stage replaced, status superseded since 2026-12-04 at 20:17:06 UTC. The node's reason: the scorer was built for the foundation model that ran before the change (foundation_updated).
- The node's own record: https://devnode.telegraphprotocol.com/api/wasm/656 (saved beside this file as `node-record.json`).

## The package

- Package file: r1000938-real-c5-DOCUMENT_AUTHENTICITY.safetensors, 12.6 MB. The registered bytes are at the URL below.
- Registered keccak256: ece88bca66c792491cfaf66fae3e950d621448b35e88c19d6a6aa7676443edef.
- Registered at https://tga1.zkasuran.dev/_pkg/ece88bca66c792491cfaf66fae3e950d621448b35e88c19d6a6aa7676443edef.safetensors (runnable endpoint https://tga1.zkasuran.dev/_s2o_document_authenticity_ece88bca/runnable).
- Format header of the package: lora-v2, class judgment, LoRA rank 16, alpha 32, up to 512 tokens on minicheck-deberta-v3-large.

## How it was made

- Adapter real-c5. Rows of our own uploads found in its lineage for this Intent: 0 (found by prompt match, see INTEGRITY.md for what that can and cannot show).
- The data and the training of the adapters are described in [GUIDE.md](../../GUIDE.md).

## Limits

- The node's sample is hidden and small (28 pairs), so the interval above is wide.
- We kept no separate audit of this package that we would put next to the node's result. The node's decision is the evidence.
- A newer scorer can replace this one at any time. `verify_phase3.py` says so when that happens.
