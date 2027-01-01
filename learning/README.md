# From the source to the result

Use [Daniel Gottesman, Stabilizer Codes and Quantum Error Correction, arXiv:quant-ph/9705052v1 (1997)](https://arxiv.org/pdf/quant-ph/9705052), §§3.2 and 5.4. The stabilizer generators specify the known eigenvalue constraints. A code with k unconstrained qubits has a normalized projector of rank 2ᵏ. This is the entire observer state in the model, even when a better informed observer could condition on additional signs.

## A single erased sign

After reading Z = +1 on one qubit, the observer assigns the positive Z eigenstate. Now measure X. A retained result replaces the generator, keeping purity. An erased result averages two orthogonal eigenstates and removes the generator entirely. The same loss while measuring Z would leave the state unchanged. This is why counting only the fraction of missing bits gives no transition law.

From the maximally mixed single qubit the first recorded outcome always purifies, so the mean wait is 1/(1−p). For many qubits, [symplectic counting](../science/chain.md) gives the chance that a retained sign adds a new constraint. The [passage recursion](../science/wait.md) shows how many attempts are needed to finish before losses undo those gains.

[Thirty milestones](MILESTONES.md) · [Detailed proofs](../science/README.md) · [Reference list](../references/README.md)
