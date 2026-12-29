# What the comparison adds

The exact result in this repository concerns a **given** pure entangled state and a worst-case classical feedback budget. If the labs can choose a maximally entangled pair of the input dimension, ordinary teleportation already solves the measurement with no return message.

## Werner states and distributed comparisons

[Eggeling and Werner](https://arxiv.org/abs/quant-ph/0203004) use the gap between local and joint distinguishability for data hiding. [Lami, Palazuelos and Winter](https://arxiv.org/abs/1703.03392) analyze distinguishability norms and Werner symmetry. We use the symmetric and antisymmetric sectors with dimension-weighted priors, so that the signed signal is proportional to exchange. [Zhu, Zhu, Liu and Wang, Proposition 5](https://arxiv.org/pdf/2402.18446) give a semidefinite formulation for entanglement-assisted PPT discrimination with a maximally entangled resource. The [score matrix](../science/converse.md) specializes the symmetry to a fixed pure resource and isolates the additional constraint imposed by a return-bit budget.

The [earlier distributed SWAP analysis](https://github.com/GoGoKo699/Entanglement-Assisted-Swap-Test/blob/73835519e229350df0cc20b4fe5d591635878554/science/noisy-resource.md) gives a partial-transpose bound for any resource and attains it for pure resources of rank at most the input dimension. We recover that weighted bias when the Schmidt list already fits. For the balanced example here the rank is $`d^2+1`$ and that scalar upper bound is $`(1+d)^2/(2d)`$, larger than one. Keeping the matrix and bounding its rows distinguishes communication budgets even in this regime.

[Arunachalam and Schatzki](https://doi.org/10.4230/LIPIcs.STACS.2025.11) trade copies against quantum communication for estimating the overlap of two unknown pure states. [Cho et al.](https://arxiv.org/abs/2612.22277) analyze repeated Werner verification with noisy resources, including Bell-diagonal blocks and local Bell readout. Here each trial has one data pair and one specified pure resource. The optimization concerns the feedback sent within that trial. The rare-sector gain in one-shot bias alone does not determine a repeated-test sample complexity.

## Conversion, teleportation and communication direction

[Nielsen, Theorem 1](https://arxiv.org/pdf/quant-ph/9811053) characterizes exact conversion by majorization. [Vidal, Jonathan and Nielsen](https://arxiv.org/abs/quant-ph/9910099) analyze approximate conversion and teleportation. [Regula et al., Theorem 15](https://arxiv.org/pdf/1906.01648) give the one-shot distillation fidelity for pure resources. The optimized list in our [one-way formula](../science/converse.md#optimal-bias-without-feedback) evaluates that known fidelity. The measurement result is the identification of this value with the best one-way Werner bias, followed by a separation with feedback. The conversion criterion itself remains unchanged.

[Bennett et al.](https://doi.org/10.1103/PhysRevLett.70.1895) supply teleportation. A [coherent telescope receiver](https://github.com/GoGoKo699/Quantum-Telescope-Entanglement-Cost/blob/4f9085e587c6588ed3c165316842e23ea78d6fce/science/receiver.md) matches the Bell records for two possible paths of one photon. Its [entropy analysis](https://github.com/GoGoKo699/Quantum-Telescope-Entanglement-Cost/blob/4f9085e587c6588ed3c165316842e23ea78d6fce/science/entropy.md) also uses a distinguished product label, a uniform tail and a contraction argument. Those ideas carry over. The telescope has a vacuum at one site on each path. Here both sites receive data and the alternatives are identity and full exchange. Alice’s terminal digit readout permits Bob to keep his phase private. For example, one rank-$`d`$ pair suffices for perfect one-way SWAP statistics, whereas the telescope’s one-way sign bias with that pair and $`d^2`$ bins is $`1/\sqrt d`$.

[Lim](https://arxiv.org/abs/2610.04288) studies how many orthogonal maximally entangled states one feedback message can help distinguish. We count the bits in the reverse messages, with two subspaces as hypotheses and a separate resource. The [general spectrum theorem](../science/spectrum.md) connects that bit count to the sizes of the two sets of Schmidt labels that can interfere in a branch.

See the [bibliography](sources.bib) for the sources and [reading guide](../learning/WATROUS_BRIDGE.md) for prerequisites.

## From reply strings to a search decision

[Distributed SWAP Search](https://github.com/GoGoKo699/Distributed-SWAP-Search) considers one specimen with many signs and a Bell-pair budget. Its [original squared witness](https://github.com/GoGoKo699/Distributed-SWAP-Search/blob/6b84e7e26eae6cb78a9cefac7a8f7f793d9ada9c/science/one-way.md) detects the entropy cost of an isolated defect. The [reply simulation](../science/search.md) here supplies simultaneous gaps after guessing the reverse string. The search project's strengthened entropy proof works at those smaller gaps.
