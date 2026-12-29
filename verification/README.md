# Finite checks of the SWAP measurement

Run [check.py](check.py) from the repository root with Python 3.10 or later and NumPy installed.

```sh
python3 verification/check.py
```

The script enumerates the measurement records deterministically. It requires no network access, random seed or input files. A successful run prints three confirmations and seven rows of measurement results. A failed check raises an exception.

## How to read the results

The [model](../science/model.md) defines the two outcomes by the sign of SWAP. For each row the script builds the Bell bras, contracts the two local instruments with the resource, and sums the effects for both flag parities. Bob sends only the shift to Alice. She reports her output in the computational basis, so Bob can correct the remaining phase on his flag.

For visibility one, the two target effects are the symmetric and antisymmetric projectors. For visibility below one, multiply the SWAP term in each projector by the listed visibility. The reported error is the largest operator norm discrepancy across both effects and their sum against the identity. The tolerance is `1e-11`. This comparison includes the action on superpositions of basis inputs.

| Test | Cases | Comparison |
|---|---|---|
| [Flag protocol](../science/protocol.md) | Bitwise Bell labels in dimensions 2 and 4, cyclic labels in dimensions 2 through 5 | Both exact projectors and normalization |
| Qubit exception | Four diagonal filters followed by ordinary teleportation and a local SWAP measurement | Filter completeness and both projectors with zero feedback |
| [Unequal Schmidt weights](../science/spectrum.md) | Input dimension 3 embedded in 4 with common and switched registers of dimension 2 each | Both effects at visibility 21/59 |
| [Converse](../science/converse.md) | All seven flag measurements | Compressed signed bias, contraction, entry and row bounds |
| [Search with one reply](../science/search.md) | Both guesses and both replies for three input sectors | Exact joint probabilities, mismatch rule and simultaneous gaps |

A record counts the two Bell labels for each teleportation link and Alice’s final switched-register outcome. The code sums the two pairs of flag results for each parity analytically. The bitwise circuit in dimension 2 uses one reply bit. The separate qubit conversion test checks how to save that bit.

## A reply whose distribution depends on the input

The [two-pair example](../science/search.md#a-trap-in-conditioning-on-one-reply) deliberately gives Bob both signs by teleportation. Using exact fractions, the script checks that each reply alone misses one conditional gap. Including both replies and randomizing mismatches halves both original gaps from 0.8 to 0.4. Averaging the conditional acceptance rates equally gives the wrong answer.

The script also tests a possible rule for an inconsistent echo. Bob gives the wrong answer when it occurs. Such an echo is impossible in the original protocol, so this rule does not affect its performance. Ignoring consistency in the simulation now reverses the gaps. The checked simulation still works. For reverse budgets from zero through four bits, every possible early stopping prefix has exactly one zero-padded match.

## Unequal weights and finite parameter ranges

The two arms have amplitudes proportional to `(1, 2)` and `(2, 3, 4, 5)` with a common normalization of `sqrt(59)`. The script enumerates every injection into two and eight slots respectively, giving 3,360 equally weighted choices. It averages their density matrices with the cross terms intact. The expected visibility follows from the two amplitude sums, giving `2 × 3 × 14 / (59 × 4) = 21/59`. The measurement calculation uses the resulting density matrix independently of this target value.

Integer checks cover the feedback inequality and the largest Schmidt weight for powers of two from exponent 2 through 64. They also test support containment and padding to at most twice the input dimension for every ordered support pair with smaller size first, product at most the squared dimension and larger size at most the dimension times the reply count. The dimensions range from 2 through 24 and the reply counts are 1, 2, 4, 8, 16 and 32.

These checks cover finite instances of ideal local operations. The general bounds for arbitrary spectra and adaptive protocols rely on the proofs in the linked chapters.
