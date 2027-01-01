# The mean and the loss crossover

## A finite formula

Let T be the number of steps until the first visit to zero from n. Define

> H = 2ⁿ (1 − 4\^(−n))/(1−p),         q = 2ⁿ p/(1−p),  
> D\_k = H d\_k = 2ᵏ − 2\^(−k),       B\_k = H b\_k = q (1 − 2\^(k−n)).

These identities use the [transition counts](chain.md). Let h_i be the expected time from i to i−1 in units of H steps. A first-step decomposition gives D_i h_i = 1 + B_i h_(i+1), with h_n = 1/D_n. Hence for all p below one,

> E T = H Σ\_(i=1 to n) h\_i.

This backward recursion never needs small differences of two large passage times. In particular p = 0 gives h_i = 1/D_i.

## Bounded scaled loss

When q → α in [0,∞), T/2ⁿ converges in distribution and mean to the first passage to zero of a continuous-time chain entering from infinity. At positive level i it goes down at rate D_i and up at rate α. This identifies a whole family of critical laws. At α = 0 it is the sum of independent exponential waiting times with means 1/D_i over i ≥ 1. For α positive the holding intervals cannot simply be added once per level because revisits matter.

Here is a direct construction. Embed the discrete chain at the times of an independent rate-H Poisson clock. The resulting rates are D_i and B_i. By the strong Markov property its passage time is a sum of independent times from successive i to i−1. For q bounded by Q, expand the recursion as

> h\_i = (1/D\_i) \[1 + B\_i/D\_(i+1)  
>                + B\_i B\_(i+1)/(D\_(i+1) D\_(i+2)) + … \].

Since D_i ≥ (3/4) 2ᶦ and B_i ≤ Q, the bracket is uniformly bounded by a convergent series with terms at most (4Q/3)^j 2^(−j(j+1)/2). The levels above L contribute at most C_Q 2^(−L) in mean.

At each fixed level the rates converge. Until a fixed time, births are dominated by a rate-Q Poisson process, so a path starting at a finite level stays in a sufficiently large finite box with arbitrarily high probability, uniformly in n. Within a fixed box convergence follows by coupling holding times and transition uniforms. This gives convergence of the finite-level passage laws. The limiting paths cannot explode since each downward move consumes one initially available or newly created level. The same summable recursion bounds the limiting mean, for instance by first reflecting at finite upper walls and taking larger walls using the monotone coupling of nearest-neighbor paths. Such a coupling shares the down jumps when the levels agree and gives the larger box the extra upward jump at the smaller wall. The expected crossing times then converge by monotone convergence, to the series with B_i replaced by α. The original finite-n series converge to the same value by domination.

Take the independent sum of limiting passages over all levels. The tail estimate makes it finite almost surely and gives distribution and mean convergence by truncation. Finally the Poisson embedding differs from T/H in mean square by E T/H² = O(1/H), since it sums T independent exponential intervals of mean 1/H. As H/2ⁿ → 1, this proves the discrete assertion.

## Beyond the window

For q positive use the reversible weights

> w₀ = 1,  
> w\_k = ∏\_(j=1 to k) B\_(j−1)/D\_j  
>     = qᵏ 2\^(−k(k+1)/2) ∏\_(j=1 to k) (1−2\^(j−1−n))/(1−4\^(−j)),  
> Z = Σ\_(k=0 to n) w\_k.

These describe the chain before stopping, with stationary probability w_k/Z. The extreme passage from 1 to 0 has h₁ = (Z−1)/B₀, since h_i = Σ_(j≥i) w_j/(w_i D_i). In the last formula the denominator applies to the whole sum.

Assume q → ∞ and p ≤ p₀ < 1 for a fixed p₀. The product in w_k is bounded above and below by universal positive constants because both corresponding infinite products converge to positive limits. Completing the square in k gives

> Z = Θ(2\^((log₂ q − 1/2)²/2)).

Indeed the peak is at log₂ q − 1/2 and this lies at most a bounded distance above n. The sum of the translated discrete Gaussian is bounded, and the closest allowed integer supplies a positive fraction depending only on p₀.

Ratios w_k/w_(k−1) drop by at least a factor of two per step. Up to a mode (a maximizing level), for i ≥ 2 the weights are at least w₂ of order q² once q is large. These levels contribute at most O(Z/q²) to the sum of h_i. Above the mode the right tail from i is bounded by a constant times w_i by the ratio decay, so the rest contributes O(1). Both are negligible relative to h₁. Consequently

> E T ∼ Z/b₀ ∼ Z/p.

For constant p strictly between zero and one this means log₂ E T = n²/2 + O(n). The finite sum Z retains bounded effects of discrete rounding and the top wall that the order estimate omits.

[Distribution on this longer scale](rare.md)

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
