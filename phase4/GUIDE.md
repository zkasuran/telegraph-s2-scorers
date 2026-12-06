# How the phase 4 scorers were made

## The foundation model and the adapters

The node scores every judgment Intent with one frozen foundation model, MiniCheck DeBERTa v3 large, full fine-tune with reference (hash ec915083...), plus a small LoRA adapter per Intent in the node's lora-v2 format.
Each scorer here is one such adapter: LoRA rank 8, alpha 16, on the attention matrices (query, key, value, out), up to 512 tokens. The format header inside every package says so.
`verify_phase4.py --download` reads it from the registered bytes.

## What the adapters were trained on

Up to four kinds of rows went into the adapters. The data file of each run, quoted below, says which kinds that run used.

1. Pairs the node delivered to our endpoint: the ranked pairs of its public checks and earlier captures of such deliveries. We stored them and used them as training rows, listed as such in each run's data file.
2. Synthetic pairs written by a language model from each Intent's public description and its request and response schema. The node classes generated material as unverified. So do we.
3. Slices of public data sets that we turned into preference pairs by rule. Each run keeps its licences in `licences.json`.


Adapters were also merged ("soups" of earlier runs) and warm-started from one another. The chain is in each scorer's folder.

## Where and how

The adapters of this phase were trained on one laptop with an Intel Arc integrated GPU, never on a hosted runner. From 1 December the laptop was limited to 16 CPU threads. The pair counts,
epochs and learning rates of each run are listed below where the run left a report. No separate audit of ours is cited in phase 4. The node's decision, made on its own hidden sample, is the
evidence for every scorer.

The registered package URLs point at a tunnel to that laptop. If the laptop is off, `--download` cannot fetch a package. The hash the node recorded stays the proof of what was registered.

## The data files of the adapters used

### synth-g1a
Training pairs used: 1300, epochs 2, learning rate 0.0003.

From the run's own data file:

The run trained on the synth pair set (harvest2-synth), 1300 pairs. Pairs that match our own uploads were left out (include_owned is false).

### synth-g1b
Training pairs used: 1300, epochs 2, learning rate 0.0002.

From the run's own data file:

The run trained on the synth pair set (harvest2-synth), 1300 pairs. Pairs that match our own uploads were left out (include_owned is false).


## What we cannot claim

- The node's samples are small (21 to 30 pairs) and hidden. A 73% result on 30 pairs has a 95% interval of about 56% to 86%.
- A scorer can be replaced by a later candidate. The folders say what was true when they were written. `verify_phase4.py` says what is true today.
- Part of the public-check pairs turned out to be rows we had uploaded ourselves. That is in [INTEGRITY.md](INTEGRITY.md).
