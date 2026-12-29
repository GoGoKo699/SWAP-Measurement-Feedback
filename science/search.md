# What can one reply bit buy in SWAP search?

A single reply can change which measurement Alice performs. Even its probability can depend on the input. To compare several possible defects against the same baseline, we need one forward-only experiment that accounts for **all** replies at once.

## A different decision on the same sectors

Here $`n`$ counts pairs of registers. Each register has dimension $`d\ge2`$. The labs get one specimen in a joint eigenspace of the pairwise SWAPs, with unknown signs. Bob must decide whether all signs are positive, with probability at least $`p\gt1/2`$ of being right on every allowed state. The specimen may be consumed. Charge $`k=\log_2 K`$ for a maximally entangled resource of Schmidt rank $`K`$ supplied up front. For integer Bell pairs take $`K=2^k`$.

Use the [communication model](model.md#which-messages-count) with free forward messages. On every path, at most $`b`$ bits travel from Bob to Alice, including any information in timing, silence or stopping. The public transcript determines who acts next. A choice of when to send a bit cannot encode a position for free.

Take the all-positive product of [normalized Werner states](model.md#the-approximate-task), then replace just site $`i`$ by the negative state. Let acceptance mean reporting all positive. For each $`i`$ the change in acceptance is at least $`g=2p-1`$. This comparison uses the two conditional states separately. The dimension-weighted prior of the single-pair test plays no role.

## Guess the whole reply and check it locally

Set $`L=2^b`$. The [row bound](converse.md#the-row-bound-for-interactive-protocols) fixes the reverse string to describe Alice's measurement. For search we turn this idea into a physical one-way protocol.

1. Share a uniform guess among the $`L`$ strings, independently of the input. Alice runs her original instruments using the guessed replies in order, sending every forward message. She can include the record of the public path.
2. Bob runs his original instruments on that path. At every reverse step he compares his actual reply to the guess privately. If the path ends early, he checks that the unused suffix is all zeros. A wrong reply, incompatible path or incorrect padding is a mismatch.
3. On a match Bob gives the original verdict. On a mismatch he gives a fair random verdict. He sends no indication of either event. Alice can finish her local procedure even if Bob has stopped checking.

Along a matching path both labs apply precisely the original local operations. Each original terminal path has **one** matching padded guess, including a path with no replies. Its joint probability with that guess is its original probability divided by $`L`$. This argument preserves correlations with all private outcomes. It never assumes that Alice's state conditioned on a real reply equals her state after simply guessing it.

For any input $`\rho`$, let $`a(\rho)`$ be the original acceptance probability. Summing the matched paths gives match probability $`1/L`$ and

```math
a_{\rm forward}(\rho)=
\frac{a(\rho)}{L}+\frac{1-1/L}{2}.
```

Every gap scales by exactly $`1/L`$, with the same specimen and the same resource. There is no postselection. The argument applies to adaptive finite trees, integrating over forward records when needed. The affine identity also passes to limits of effects at fixed budget. With one bit and 90% success the forward-only test succeeds with probability at least 70% and retains a gap of at least 0.4 at **every** site.

## A trap in conditioning on one reply

In this two-pair example, Bob can first learn both signs by full teleportation from Alice. He draws a reply with the probabilities below, sends it and receives an echo. He accepts according to the last two columns when the echo agrees. If both signs are negative he may always reject.

| Input | Probability of reply 0 | Accept given 0 | Accept given 1 |
|---|---|---|---|
| Both positive | 1/2 | 9/10 | 9/10 |
| Defect at 1 | 8/9 | 0 | 9/10 |
| Defect at 2 | 1/9 | 9/10 | 0 |

The actual acceptance probabilities are 0.9, 0.1 and 0.1. Each fixed reply has zero conditional gap at one site. Even the **joint** probabilities of acceptance and a chosen reply change by just 0.35 at one of the two sites. The two contributions are 0.35 and 0.45 in opposite orders. Equal averaging of conditional probabilities would assign 0.45 to each defect. Checking the guess and filling mismatches with a fair coin gives 0.7, 0.3 and 0.3. The [finite check](../verification/README.md) enumerates both guesses and both actual replies.

## What makes a gap of 0.4 enough?

The [search proof](https://github.com/GoGoKo699/Distributed-SWAP-Search/blob/fcbf404d991ae1f637028a1ac7c261c1c2fa3061/science/bounded-feedback.md) represents the positive Werner channel by a finite projective 2-design measurement with classical record $`X`$ and preparation of the conjugate state. A squared difference witness $`D^2`$ turns each gap into an entropy bound for that record given the other outputs and the reference. The record is an analytical device. The protocol receives no extra classical data. Across the full record the reference can supply at most $`\log_2 K`$ bits of correlation.

Combining that one-way estimate with the checked guess gives, for base-two logarithms,

```math
\begin{aligned}
\alpha &= \frac{d}{d+1}(1-1/d^2)^2,\\
h &= \log_2\frac{2d}{d+1},\\
k &\ge n\left[\alpha(g/L)^2\log_2 d-1-2h\right].
\end{aligned}
```

For one reverse bit and 90% success, the coefficient of $`n\log_2 d`$ in this lower bound tends to $`4/25`$. Teleporting all registers uses $`n\lceil\log_2 d\rceil`$ Bell pairs. Hence the cost remains $`\Theta(n\log_2 d)`$ for $`d\ge n^2`$ as $`n`$ grows. The same order holds for any fixed reverse budget and fixed $`p\gt1/2`$ as $`d`$ grows. This estimate does not determine the optimal leading constant or the full tradeoff for a growing budget. The resource here is maximally entangled, so the result does not settle the intermediate-budget optimum for a [general pure spectrum](spectrum.md).
