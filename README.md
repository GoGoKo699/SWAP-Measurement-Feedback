# SWAP measurement with classical feedback

**Can two laboratories measure SWAP exactly when their shared state cannot teleport either input?** Yes. For two $`n`$-qubit inputs with $`n\ge2`$, the resource below requires exactly **$`n`$ bits from Bob to Alice**. With no feedback, exact SWAP measurement and exact teleportation have the same pure-state resource requirement.

The output is one sign. On identical pure inputs it is always plus. On orthogonal pure inputs it is equally likely to be plus or minus. The protocol gives the right probabilities on arbitrary joint states, and the registers can be discarded.

## Why the return message matters

Let $`d=2^n`$. One shared state has a distinguished product label and a uniform superposition over $`d^2`$ other labels.

```math
|\eta\rangle=\frac{1}{\sqrt2}
\left(|0,0\rangle+\frac{1}{d}
\sum_{j=1}^{d^2}|j,j\rangle\right).
```

The labs keep their data in place on the first branch. On the second they use two oppositely directed teleportations to exchange the data. The Bell records have the same distribution on both branches, so the labs can interfere them to read the SWAP sign.

Bob sends only the shift part of his teleportation record. Alice measures the corrected register and sends the result forward. Bob now knows which phase to remove from his control qubit. The [circuit](science/protocol.md) uses a linear number of local gates, $`3n+1`$ forward bits and $`n`$ reverse bits. The [lower bound](science/converse.md) permits arbitrary interaction and unlimited forward messages.

| For the same supplied state | Result |
| --- | --- |
| Deterministic teleportation of one input | Impossible for $`d\gt2`$ |
| Exact SWAP statistics | Possible with feedback |
| Shared state consumed | One pure state of Schmidt rank $`d^2+1`$ and entropy $`n+1`$ bits |

The distinction comes from the distribution of the Schmidt weights. Ordinary teleportation using a maximally entangled pair costs only $`n`$ ebits. This example uses a different state with **more** entropy.

## When exactness is unnecessary

For the [weighted Werner test](science/model.md), the labs guess which SWAP sector was supplied. Bias means twice the success probability minus one. For any finite pure shared state and any feedback budget, a [semidefinite program](science/spectrum.md) gives a value $`V`$ with

```math
V/5\le\beta_b(a)\le\min\{1,10V\}.
```

This bounds bias up to a constant factor. For intermediate budgets the bounds need not coincide. The [one-way formula and rare-sector example](science/converse.md) show how much can be lost by measuring the resource label too soon.

## Does a single reply help search?

For a different decision, Bob must detect any negative sign among many pairs. The [complete reply argument](science/search.md) turns one bit of feedback at 90% worst-case success into a forward-only test at 70%. [Distributed SWAP Search](https://github.com/GoGoKo699/Distributed-SWAP-Search) proves that even this weaker test needs order $`n\log_2 d`$ Bell pairs for $`n`$ pairs of dimension $`d\ge n^2`$. Here the resource is a supply of Bell pairs and $`n`$ counts pairs. The exact threshold above concerns one specified state and counts qubits per input.

## Reading and reproduction

- [Science guide](science/README.md) connects the measurement, circuit, converse and general tradeoff.
- [Thirty milestones](learning/MILESTONES.md) and the [Watrous reading guide](learning/WATROUS_BRIDGE.md) lead from state discrimination to the proofs.
- [Related work](references/RELATED_WORK.md) and the [bibliography](references/sources.bib) locate the ingredients and closest comparisons.
- [Verification](verification/README.md) explains the finite tests. With Python 3.10 or newer and NumPy, run `python3 verification/check.py` from the repository root.
- [Reading routes](llms.txt) point to individual results and assumptions.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
