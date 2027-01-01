# Tracking the conditional state

## Experiment

Start at I/2ⁿ. Each step draws an independent uniformly random nonidentity Hermitian Pauli string from tensor products of I, X, Y and Z, with the conventional positive label. Measure it projectively. Always report the string, and independently erase its eigenvalue with probability p, reporting the erasure. Condition only on the available classical record. Count one such global measurement as one step.

Equivalently one can measure a fixed single-site Z after a fresh uniform known Clifford, undoing the Clifford or updating the known frame. Clifford conjugation is transitive on nonidentity Pauli labels up to sign, and a known sign merely relabels outcomes. Neither extra gates chosen to bias the next axis nor a fresh pure register are available.

## Exact record update

The conditional state remains a normalized projector onto the common positive eigenspace of r independent commuting signed Pauli generators. Its rank is 2ᵏ, where k = n−r. Indeed, the product of the r positive-eigenvalue projectors has trace 2^(n−r), because independence leaves only the identity term with nonzero trace. Initially r = 0.

- If a measured operator commutes with every generator and lies in the group up to sign, the outcome is fixed. Nothing changes.
- If it commutes but is independent, retaining the outcome appends one signed generator. Erasing the outcome merely dephases an already commuting state.
- If it anticommutes with a generator, choose that row as pivot. Multiply it into every other anticommuting row so the remaining generators commute with the measurement. Erase the pivot. With a reported outcome, insert the measured operator with its observed sign. With an erased outcome, insert nothing.

For the last rule, dephasing averages the old state with its conjugate by the measured operator and cancels exactly the terms containing the pivot. Projection onto a reported eigenspace also removes the anticommuting pivot and fixes the new sign. In every case the conditional state is the actual posterior, including when later measurements indirectly reveal information about old outcomes.

Stop when k first reaches zero and return the signed tableau. It describes a unique pure state. Earlier, even the best pure-state guess has overlap at most 2^(−k) ≤ 1/2. Consequently no record-based rule can certify a pure state sooner. Straightforward binary row operations with sign tracking require O(n²) bits of storage and at most O(n³) bit operations per check using fresh elimination. The state is on the measured register itself.

## Transition probabilities

There are 2^(n−k) unsigned elements in the stabilizer span and 2^(n+k) elements in its symplectic orthogonal complement, including identity. The latter count follows from n−k independent linear equations on 2n binary coordinates. Thus the possible moves are

> `k → k−1     d_k = (1−p) (2^(n+k) − 2^(n−k)) / (4ⁿ−1),`  
> `k → k+1     b_k = p (4ⁿ − 2^(n+k)) / (4ⁿ−1).`

All remaining probability stays at k. In particular b_n = d_0 = 0 and b_0 can be positive. Independence and uniformity make these probabilities independent of the detailed tableau. At p = 1 the maximally mixed state never changes. For p below one every positive level has a route down, so the first visit to zero has finite mean at each fixed n.

[Mean and critical limit](wait.md) · [Rare-event law](rare.md)

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
