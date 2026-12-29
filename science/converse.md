# How feedback limits a SWAP measurement

Alice's previous messages can influence every question Bob asks. We can still bound the effect of all his replies by fixing their bits in advance, one possible string at a time. The resulting bound controls a whole row of the matrix that scores the resource. This is what makes the number of reverse bits visible.

## Three bounds on the score matrix

Use the [weighted Werner test](model.md) with signed signal $`F/d^2`$, and put $`L=2^b`$ for a budget of $`b`$ reverse bits. Write $`M=M_+-M_-`$ for the signed measurement on data and resource before inserting the supplied state. Define

```math
X_{ij}=\frac{1}{d^2}\mathrm{Tr}\!\left[
 M(F\otimes |jj\rangle\langle ii|)\right].
```

For Schmidt amplitudes $`a_i`$ the bias is $`a^\dagger X a`$. Its supremum over allowed protocols is $`\beta_b(a)`$. The matrix is Hermitian and satisfies

```math
\|X\|_{\infty}\le 1,\qquad
|X_{ij}|\le \frac1d,\qquad
\sum_j |X_{ij}|^2\le \frac{L}{d}.
```

Here the first norm is the operator norm. For real amplitudes we can take the real part of the entire matrix, preserving the score and all three bounds.

**Operator norm.** Insert the normalized state $`\sum_i z_i|ii\rangle`$ for an arbitrary complex unit vector $`z`$. The signed observable has norm at most one, and the trace norm of the signal is one. Thus $`|z^\dagger X z|\le 1`$.

**Entry bound.** Each outcome effect is separable across the laboratories. After partial transpose on Bob's data and resource the two effects remain positive and sum to identity. The partially transposed observable is therefore a contraction. The data factor becomes $`d|\Phi_d\rangle\langle\Phi_d|`$ and the resource matrix unit becomes $`|ji\rangle\langle ij|`$. Their trace norms are $`d`$ and one. Dividing by $`d^2`$ proves the claim.

**Exact PPT relaxation.** The first two constraints alone characterize the relaxation to measurements with positive partial transpose (PPT) used in the [spectrum comparison](spectrum.md). Indeed, for any Hermitian matrix obeying them, take the observable

```math
F\otimes\sum_{ij}X_{ij}|ii\rangle\langle jj|.
```

Its norm is at most one. After partial transpose, the resource factor acts by a weighted permutation of basis vectors, with norm $`\max_{ij}|X_{ij}|`$. The data factor contributes norm $`d`$. Thus both effects obtained by adding and subtracting the observable from identity and dividing by two are PPT. They reproduce the specified score matrix. This relaxation places no limit on feedback.

## The row bound for interactive protocols

Fix a string of $`b`$ replies, supplying its bits in order whenever Alice expects one. Her local instruments then constitute a single measurement on her initial systems. Refine each terminal effect into rank-one terms

```math
A=|w\rangle\langle w|,\qquad
|w\rangle=\sum_j |w_j\rangle\otimes |j\rangle,
```

where each $`w_j`$ is a data vector. This refinement is for the proof. All parts of the same effect can use the same Bob operation. For each fixed reply string the retained effects sum to at most identity. A path ending early uses just its zero-padded string, and inconsistent paths can be discarded. Thus, summing over all strings and paths,

```math
\sum_{\mathrm{paths}}\|w_j\|^2\le Ld
\quad\text{for each }j.
```

On a path, Bob receives the specified forward messages and is required to send the specified replies. Let $`E_+,E_-`$ be his two final effects including the probability of producing those replies. They act on his initial systems. Set

```math
E=E_++E_-\le I,\qquad B=E_+-E_-.
```

We have $`B^2\le E`$. Indeed, on the support of $`E`$ write $`B=E^{1/2}CE^{1/2}`$ with $`-I\le C\le I`$, using $`-E\le B\le E`$. Then $`CEC\le C^2\le I`$. The complete protocol gives two different identities,

```math
M=\sum_{\mathrm{paths}} A\otimes B,
\qquad
I=\sum_{\mathrm{paths}} A\otimes E.
```

Each summand groups operations on different laboratories along a fixed classical path. Private memories are absorbed into the local effects. This argument permits any finite number of rounds. Shared randomness can be fixed first and averaged afterwards.

Write $`B_{ij}=\langle i|B|j\rangle`$ for the data block indexed by Bob's resource, and similarly for $`E`$. Taking the resource block $`ii`$ in **both** laboratories in the completeness identity and tracing the data gives

```math
\sum_{\mathrm{paths}}\|w_i\|^2\,\mathrm{Tr}\, E_{ii}=d^2.
```

This sum counts the actual protocol once. Applying the fixed-string bound a second time here would lose the sharp dependence on feedback.

For a unit vector $`y`$, expand the SWAP in matrix units. The contribution of one path to $`d^2(Xy)_i`$ is

```math
\sum_j y_j\langle w_j|B_{ij}|w_i\rangle .
```

By Cauchy–Schwarz its absolute value is at most

```math
\left(\sum_j |y_j|^2\|w_j\|^2\right)^{1/2}
\|w_i\|\sqrt{\mathrm{Tr}\, E_{ii}} .
```

Indeed, the sum of squared Hilbert–Schmidt norms of the blocks $`B_{ij}`$ over $`j`$ is $`\mathrm{Tr}\,(B^2)_{ii}\le\mathrm{Tr}\, E_{ii}`$. Sum over paths and apply Cauchy–Schwarz again. The first factor has squared sum at most $`Ld`$, and the remaining factor has squared sum $`d^2`$. Consequently

```math
|(Xy)_i|\le\frac{\sqrt{Ld}\,d}{d^2}
=\sqrt{L/d}.
```

Taking the supremum over $`y`$ proves the row bound. For continuous outcomes use effect densities with respect to local trace measures and replace the path sums by integrals. The same two normalizations apply. All three matrix inequalities are closed under limits of measurements with the same budget.

## Exact feedback threshold

Perfect bias requires $`Xa=a`$, since $`I-X`$ is positive and has zero expectation in $`a`$. In particular every Schmidt probability satisfies $`a_i^2\le L/d`$.

For the balanced resource, write $`a=(e_0+h)/\sqrt 2`$, with $`h`$ the unit vector uniform on the other $`d^2`$ labels. The zeroth row must obey

```math
X_{00}+(Xh)_0=1.
```

The first term is at most $`1/d`$, so the squared row norm is at least $`(1-1/d)^2`$. Thus

```math
L\ge d(1-1/d)^2\gt d/2
\qquad(d\ge4).
```

For $`d=2^n`$ with $`n\ge2`$, this forces at least $`n`$ reverse bits. The [coherent protocol](protocol.md) attains that budget. The entry bound is essential to this argument. The largest Schmidt probability alone would allow $`L=d/2`$.

## Optimal bias without feedback

Order the Schmidt probabilities $`\lambda_i=a_i^2`$ decreasingly, numbering from one in this section and padding by zeros as needed. Say $`x\prec y`$ when every decreasing prefix sum of $`x`$ is at most the corresponding sum of $`y`$, with equal totals.

Construct $`\mu`$ by keeping the largest probabilities until the remaining mass fits evenly in the remaining slots of a list of length $`d`$. More precisely, let $`k`$ be the first integer from zero to $`d-1`$ for which

```math
\lambda_{k+1}\le c_k,\qquad
c_k=\frac{1-\sum_{i=1}^k\lambda_i}{d-k}.
```

Keep the first $`k`$ entries, use $`c_k`$ in the next $`d-k`$ positions, and use zeros thereafter. The optimal one-way bias is

```math
\beta_0(a)=\frac{1}{d}\left(\sum_{i=1}^d\sqrt{\mu_i}\right)^2 .
```

This value coincides with the optimal fidelity of distilling a maximally entangled pair of rank $`d`$ from the pure resource. See [Vidal, Jonathan and Nielsen on optimal pure-state conversion](https://arxiv.org/pdf/quant-ph/9910099) and the explicit distillation formula in [Regula et al., Theorem 15, Eqs. (51)–(53)](https://arxiv.org/pdf/1906.01648). The optimizing index in the latter formula counts the flattened slots, which number $`d-k`$ here. The argument below shows why the same value governs one-way Werner discrimination.

**Why this list occurs.** Each time an entry larger than the current average is kept, the remaining average decreases. Thus $`\mu`$ is ordered. It majorizes $`\lambda`$ because every remaining entry of $`\lambda`$ is at most $`c_k`$. Any other ordered majorizer supported on at most $`d`$ slots has prefix sums at least as large through $`k`$. Its prefix sums from $`k`$ to $`d`$ lie above the chord joining their endpoints by concavity. That chord lies at least as high as the corresponding sums for $`\mu`$. This proves minimality.

**Upper bound.** With no replies, Bob can postpone his operations until Alice sends her full outcome. Give him the rank-one refinement as well. To calculate his signed signal, first replace the data by a normalized maximally entangled pair. Alice's outcome $`m`$ now has probability $`q_m`$ and leaves a pure state $`|\xi_m\rangle`$ on Bob's data and resource. Write $`\eta_m`$ for its ordered Schmidt probabilities across these two systems. Each list has at most $`d`$ nonzero entries.

Partial transpose on Bob's data alone commutes with Alice's measurement. Since $`F/d^2`$ is the partial transpose of the replacement pair divided by $`d`$, Bob's actual signed signal on that branch is

```math
\frac{q_m}{d}(|\xi_m\rangle\langle\xi_m|)^{T_{\mathrm{data}}} .
```

The best signed decision takes the sign of this Hermitian operator. Its trace norm is $`q_m f(\eta_m)/d`$, where

```math
f(x)=\left(\sum_i\sqrt{x_i}\right)^2.
```

In a Schmidt basis the partial transpose of a pure state has diagonal eigenvalues $`x_i`$ and pairs $`\pm\sqrt{x_i x_j}`$ for $`i\lt j`$. This also shows that $`f`$ is symmetric and concave, as each geometric mean is concave.

Before reading Alice's message, Bob's resource marginal is unchanged. For any projector of rank $`j`$, its expectation in that marginal is at most the average of the largest $`j`$ eigenvalue sums of the conditional marginals. Maximizing over projectors gives

```math
\lambda\prec \bar\eta=\sum_m q_m\eta_m .
```

Hence $`\mu\prec\bar\eta`$. By concavity and symmetry,

```math
\sum_m q_m f(\eta_m)\le f(\bar\eta)\le f(\mu).
```

For the last inequality, a majorized vector is a mixture of permutations of the majorizer. To see this, maximize any linear functional over those permutations by sorting its coefficients in the same order. Summation by parts and the prefix inequalities bound its value on the majorized vector by that maximum. Separation from the convex hull is therefore impossible.

**Attainment.** [Nielsen's pure-state conversion theorem, Theorem 1](https://arxiv.org/pdf/quant-ph/9811053) allows deterministic conversion from $`\lambda`$ to $`\mu`$. For clarity, it uses only forward messages here. Write $`\lambda=\sum_s p_s\pi_s\mu`$ as a mixture of permutations. Alice's diagonal Kraus entry for outcome $`s`$ and occupied label $`i`$ is

```math
\frac{\sqrt{p_s(\pi_s\mu)_i}}{\sqrt{\lambda_i}} .
```

The squared entries sum to one at each occupied label. Complete the measurement arbitrarily on the unused subspace. Alice announces the outcome and both parties undo the permutation. Now Alice measures her data and her share in a maximally entangled basis of local dimension $`d`$. In the replacement experiment every outcome leaves Schmidt probabilities $`\mu`$ on Bob's two systems, because the Bell contraction transfers her resource half up to a known local unitary. Bob's optimal sign decision therefore reaches the bound.

**Exactness and teleportation.** The bias equals one exactly when $`\mu`$ is uniform on $`d`$ slots, equivalently when $`\lambda_{\max}\le1/d`$. In that case the conversion supplies a maximally entangled pair and ordinary teleportation suffices. Conversely, teleporting half of a locally prepared maximally entangled pair through any deterministic exact channel would create such a pair across the laboratories. After discarding the other systems this is a deterministic pure-state conversion, so Nielsen's criterion requires the same inequality even with unrestricted interaction. For the balanced resource this rules out teleportation for $`d\gt2`$. At $`d=2`$ zero feedback suffices.

## What changes when the large sector is rare?

Give the single label probability $`1-p`$ and distribute $`p`$ uniformly over $`d^2`$ other labels, with $`0\le p\le1`$. Define

```math
G=\frac{1-p}{d}+p+
2\sqrt{p(1-p)}\min\{1,\sqrt{L/d}\}.
```

Then $`G/4\le\beta_b(a)\le\min(1,G)`$. For the upper bound expand the score in the single label and the uniform tail direction. Use the entry bound on the first diagonal, contraction on the second, and both contraction and the row bound on their cross term.

For the diagonal contribution Alice can measure the sector and tell Bob. The product sector gives bias $`1/d`$ by always choosing plus, and the uniform sector permits deterministic teleportation. For the cross contribution use the [rectangular filters](spectrum.md) with one singleton and a block of at most $`s=\min(d^2,dL)`$ tail labels. Divide the tail into $`K=\lceil d^2/s\rceil`$ blocks, using each label once. Alice's filter for a block passes those labels and multiplies the singleton amplitude by $`1/\sqrt K`$. The squared filters sum to identity on the resource support. Summing the rectangular payoffs before the factor of one half gives

```math
\frac{2}{d}\frac{\sqrt{1-p}}{\sqrt{K}}\,
\frac{d^2\sqrt p}{d}
=2\frac{\sqrt{p(1-p)}}{\sqrt{K}} .
```

Since $`K=\lceil\max(1,d/L)\rceil`$, the coherent protocol realizes at least $`1/(2\sqrt 2)`$ times the last term in $`G`$. The diagonal protocol realizes the first two terms. Taking the larger guarantee gives at least $`G/(1+2\sqrt2)\ge G/4`$.

For $`p=1/d`$, the optimal bias grows from order $`1/d`$ without feedback to order $`1/\sqrt d`$ at $`L\ge d`$. Measuring the sector first loses this gain even with unlimited replies. The improvement comes from preserving coherence between the two sectors.
