# Reproducing the examples

Use Python 3.10 or later with the standard library. Keep assertions enabled. From the repository root run

> `python3 verification/check.py`

For one through six qubits the script enumerates all unsigned Pauli labels against a canonical stabilizer, then solves the full first-step equations by exact Gaussian elimination. It compares them with the sum of successive crossing times for p = 0, 1/3 and 2⁻ⁿ. The first printed mean is 3/2. Finite checks exercise the rank counts and the mean formula. The distributional limits require the separate analytic proofs.

[Scientific arguments](../science/README.md) · [Source](check.py)
