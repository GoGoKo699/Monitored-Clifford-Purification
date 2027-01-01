# Waiting for a pure state with missing measurement records

**When does a monitored register first become certifiably pure if some measurement outcomes are erased?**

A maximally mixed n-qubit register undergoes independent uniform nonidentity Pauli measurements. The observer knows every measured axis and knows which outcomes were lost. Each outcome disappears independently with probability p. The observer can stop at the first pure conditional state and name that state from the retained record.

| Record loss | First exact purification |
|---|---|
| p = 0 | A pure death process on the 2ⁿ scale |
| 2ⁿ p → α finite | A birth and death process on the same scale |
| 2ⁿ p → ∞, p bounded away from one | The wait divided by its mean converges to an exponential of mean one |
| Fixed 0 < p < 1 | Mean wait 2^(n²/2 + O(n)) |

For fixed loss, reaching purity becomes much rarer than the full-record purification time suggests. The [mean formula](science/wait.md) also covers shrinking loss rates. The criterion is purity **at the stopping time**. A later forgotten outcome can destroy it.

This is a model of global scrambling, with no control of the random axes, resets or extra purifying ancillas. It gives no local-circuit depth estimate.

## Follow the argument

1. [Tracking the conditional state](science/chain.md) — Derive the exact chain from Pauli algebra and implement the stopping rule.

2. [The mean and the loss crossover](science/wait.md) — Compute all first-passage means and the critical process from infinity.

3. [Why the long wait is exponential](science/rare.md) — Separate the rare eigenmode from all other passage times without assuming mixing.

[Scientific guide](science/README.md) · [Prior work and bibliography](references/README.md) · [Educational bridge](learning/README.md) · [30 milestones](learning/MILESTONES.md) · [Reader guide](llms.txt)

## Reproduce the examples

Run `python3 verification/check.py` from the repository root. The [verification guide](verification/README.md) explains the finite checks and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
