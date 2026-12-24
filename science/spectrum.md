# The feedback tradeoff for any pure resource

A small Schmidt coefficient can matter through its interference with a larger one. With many different coefficients, adding the best gains from separate comparisons risks spending the same amplitude several times. A local filter allocates each Schmidt label’s probability mass among all comparison branches.

## Theorem

Use the [weighted Werner test](model.md) in local dimension $`d`$. Write the supplied pure resource in Schmidt form as $`\sum_{i=1}^R a_i|ii\rangle`$, with $`a_i\gt0`$ and $`\sum_i a_i^2=1`$. Omit zero coefficients. Let $`\beta_b(a)`$ be the supremum of $`2P_{\mathrm{success}}-1`$ with unrestricted forward communication and at most $`b`$ reverse bits in every run. Set $`L=2^b`$.

Call two positive support sizes $`r,s`$ admissible when

```math
rs\le d^2,\qquad r,s\le dL.
```

Choose any finite collection of pairs of nonnegative vectors $`u^h,v^h\in\mathbb{R}^{R}`$. The two supports may overlap and must fit in sets of admissible sizes. This permits zero vectors for unused budget. Define the value $`V`$ by

```math
\begin{aligned}
V&=\max\sum_h \frac{2}{d}
   \|u^h\|_1\|v^h\|_1,\\
\sum_h\big[(u_i^h)^2+(v_i^h)^2\big]
  &\le a_i^2\qquad (1\le i\le R).
\end{aligned}
```

**For every finite spectrum and every nonnegative integer feedback budget,**

```math
\frac{V}{5}\le \beta_b(a)\le \min\{1,10V\}.
```

The constants are uniform. Here PPT means that every measurement effect stays positive under partial transpose on Bob’s systems. At $`L\ge d`$ the size caps follow from the product cap alone. In that regime the upper bound also holds for arbitrary PPT measurements, by the [matrix characterization](converse.md). Thus unrestricted feedback can improve the bias by at most a constant factor over $`\lceil\log_2 d\rceil`$ bits. The theorem concerns bias. It gives no constant-factor guarantee for the error probability near perfect discrimination. See the [two-sector analysis](converse.md) for sharper conclusions there.

As checks, $`1/d\le V\le1`$. Pairing each label with itself in a separate branch, with both amplitudes $`a_i/\sqrt2`$, gives the first bound. For the second, Cauchy–Schwarz and $`\sqrt{rs}\le d`$ bound each summand by its squared-norm cost.

## Turning a branch into a measurement

First suppose $`u,v`$ have disjoint supports of sizes $`r\le s`$. Exchange their names if necessary. Regard them as the unnormalized Schmidt amplitudes in two orthogonal flag sectors. Their squared norms sum to the probability of this branch.

Choose the smallest power of two $`t\ge\max\{1,s/d\}`$, then put

```math
m=\max\{r,\lceil d/t\rceil\},\qquad D=mt.
```

The size cap gives $`t\le L`$, and the two sectors fit in ranks $`m`$ and $`mt^2`$ because $`s\le dt\le mt^2`$. Also $`d\le D\le2d`$. Indeed when $`t=1`$, $`r\le d`$. Otherwise $`t\lt 2s/d\le2d`$ and $`rt\lt2rs/d\le2d`$. The rounded dimension $`t\lceil d/t\rceil`$ is at most $`2d`$ for $`t\le d`$ and equals $`t`$ for $`t\gt d`$.

Embed both data registers by the same isometry into dimension $`D`$ and identify each with factors of dimensions $`m,t`$. SWAP in the larger space restricts to SWAP on the encoded inputs. Pad the two Schmidt lists with zeros. In each sector apply the same uniform permutation at both labs, independently between sectors, without measuring the flags. Alice can choose the permutations and send them forward.

Write $`|\Phi_q\rangle=q^{-1/2}\sum_{i=1}^q|ii\rangle`$. Averaging a permuted Schmidt vector in dimension $`q`$ gives its amplitude sum times $`|\Phi_q\rangle/\sqrt q`$. Independence therefore makes the average cross term between sectors

```math
\frac{\|u\|_1\|v\|_1}{D}
|\Phi_m\rangle\langle\Phi_{mt^2}|
```

and its adjoint, with the sector labels understood. This identity is only for the cross term. The averaged diagonal blocks need not be pure.

Use the [flag protocol](protocol.md) on the $`t`$ factors. On the two uniform arms, both sectors contain a common $`\Phi_m`$, and the second additionally contains two $`\Phi_t`$ pairs. Teleport Alice's $`m`$ factor to Bob using the common pair, in both sectors with the same corrections. Bob swaps the two $`m`$ factors locally controlled by his flag. Together with the operation on the $`t`$ factors this compares identity with the full SWAP. When $`t=1`$ teleportation of the common factor is still required, but the controlled exchange is entirely local.

All operations before the final flag readout preserve the sector labels. The product of the two flag signs has zero expectation on either diagonal block, including for nonuniform resources. The balanced uniform superposition gives the SWAP expectation. Since the diagonal contributions vanish, linearity gives twice that expectation for the uniform cross term plus its adjoint, each with unit coefficient. Equivalently, one can insert a public random sign on one arm and multiply the score by that sign to remove both diagonal contributions.

For input state $`\rho`$ the branch contributes

```math
\frac{2\|u\|_1\|v\|_1}{D}\,
\mathrm{Tr}(F\rho)
```

to the unconditional mean sign, where $`F`$ is the original SWAP. Its weighted bias contribution is the prefactor, at least half the program reward. Only the return shift of $`\log_2 t\le b`$ bits travels backward. Embeddings, filters and permutations use ideal local operations. This construction makes no efficiency claim for synthesizing a general filter.

## Sharing the resource across branches

For each original pair choose a bipartition $`A,B`$ of the labels. Replace that pair by both $`(u_A,v_B)`$ and $`(u_B,v_A)`$, setting other coordinates to zero. Costs add exactly. Each off-diagonal product $`u_i v_j`$ survives with probability one half under independent fair label assignments, so some partition keeps at least half the off-diagonal reward. The removed diagonal reward summed over all branches satisfies

```math
\frac2d\sum_{h,i}u_i^h v_i^h\le\frac1d.
```

Branches with one empty arm give zero reward and can be sent to the unused outcome. For the resulting disjoint pairs Alice uses a single diagonal instrument. On branch $`h`$ its Kraus entry at label $`i`$ is $`(u_i^h+v_i^h)/a_i`$. Disjointness and the program budget make the sum of squared entries at most one. Complete the instrument with a residual outcome and send the branch forward. On an unused outcome Bob gives a fair random answer. On every other outcome the labs can coherently assign the two flags from the disjoint supports.

This yields bias at least $`(V-1/d)/4`$. Guessing the symmetric sector always gives $`1/d`$ from the priors. The better strategy has bias at least $`V/5`$. In particular no success probability of a local filter has been divided out.

## Computing the value

Give label $`i`$ a positive price $`\ell_i`$. Permute all labels so the reciprocals $`p_i=1/\ell_i`$ are decreasing, allowing ties, and let $`P_r=\sum_{i\le r}p_i`$. The dual is

```math
\begin{aligned}
V&=\min_{\ell}\sum_i\ell_i a_i^2,\\
P_r P_s&\le d^2
\quad\text{for all admissible }r,s\le R.
\end{aligned}
```

To see why, require that every branch reward is at most its priced cost. For supports $`I,J`$ the largest ratio of reward to cost equals

```math
\frac1d\sqrt{\Big(\sum_{i\in I}p_i\Big)
                 \Big(\sum_{j\in J}p_j\Big)}.
```

Weighted Cauchy–Schwarz gives the bound. Vectors proportional to the restricted reciprocal lists with equal priced costs attain it. The supports can overlap, so the largest sums for their sizes are simultaneous prefixes. Pairing a label with itself forces $`\ell_i\ge1/d`$.

For strong duality take the vectors of coordinate costs and reward from individual branches whose coordinate costs sum to one. This is a compact set, a finite union over supports. Its convex hull is compact, and its conic hull is closed since the cost sum fixes the scale. Single-label zero-reward vectors allow all slack to be filled. Maximizing reward at costs $`(a_i^2)_i`$ therefore attains the primal value with finitely many branches. Separate the point with those costs and reward $`V+\epsilon`$ from the cone. Orient the separating functional to be nonnegative on the cone. Its reward coefficient is strictly negative since $`V`$ is feasible at identical costs. Normalize that coefficient to minus one to obtain feasible prices with cost below $`V+\epsilon`$. Letting $`\epsilon\downarrow0`$ proves equality. The minimum exists since all retained $`a_i`$ are positive and bounded cost bounds every price.

For computation sort the amplitudes decreasingly. Rearrangement lets the prices increase with their indices, since only their multiset affects feasibility. For each $`1\le r\le\min(R,dL,d^2)`$ take $`s=\min(R,dL,\lfloor d^2/r\rfloor)`$. Smaller second sizes follow by monotonicity. With $`\Lambda_r=\mathrm{diag}(\ell_1,\dots,\ell_r)`$ and $`J_{rs}`$ the all-ones matrix, impose

```math
\begin{pmatrix}
\Lambda_r & -J_{rs}/d\\
-J_{sr}/d & \Lambda_s
\end{pmatrix}\succeq0.
```

Scaling by the inverse square roots of the diagonal blocks recovers precisely the prefix condition. This is a polynomial-size semidefinite program for the value.

## Why the dual controls every protocol

The [converse](converse.md) gives a Hermitian contraction $`X`$ with bias $`a^*Xa`$, satisfying

```math
|X_{ij}|\le 1/d,\qquad
\sum_j|X_{ij}|^2\le L/d.
```

Use the price ordering above. Put $`W=\mathrm{diag}(\sqrt{p_i})`$ and $`Y=WXW`$. Since $`\|W^{-1}a\|_2^2=\sum_i\ell_i a_i^2`$, it suffices to prove $`\|Y\|\lt10`$ in operator norm. We bound three parts.

**Small products.** Group indices by $`2^u\le p_i\lt2^{u+1}`$, for integers $`u`$. For fixed $`k=u+v\le0`$, the blocks from groups $`u,v`$ use disjoint row and column groups as $`u`$ varies. Their combined norm is at most the largest block norm, bounded by $`2^{1+k/2}`$ since $`X`$ is a contraction. Summing these norms gives $`2/(1-1/\sqrt2)`$. Every remaining entry has $`p_i p_j\ge2`$.

**Admissible products.** Take remaining entries with $`i\le j\le dL`$. If $`i\gt d`$, then $`P_d\le d`$ gives $`p_i,p_j\le1`$, impossible. If $`ij\gt d^2`$ with $`i\le d`$, put $`q=\lfloor d^2/i\rfloor\lt j`$. Admissibility gives

```math
p_i p_j\le\frac{P_i P_q}{iq}
\le\frac{d^2}{iq}\lt2.
```

Here $`\lfloor x\rfloor\gt x/2`$ for $`x\ge1`$. Hence each remaining entry inside the cap and its transpose satisfy $`P_i P_j\le d^2`$. They are dominated in absolute value by the symmetric kernel

```math
K_{ij}=\frac{\sqrt{p_i p_j}}{d}
\mathbf{1}_{\{P_i P_j\le d^2\}}.
```

For $`f_i=\sqrt{p_i/P_i}`$ we have

```math
\begin{aligned}
(Kf)_i
&=\frac{\sqrt{p_i}}{d}
\sum_{P_j\le d^2/P_i}\frac{p_j}{\sqrt{P_j}}\\
&\le 2f_i.
\end{aligned}
```

Indeed each summand is at most the integral of $`x^{-1/2}`$ from $`P_{j-1}`$ to $`P_j`$, with $`P_0=0`$. The symmetric Schur test gives norm at most two.

**Beyond the feedback cap.** Put $`N=dL`$ and suppose $`j\gt N`$, $`i\le j`$. Again $`i\gt d`$ is impossible for remaining entries. If $`i\gt m_0=\lfloor d/L\rfloor`$, then $`q=\lfloor d^2/i\rfloor\le N\lt j`$ and the preceding contradiction applies. Thus there is no such part when $`L\gt d`$. Otherwise it fits inside the corner $`i\le m_0, j\gt N`$ and its transpose. If this corner exists, the squared Frobenius norm there is bounded by

```math
\begin{aligned}
\sum_{i\le m_0,\ j\gt N}|Y_{ij}|^2
&\le\frac{L}{d} P_{m_0}p_{N+1}\\
&\le\frac{L}{dN}P_{m_0}P_N\le1.
\end{aligned}
```

The first step uses the row bound. This estimate also holds for any subset of the corner. The last step uses $`m_0N\le d^2`$. The corner and its adjoint occupy opposite off-diagonal blocks, so together they have norm at most one. At $`L=d`$ the contradiction with $`q\le N`$ already excludes the entire corner, with no row bound needed.

Adding the three estimates gives $`\|Y\|\le 3+2/(1-1/\sqrt2)\lt10`$. Minimizing over the prices proves the upper bound. The row bound enters only to control interference with labels beyond the feedback cap.
