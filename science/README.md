# Measuring a sign with a shared state

Suppose Alice and Bob each receive two qubits. They have a shared pure state with one Schmidt probability of one half and sixteen of one thirty-second. They can use it to tell whether their inputs are symmetric or antisymmetric under exchange, with certainty on either sector. Yet even unlimited classical interaction cannot turn that same state into a perfect two-qubit teleportation channel.

Why can the measurement succeed? The outcome only needs the interference between two ways of moving the data. The receiver never has to retain a teleported copy after the interference is read. That changes both which states suffice and how much information Bob needs to return.

## The exact question

1. [Define the output](model.md). Every input must produce the specified binary distribution. An equivalent perfect test uses just two mixed states with orthogonal supports.
2. [Run the protocol](protocol.md). Both routes produce matching Bell records. Only a shift needs to return, since Bob can remove the residual phase when Alice reports one final measurement.
3. [Prove necessity](converse.md#exact-feedback-threshold). Fixing every possible backward transcript bounds a row of a matrix. Combining this with partial transpose rules out any shorter message, even with adaptive interaction.

For the two-qubit example Bob must send two bits. The one-way bias is $`1/2+\sqrt3/4`$, so even the optimal one-way measurement has a nonzero error. For $`n`$ qubits per lab the corresponding bias is $`1/2+\sqrt{d-1}/d`$, where $`d=2^n`$. It tends to one half, corresponding to success three quarters. The interactive protocol has success one for every size.

## How accurate can the labs be with fewer replies?

The [one-way solution](converse.md#optimal-bias-without-feedback) exactly matches the best fidelity for distilling the teleportation pair. In contrast, the [rare-sector example](converse.md#what-changes-when-the-large-sector-is-rare) shows a gain in bias growing as the square root of the dimension when enough feedback is available. Both biases in the rare-sector comparison go to zero.

The [general tradeoff](spectrum.md) asks which Schmidt labels can interfere within a budget. A semidefinite program bounds the bias using only the Schmidt amplitudes, the input dimension and the number of possible replies. The proof gives an explicit way to turn a feasible allocation into a protocol, and a converse that also covers many rounds. The exact optimum between the endpoints remains open. Turning a high-dimensional optimal allocation into a short circuit is a separate question.

## From one sign to search

[Guess a complete reply](search.md) to convert a bounded-feedback test into a one-way test. A two-pair example shows why fixing a single conditional branch can miss a defect. The companion entropy argument then gives an extensive Bell-pair requirement for any fixed reverse budget. This use of the transcript accounts for unconditional probabilities, independently of the pure-state conversion criterion.

## Evidence and boundaries

The resources here are pure, the local controls ideal and the reported guarantee unconditional. A supply of noisy entangled states, a promise to return the resource or a requirement to preserve the measured subspace may change the cost. The [comparison with prior work](../references/RELATED_WORK.md) separates these questions from distillation, channel discrimination and repeated overlap estimation. [Finite checks](../verification/README.md) build the actual measurement effects. For a guided study, begin with the [reading bridge](../learning/WATROUS_BRIDGE.md).
