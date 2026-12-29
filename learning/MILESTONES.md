# Thirty milestones for distributed SWAP measurement

The first eleven milestones bring together three prerequisites. A binary decision gives the score, a pure shared state limits conversion, and a classical transcript limits cooperation. The remaining nineteen follow how the two routes interfere, why feedback is necessary and how to budget a general resource. Section numbers refer to the [Watrous reading guide](WATROUS_BRIDGE.md).

## Background and preliminaries

### M01 · Why does exchange have only two signs?

Apply exchange twice and decompose a pair of basis vectors into symmetric and antisymmetric combinations. This identifies the outcomes before any circuit is chosen.

Starting point · Watrous §3.1.1 · [Read the model](../science/model.md)

### M02 · What does a SWAP measurement promise?

Translate the signs into projectors and distinguish outcome statistics from preserving a postmeasurement state. This determines what the labs may discard.

Builds on M01 · Watrous §6.1.3 · [Read the model](../science/model.md)

### M03 · When does exchange reveal overlap?

Trace a product input against the exchange operator. The resulting overlap explains the interest in comparing preparations, while the measurement itself also accepts entangled inputs.

Builds on M01, M02 · Watrous §3.1.1 · [Read the model](../science/model.md)

### M04 · Why weight the two sectors differently?

Count basis vectors in both sectors. Weight their normalized projectors by dimension to obtain the signed signal F divided by the square of the dimension.

Builds on M01, M02 · Watrous §3.1.1 · [Read the model](../science/model.md)

### M05 · How does a decision become a bias?

Express success in terms of a signed observable. Identify the plus-only baseline and why trace norm gives the unrestricted decision value.

Builds on M04 · Watrous §3.1.1 · [Read the model](../science/model.md)

### M06 · What information describes a pure shared state?

Separate Schmidt coefficients from their squares. Relate the number of nonzero entries, the largest probability and entropy to different properties of the resource.

Builds on M02 · Watrous §6.2.1 · [Read the model](../science/model.md)

### M07 · Which conversions are deterministic?

Compare decreasing prefix sums in the direction required by majorization. Derive the largest-probability condition for conversion to a uniform pair.

Builds on M06 · Watrous §6.2.1 · [Read the one-way proof](../science/converse.md#optimal-bias-without-feedback)

### M08 · What does a teleportation record do?

Contract a Bell bra with an input and a shared pair. Track the uniform amplitude, shift and relative phase separately so coherent use is possible.

Builds on M06, M07 · Watrous §6.3.1 · [Read the Bell calculation](../science/protocol.md#one-bell-record-for-both-routes)

### M09 · Where does locality enter a measurement?

Follow one transcript of a protocol to a product effect. Recover completeness only after summing over all actual paths.

Builds on M02, M05 · Watrous §6.1.3 · [Read the row bound](../science/converse.md#the-row-bound-for-interactive-protocols)

### M10 · What survives partial transpose?

Apply transpose on Bob’s side to product effects and to SWAP. Positivity in the first case and concentration on one entangled vector in the second give a constraint on the score.

Builds on M04, M09 · Watrous §6.2.3 · [Read the matrix bounds](../science/converse.md#three-bounds-on-the-score-matrix)

### M11 · What is the complete experiment?

Combine the prior, the resource and a worst-case reverse transcript. Explain why a perfect sector decision fixes the effects on every input, including coherent superpositions.

Builds on M03, M05, M08, M09, M10 · Watrous §3.1.1 and 6.1.3 · [Read the model](../science/model.md)

## The protocol and its limits

### M12 · How can an unusable teleportation resource help?

Factor the uniform sector into opposed pairs while keeping the product flag coherent. Compare the largest Schmidt probability with that of the desired teleportation pair.

Builds on M07, M11 · Watrous §6.2.1 · [Read the protocol](../science/protocol.md)

### M13 · Why do both arms emit the same Bell record?

Calculate the inactive amplitude from the zero input and uniform sender. Match it to the active teleportation amplitude, including its phase.

Builds on M08, M12 · Watrous §6.3.1 · [Read the Bell calculation](../science/protocol.md#one-bell-record-for-both-routes)

### M14 · What must travel backward?

Follow the active arm after the shift is undone. Show that the remaining unknown phase is diagonal on Alice’s received digit.

Builds on M13 · Watrous §6.3.1 · [Read the phase argument](../science/protocol.md#sending-the-shift-suffices)

### M15 · How can Bob correct a phase on Alice’s side?

Condition on the final digit read by Alice and move the now scalar phase to Bob’s flag. Summing over that digit recovers the correct interference.

Builds on M14 · Watrous §6.3.1 · [Read the phase argument](../science/protocol.md#sending-the-shift-suffices)

### M16 · Why does flag parity give SWAP?

Evaluate the cross term between the two routes for an input with a reference. Turn the real mean into both sign probabilities.

Builds on M05, M15 · Watrous §3.1.1 · [Read the phase argument](../science/protocol.md#sending-the-shift-suffices)

### M17 · How much hardware and communication does this take?

Map cyclic labels to binary characters, count data and supplied work qubits, and account for all local controls and both message directions.

Builds on M12, M16 · Watrous §6.3.1 · [Read the circuit](../science/protocol.md#a-circuit-for-qubits)

### M18 · Which matrix records every resource superposition?

Compress the signed decision to the matched Schmidt labels. Varying the inserted state gives an operator norm bound independent of the protocol details.

Builds on M05, M06, M11 · Watrous §3.1.1 · [Read the matrix bounds](../science/converse.md#three-bounds-on-the-score-matrix)

### M19 · What can the positive-partial-transpose relaxation see?

Derive the entry cap and build a measurement attaining any permitted contraction in the relaxation. Explain why this omits the cost of feedback.

Builds on M10, M18 · Watrous §6.2.3 · [Read the matrix bounds](../science/converse.md#three-bounds-on-the-score-matrix)

### M20 · How do fixed replies constrain Alice?

Freeze each possible return string. Sum the refined effects once per string and identify the factor equal to the number of possible replies. Give a unique padded string even to paths with no reply.

Builds on M09, M11 · Watrous §6.1.3 · [Read the row bound](../science/converse.md#the-row-bound-for-interactive-protocols)

### M21 · Why does the reverse alphabet appear just once?

Pair Alice’s fixed-string normalization with true joint completeness. Cauchy–Schwarz then bounds a whole score row, including tails of arbitrarily high rank. In the [search example](../science/search.md), recover both gaps by checking the guess against the actual reply.

Builds on M18, M20 · Watrous §6.1.3 · [Read the row bound](../science/converse.md#the-row-bound-for-interactive-protocols)

### M22 · Why is one fewer bit impossible?

Perfect bias fixes the amplitude vector. Combine its distinguished row equation with the entry and row bounds, then use integrality in the qubit family.

Builds on M17, M19, M21 · Watrous §3.1.1 · [Read the threshold proof](../science/converse.md#exact-feedback-threshold)

### M23 · Which spectrum fits in the data dimension?

Construct the least concentrated majorizer supported on the available slots. Explain why its flat tail follows from concavity of ordered prefix sums.

Builds on M07, M18 · Watrous §6.2.1 · [Read the one-way proof](../science/converse.md#optimal-bias-without-feedback)

### M24 · Why is the one-way optimum a distillation fidelity?

Replace the signed signal by a maximally entangled state before partial transpose. Bound the conditional trace norms and recover equality by one-way conversion and a Bell measurement.

Builds on M05, M10, M23 · Watrous §3.1.1 and 6.2.1 · [Read the one-way proof](../science/converse.md#optimal-bias-without-feedback)

### M25 · How can a rare branch produce a visible signal?

Compare measuring the flag early with a coherent cross term. For tail weight reciprocal to the dimension, distinguish the square-root bias gain from a guarantee of small error.

Builds on M16, M21, M24 · Watrous §3.1.1 · [Read the rare-sector example](../science/converse.md#what-changes-when-the-large-sector-is-rare)

### M26 · Which two support sizes can interfere?

Factor the padded input into common and switched digits. Translate a product cap and an individual size cap into a permitted return shift and a bounded loss of visibility.

Builds on M13, M17, M25 · Watrous §6.3.1 · [Read the construction](../science/spectrum.md#turning-a-branch-into-a-measurement)

### M27 · How are unequal amplitudes used together?

Independently permute the two lists and average their cross term. Explain why a local controlled exchange yields the full padded observable even on entangled inputs.

Builds on M16, M26 · Watrous §6.1.3 · [Read the construction](../science/spectrum.md#turning-a-branch-into-a-measurement)

### M28 · How can all branches share one state?

Split overlapping supports by a bipartition, keep both cross assignments and check diagonal filter completeness. Count the residual outcome in the bias.

Builds on M09, M27 · Watrous §6.1.3 · [Read the filter proof](../science/spectrum.md#sharing-the-resource-across-branches)

### M29 · Why do the prices bound all interactive protocols?

Turn the branch budget into constraints on prefix sums. Identify where the contraction, entry and row estimates separately bound the three parts of the scaled matrix.

Builds on M19, M21, M28 · Watrous §6.1.3 and 6.2.3 · [Read the dual and norm bounds](../science/spectrum.md#computing-the-value)

### M30 · What does feedback buy?

Reconcile exact conversion, the balanced measurement, rare-sector gain and general constant-factor bounds. Separate supplied-state costs, communication, average bias and exactness using the finite examples. Explain why one bit retains a 0.4 gap for [search](../science/search.md) without settling the optimum for a general spectrum.

Builds on M22, M24, M25, M29 · Watrous §3.1.1 and 6.2.1 · [Read the synthesis](../science/README.md)
