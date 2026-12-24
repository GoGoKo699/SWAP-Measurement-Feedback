# What must the laboratories measure?

Alice and Bob each hold one register of dimension $`d\ge 2`$. Their joint state $`\rho`$ can be arbitrary. The exchange operator $`F`$ sends $`|x,y\rangle`$ to $`|y,x\rangle`$. A SWAP measurement returns one sign, with effects

```math
P_\pm=\frac{I\pm F}{2}.
```

On a product input $`\rho_A\otimes\rho_B`$, the mean sign equals $`\mathrm{Tr}(\rho_A\rho_B)`$. Exactness requires the right probabilities even on entangled inputs. The measured registers may be discarded. Implementing the unitary exchange or preserving the state inside the measured sector would be a different task.

## What is supplied?

The labs receive one known pure state on separate resource registers. In agreed local bases it has the form

```math
|\eta_a\rangle=\sum_{i=1}^{R}a_i|i,i\rangle,
\qquad a_i\gt 0,\quad \sum_i a_i^2=1 .
```

Here $`a_i`$ is an amplitude and $`\lambda_i=a_i^2`$ is a Schmidt probability. We label the first coordinate by zero when it is a distinguished flag. Zero padding does not consume entanglement. Write $`|\Phi_m\rangle=m^{-1/2}\sum_{j=0}^{m-1}|j,j\rangle`$ for a maximally entangled pair of rank $`m`$.

Local computations, product ancillas, shared classical randomness and classical communication from Alice to Bob are free in the optimization. Bob makes the decision. There is no quantum communication, extra shared entanglement or postselection. The supplied resource can be consumed. Preparing or distributing it is outside the measurement cost.

## Which messages count?

A protocol may be interactive. Bob can send Alice at most $`b`$ classical bits on **every** path, including resource preprocessing. Count every distinguishable reverse signal, including stopping choices. Use a public protocol tree, with binary reverse branches and the next speaker fixed by the public transcript. Timing and silence cannot send uncharged information. Pad the reverse string to $`b`$ bits, giving at most $`L=2^b`$ reply strings. There is no bound on the number of forward outcomes.

We optimize over finite protocols and allow limits of their measurement effects with the same budget. Local randomness and unreported outcomes may be absorbed into instruments. One-way operation means $`b=0`$. The two labs have symmetric roles if one also exchanges the decision maker.

## The approximate task

The symmetric and antisymmetric sectors have dimensions $`d(d\pm1)/2`$. Choose the input maximally mixed inside one sector, with prior proportional to its dimension.

| Sign | Conditional density operator | Prior |
| --- | --- | --- |
| Plus | $`2P_+/[d(d+1)]`$ | $`(d+1)/(2d)`$ |
| Minus | $`2P_-/[d(d-1)]`$ | $`(d-1)/(2d)`$ |

The prior-weighted difference of these two Werner states is $`F/d^2`$. For a binary measurement on the data and resource with signed observable $`M=M_+-M_-`$, optimize the bias $`2P_{\mathrm{correct}}-1`$.

```math
\beta_b(a)=\sup_M
\frac{\mathrm{Tr}\!\left[M(F\otimes|\eta_a\rangle
\langle\eta_a|)\right]}{d^2}.
```

Always guessing plus already gives $`1/d`$. For example, at $`d=4`$ the priors are $`5/8`$ and $`3/8`$. An exact measurement must improve the success probability from $`5/8`$ to one.

**Why perfect bias is decisive.** At success one, the operator for the plus outcome on the data must act as the identity on the entire symmetric space and vanish on the antisymmetric space. Take traces of the two positive error effects on their respective sectors. Both traces vanish, so their positive square roots annihilate those sectors. Thus the only perfect effects are $`P_\pm`$. Conversely those effects give bias one. Below one, the bias is an average discrimination guarantee for the stated priors. It does not quantify worst-case measurement error.

Continue to [the exact protocol](protocol.md), [the limits on feedback](converse.md) or [general pure resources](spectrum.md).
