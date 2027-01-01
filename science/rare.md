# Why the long wait is exponential

Work with q → ∞ and p uniformly bounded below one, in the sense p ≤ p₀ < 1. Use an independent rate-one Poisson clock on the original chain, so its jumps up and down have rates b_i and d_i. All rates across existing edges are positive for sufficiently large n. Write S for the resulting time to zero, and let P be the original transition matrix.

## Passage transform

Make zero a killing boundary by restricting I−P to indices 1 through n. Its positive eigenvalues in increasing order are θ₁ through θ_n. Positivity follows by symmetrizing with the reversible probabilities π_i = w_i/Z and using the positive edge quadratic form with boundary value zero. For s ≥ 0, the first-step equations for the Laplace transform use this matrix plus sI with right-hand side d₁ times the first basis vector. The component starting at n has numerator ∏ d_i by the tridiagonal cofactor expansion. At s = 0 the answer is one, identifying the numerator with the determinant at zero. Thus

> `E exp(−s S) = ∏_(i=1 to n) θ_i/(θ_i+s).`

So S has the distribution of a sum of independent exponentials. To see why one term dominates, write the full eigenvalues of I−P as 0 = λ₀ < λ₁ ≤ … ≤ λ_n. Interlacing after symmetrization gives θ_i ≥ λ_(i−1) for i ≥ 2.

## A bound on the other modes

Define F_j = Σ_(a≤j) π_a. The nonzero reciprocal sum of the full chain is

> `Σ_(i=1 to n) 1/λ_i = Σ_(i=1 to n) F_(i−1) (1−F_(i−1))/(π_i d_i).`

For a proof take an orthonormal eigenbasis in the π-weighted inner product, omitting constants. For a normalized eigenfunction f with eigenvalue λ the energy identity is Σ π_i d_i (f_i−f_(i−1))² = λ. Sum the eigenvalue equation up to i−1. The boundary term gives π_i d_i (f_(i−1)−f_i) = λ Σ_(a<i) π_a f_a. Substitute in the energy and divide by λ². Summing over the nonconstant eigenfunctions gives the variance of the indicator of the left side of each cut by Parseval. This proves the formula.

At or below a mode, the left mass before i is at most a constant times π_i by geometric decay of the reversed weight ratios. Above it the mass from i to the right is at most a constant times π_i by forward decay. Thus the displayed sum is O(Σ 1/d_i) = O(H), using the [scaled rates](wait.md).

## Isolate the first term

The [mean estimate](wait.md) gives E S = E T ≫ H. Interlacing therefore leaves all but a vanishing fraction of the mean in the first exponential. The sum of the others divided by E S tends to zero in probability by Markov's inequality. Consequently S/E S converges in law to an exponential of mean one. Conditional on T, the clock contributes variance T and conditional mean T. Hence (S−T)/E T tends to zero in mean square, proving the same limit for the number of measurements.

The conclusion concerns first passage from a maximally mixed register. Sampling at an externally fixed time instead probes a different event, since zero is not absorbing in the unmodified process.

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
