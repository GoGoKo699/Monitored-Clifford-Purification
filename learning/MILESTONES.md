# Thirty milestones

The first 11 steps build the tools for tracking the conditional rank of one register. The remaining 19 connect them to the result. Each row builds on the indicated earlier steps. The [source bridge](README.md) identifies the background sections and translates their notation.

## Background

| ID | Central question | What to explain and why it matters | Builds on | Route |
|---|---|---|---|---|
| M01 | What does the observer actually know? | Separate measurement labels and loss flags from the occasionally missing sign. | — | [chain](../science/chain.md) |
| M02 | How is a known sign stored? | Absorb the observed eigenvalue into a signed stabilizer. | M01 | [Bridge](README.md) |
| M03 | How many states remain possible? | Expand the projector and count its trace from independent constraints. | M02 | [chain](../science/chain.md) |
| M04 | What changes when a measured Pauli anticommutes? | Select a pivot and replace it after a recorded result. | M02 | [Bridge](README.md) |
| M05 | What does forgetting do? | Average two projected branches and remove the pivot. | M04 | [Bridge](README.md) |
| M06 | Why can a forgotten check be harmless? | Commuting dephasing preserves a compatible projector. | M03, M05 | [chain](../science/chain.md) |
| M07 | Why track k instead of rank directly? | Measure the unresolved dimension on a binary logarithmic scale. | M03 | [chain](../science/chain.md) |
| M08 | What is a global Clifford frame? | Translate a known scramble and a fixed check into a random Pauli. | M04, M07 | [chain](../science/chain.md) |
| M09 | How are commuting labels counted? | Use one symplectic constraint per independent generator. | M08 | [chain](../science/chain.md) |
| M10 | When is an exact certificate possible? | Bound the fidelity of every guess by the largest eigenvalue. | M03, M07 | [chain](../science/chain.md) |
| M11 | What joins algebra and stopping? | Recognize the posterior as a fully trackable normalized projector. | M05, M09, M10 | [chain](../science/chain.md) |

## Investigation

| ID | Central question | What to explain and why it matters | Builds on | Route |
|---|---|---|---|---|
| M12 | Which checks move down? | Subtract determined labels from independent commuting labels and price retention. | M09, M11 | [chain](../science/chain.md) |
| M13 | Which checks move up? | Count incompatible axes and require an erased outcome. | M05, M11 | [chain](../science/chain.md) |
| M14 | Why is rank Markovian? | Uniformity removes the dependence on individual generator shapes. | M12, M13 | [chain](../science/chain.md) |
| M15 | How can transition counts be tested? | Enumerate binary Pauli labels for a fixed canonical subspace. | M14 | [Check](../verification/README.md) |
| M16 | How is the wait split into passages? | Use the strong Markov property at successive first crossings. | M14 | [wait](../science/wait.md) |
| M17 | Why does the recursion run backwards? | Each upward move adds a return trip to the current level. | M16 | [wait](../science/wait.md) |
| M18 | Where is the loss threshold? | Compare the scaled death rates at fixed levels with 2ⁿ p. | M17 | [wait](../science/wait.md) |
| M19 | How does the all-record case behave? | Recognize the pure death sum when scaled births vanish. | M18 | [wait](../science/wait.md) |
| M20 | Why introduce a Poisson clock? | Obtain continuous rates and control the difference from discrete time. | M16, M18 | [wait](../science/wait.md) |
| M21 | How can a process enter from infinity? | Sum independent passages and bound the contribution of high levels. | M20 | [wait](../science/wait.md) |
| M22 | What determines the reversible weights? | Balance the flux of each edge before imposing stopping. | M17 | [wait](../science/wait.md) |
| M23 | Why is the weight peak nearly Gaussian? | Complete the square after controlling finite products. | M22 | [wait](../science/wait.md) |
| M24 | What makes the last step dominant? | Compare the return from one with all higher crossings. | M17, M23 | [wait](../science/wait.md) |
| M25 | Why does a determinant describe time? | Solve the killed chain by a tridiagonal cofactor expansion. | M20, M24 | [rare](../science/rare.md) |
| M26 | How can all but one timescale be bounded? | Interlace the restricted and unrestricted symmetric matrices. | M25 | [rare](../science/rare.md) |
| M27 | How do cut probabilities enter? | Sum an eigenvalue equation and apply Parseval to an indicator. | M26 | [rare](../science/rare.md) |
| M28 | Why is the remaining reciprocal sum small? | Use the ratio decay on the lighter side of each cut. | M23, M27 | [rare](../science/rare.md) |
| M29 | How does the exponential law emerge? | Isolate the largest mean and remove the auxiliary clock. | M24, M28 | [rare](../science/rare.md) |
| M30 | What does sparse loss change physically? | Separate certified first purity, a fixed-time state and a local-circuit experiment. | M10, M21, M29 | [rare](../science/rare.md) |
