# Measuring exchange by interfering two routes

Consider two data registers of dimension $`t`$. If the labs could coherently choose between keeping both inputs and exchanging them, they could measure the relative sign of those alternatives. The challenge is to keep all communication records compatible with both routes. A second observation saves half of the usual reverse teleportation message. Alice will discard her output, so a phase can be corrected on Bob's flag after she measures it.

## The supplied state

At each lab write the local resource as a flag and two registers $`S,R`$ of dimension $`t`$. Encode the distinguished label as zero in every register. Encode the other $`t^2`$ labels using two digits with opposite order at the two labs. The resulting balanced state is

```math
\begin{aligned}
\frac{1}{\sqrt2}\big(&|00\rangle_f |0,0,0,0\rangle\\
 &+|11\rangle_f|\Phi_t\rangle_{S_A R_B}
 |\Phi_t\rangle_{S_B R_A}\big).
\end{aligned}
```

The zero registers in the first term are in the same order as the four named registers in the second. Label the input at each lab $`Q`$. The desired output path uses $`R`$. There are no other entangled pairs. Each side controls its actions on the **local** flag, keeping it coherent until the last step.

## One Bell record for both routes

For cyclic digits let $`\omega=e^{2\pi i/t}`$. Use Bell bras and the associated unitaries

```math
\begin{aligned}
\langle B_{u,v}|&=\frac1{\sqrt t}
 \sum_{x=0}^{t-1}\omega^{vx}\langle x,x+u|,\\
U_{u,v}|x\rangle&=\omega^{vx}|x+u\rangle .
\end{aligned}
```

Addition is modulo $`t`$. The shift separates disjoint supports and the Fourier phases make the bras orthonormal within each support.

1. On flag zero, exchange $`Q`$ with $`R`$ and prepare $`S`$ in the uniform superposition from zero. On flag one leave these registers in place.
2. Measure $`Q,S`$ in the Bell basis in either case. Alice obtains $`(u,v)`$, Bob obtains $`(w,h)`$.
3. Alice sends both her digits to Bob. Bob sends only $`w`$ to Alice. With flag one, Bob applies $`U_{u,v}^\dagger`$ to his output, while Alice subtracts $`w`$ from hers. On flag zero do neither correction.

To check the amplitudes, on the first route the measured registers are zero and a uniform superposition. Every Bell bra gives exactly $`1/t`$ including its phase. On the other route the same bra applied to the input and the sending half of a maximally entangled pair induces $`U_{u,v}/t`$ on the remote output. This follows by retaining the unique term of the pair with digit $`x+u`$ for each input digit $`x`$. The equal amplitudes preclude learning the route from the record.

## Sending the shift suffices

Write $`Z|x\rangle=\omega^x|x\rangle`$. For an arbitrary pure joint input $`|\psi\rangle`$, possibly including a reference, the state after any fixed pair of Bell records is

```math
\begin{aligned}
\frac{1}{\sqrt2\,t^2}\big(&|00\rangle_f|\psi\rangle\\
 &+ |11\rangle_f(Z^h\otimes I)F|\psi\rangle\big).
\end{aligned}
```

All operators on the reference are identities. The record probability is $`t^{-4}`$, independent of the input. The two flags are orthogonal at this point.

Alice measures her output in the computational basis and tells Bob the result $`z`$. On the second route this contributes a scalar phase $`\omega^{hz}`$. Bob knows both digits and applies $`\mathrm{diag}(1,\omega^{-hz})`$ to his flag. For every $`z`$ the resulting state is exactly the projection onto that output of the ideal two-route state without the phase. Summing over $`z`$ therefore gives the statistics of discarding Alice's output after the ideal operation.

Finally both labs measure their flags in the Pauli X basis. Alice sends her sign and Bob outputs their product. The expectation is the real part of $`\langle\psi|F|\psi\rangle`$, which is real because $`F`$ is Hermitian. Linearity extends this to any mixed state. A sign with this expectation has precisely the [required effects](model.md).

The proof uses no measurement of the branch flag in the computational basis. Measuring it there would leave identical, uninformative X parity distributions in both branches. It is the **output digit** that can safely be read. At $`t=1`$ all digit operations are trivial and the two flags alone suffice. A further local controlled swap on registers held by Bob can be inserted before the flag readout, as used in the [general construction](spectrum.md).

## A circuit for qubits

Take $`t=d=2^n`$. Use bitwise XOR for shifts and $`(-1)^{v\cdot x}`$ for phases, with the dot product modulo two. The character orthogonality and the correction proof above are unchanged.

| Step | Local implementation |
| --- | --- |
| Keep the input on flag zero | Apply one zero-controlled Fredkin per bit to $`Q,R`$, then a zero-controlled Hadamard to each bit of $`S`$. |
| Bell readout | Apply CNOT from each input bit to its sending bit, then Hadamard on the input bit. Measure both strings. The sending string gives the shift. |
| Correct the outputs | Condition on flag one. Undo the known X shift first. Bob also undoes the Z phase. |
| Read the sign | Alice reads her output string $`z`$. Bob applies Z to his flag when $`h\cdot z=1`$. Both read their flags in X. |

A Fredkin uses two CNOTs around one Toffoli. A controlled Hadamard follows by conjugating controlled Z on the target by $`R_y(\pi/4)`$, since that rotation sends Z to the Hadamard by conjugation. This rotation is a Clifford conjugate of T up to a global phase. The inverse uses the adjoint. X gates on the flag convert zero control to one control. Known Pauli corrections controlled by the local flag use CNOT or controlled Z, with the stated order fixing the relative phase. Thus each site needs $`O(n)`$ Clifford and T gates with unrestricted local connectivity, including the controls. No parallel-depth guarantee is needed.

Each lab holds $`n`$ data qubits and $`2n+1`$ supplied resource qubits. The circuit can reuse these registers, with classical storage and bit operations linear in $`n`$. The encoded state has Schmidt probabilities $`1/2`$ and $`1/(2d^2)`$ repeated $`d^2`$ times. Its entanglement entropy is $`n+1`$ bits. Preparation, physical distribution and noise protection are outside the input model.

Alice sends two Bell strings, her measured output string and one flag sign. Bob sends just one shift string. This gives $`3n+1`$ forward bits and $`n`$ reverse bits. The [converse](converse.md) proves optimality of the reverse cost for this resource when $`n\ge2`$. For a single qubit an alternative conversion avoids all reverse communication.

## A two-qubit example at each lab

At $`n=2`$ the resource has one probability $`1/2`$ and sixteen probabilities $`1/32`$. If Bob's Bell labels are $`w=10`$ and $`h=01`$, he sends only $`10`$. Suppose Alice's shift-corrected output reads $`11`$. Bob's inner product is one modulo two, so he applies Z to his flag. With a reported $`10`$ the inner product would be zero. In both cases the corrected flags read the exchange sign. An antisymmetric input such as $`(|0,1\rangle-|1,0\rangle)/\sqrt2`$ gives minus with certainty.
