# From Watrous to a distributed SWAP measurement

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. The links below use the author's standard-layout chapter manuscripts. The book supplies the ingredients for the [thirty milestones](MILESTONES.md). The reverse-bit bound and the allocation of Schmidt weights are developed in this project.

## Start with the sign

[Chapter 3, §3.1.1, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) gives the binary decision rule. Form the difference between the two density operators **after** multiplying each by its prior. In this problem the products are $`P_+/d^2`$ and $`P_-/d^2`$, so the difference is $`F/d^2`$. This explains the choice of priors in [the model](../science/model.md). Giving both inputs prior one half instead would leave an extra identity term.

A quick example uses two qubits, one per party. Three symmetric basis states and one antisymmetric state give prior odds of three to one. Always saying plus succeeds three times in four, so the bias is one half. This is a useful check on the normalization before working through M01–M05.

## Decide which transformation is possible

Read [Chapter 6, §6.2.1, Theorem 6.33](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) with M06–M07 and M23–M24. The eigenvalues of a reduced state are the **squared** Schmidt amplitudes. Here these lists are called $`\lambda`$ for the supplied resource and $`\mu`$ for the target. For an exact conversion the ordered prefix sums of the input cannot exceed those of the target.

For two qubits per lab, a perfect teleportation pair has four probabilities equal to one quarter. The balanced resource has first probability one half. The first prefix already rules out conversion, even though its entropy is three bits. At dimension two, the target has first probability one half, so the obstruction disappears. The [one-way proof](../science/converse.md#optimal-bias-without-feedback) turns that observation into a full bias formula.

## Keep the phases in teleportation

[Chapter 6, §6.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) explains the Bell measurement and corrections. In the [protocol](../science/protocol.md) the first digit of each record is the shift, the second is the phase. When following M08 and M12–M17, write each conditional map including its complex scalar. A phase common to a whole teleportation experiment may be observable relative to the branch where the input stays in place.

For one binary digit, a residual Z sends the amplitude of the output digit one to its negative. If Alice reads zero, nothing changes. If she reads one, Bob can compensate by negating the active flag amplitude. Reading the flag itself in the computational basis would destroy exactly the cross term one wants to observe.

## Follow the transcript

Use [Chapter 6, §§6.1.3 and 6.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) for local measurements and partial transpose. For M09–M11 and M18–M22 separate three operations.

- Transpose Bob’s systems in all effects. Positivity bounds a single entry of the score matrix.
- Fix a reverse string before summing Alice’s effects. This sum can be repeated once for each allowed string.
- Sum full product effects over the actual protocol. This sum gives identity exactly once.

The [row proof](../science/converse.md#the-row-bound-for-interactive-protocols) combines the last two normalizations. At dimension four, one reply bit would give squared row norm at most one half. Exactness would need at least nine sixteenths. The contradiction survives any number of forward messages.

For a second use of §6.1.3, form the product of the two local terminal effects on each path in the [search example](../science/search.md#a-trap-in-conditioning-on-one-reply). Sum the two joint accept probabilities before guessing the reply. Then check that an inconsistent guess contributes a fair coin. Reversing this order and averaging conditional rates can lose the signal at a defect. [Chapter 5, Theorem 5.35](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) explains how the companion proof bounds the resulting gap by a binary test on a classical record and a quantum reference.

## From two sectors to a general spectrum

For M25–M30, start with the [rare branch](../science/converse.md#what-changes-when-the-large-sector-is-rare). Its probability enters a direct measurement linearly, but its interference amplitude enters through a square root. For many sectors, a label used in two different filters cannot contribute its full probability to both. The completeness condition in §6.1.3 becomes a budget for each label in the [general proof](../science/spectrum.md).

Read that proof in two passes. First follow one branch from support sizes to a padded register and a physical sign. Then assign a price to each label and check why the three matrix bounds control different parts of the priced matrix. The [finite example](../verification/README.md) provides a concrete check of the first pass. The second pass is what extends the claim to arbitrary spectra.
