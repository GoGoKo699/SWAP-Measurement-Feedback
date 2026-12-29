"""Finite, deterministic checks for distributed SWAP measurement. Requires NumPy."""

from fractions import Fraction
from itertools import permutations, product
from math import sqrt

import numpy as np

TOL = 1e-11


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def check_matrix(observed, expected, label):
    error = np.linalg.norm(observed - expected, ord=2)
    require(error < TOL, f"{label} has operator norm error {error:.3g}")
    return error


def swap(d):
    return np.eye(d * d).reshape(d, d, d, d).swapaxes(0, 1).reshape(d * d, d * d)


def bell_table(size, binary):
    """Bell bras. The phase convention fixes the receiver's correction."""
    bra = np.zeros((size, size, size, size), complex)
    for u, v, x in product(range(size), repeat=3):
        if binary:
            shifted = x ^ u
            phase = (-1) ** ((v & x).bit_count())
        else:
            shifted = (x + u) % size
            phase = np.exp(2j * np.pi * v * x / size)
        bra[u, v, x, shifted] = phase / sqrt(size)
    unitary = bra.reshape(size**2, size**2)
    check_matrix(unitary.conj().T @ unitary, np.eye(size**2), "Bell basis")
    return bra


def switched_leg(bra, alice):
    """Local flag circuit, retaining all Bell records and the receiver output."""
    t = len(bra)
    labels = 1 + t * t
    # Axes: flag, shift, phase, output, input, resource slot.
    leg = np.zeros((2, t, t, t, t, labels), complex)
    for x in range(t):
        # On the first arm X and R swap, S starts in a uniform superposition.
        leg[0, :, :, x, x, 0] = bra[:, :, 0, :].sum(axis=-1) / sqrt(t)
    for j, k in product(range(t), repeat=2):
        send, receive = (j, k) if alice else (k, j)
        leg[1, :, :, receive, :, 1 + j * t + k] = bra[:, :, :, send]
    matrix = leg.reshape(-1, t * labels)
    check_matrix(matrix.conj().T @ matrix, np.eye(t * labels), "local instrument")
    return leg.sum(axis=0)  # Each slot has only one possible flag.


def switched_records(t, binary):
    """Each yield retains the individual resource slots before flag readout."""
    bra = bell_table(t, binary)
    alice, bob = switched_leg(bra, True), switched_leg(bra, False)
    shift = np.arange(t)
    for u, v, w, h in product(range(t), repeat=4):
        # Alice receives w only. Bob receives both u and v.
        a, b = alice[u, v].copy(), bob[w, h].copy()
        a[:, :, 1:] = a[shift ^ w if binary else (shift + w) % t, :, 1:]
        correction = sqrt(t) * bra[u, v].conj()
        b[:, :, 1:] = np.einsum("oj,jyi->oyi", correction, b[:, :, 1:])
        for z in range(t):
            # Alice sends z. Bob removes the residual phase on his second flag.
            maps = np.einsum("xi,oyi->ioxy", a[z], b)
            maps[1:] *= sqrt(t) * bra[w, h, z].sum().conj()
            yield maps


def common_records(m):
    """Teleport Alice's common register to Bob, then swap there on flag one."""
    bra = bell_table(m, True)
    for u, v in product(range(m), repeat=2):
        # The common Schmidt slot labels the second Bell input and Bob's half.
        sender = bra[u, v]
        direct = np.einsum("oi,xi,py->iopxy", sqrt(m) * sender.conj(), sender, np.eye(m))
        yield direct, direct.swapaxes(1, 2)


def records(d, m, t, binary):
    """Combine both registers and restrict the two inputs to the padded image."""
    D = m * t
    common = list(common_records(m))
    for small in switched_records(t, binary):
        for direct, exchanged in common:
            arms = []
            for large, little in ((direct, small[:1]), (exchanged, small[1:])):
                block = np.einsum("iopxy,jquv->ijopqxuyv", large, little)
                arms.append(block.reshape(-1, m * m * t, D, D)[:, :, :d, :d])
            yield np.concatenate(arms).reshape(m + m * t * t, m * m * t, d * d)


def rectangular_weights():
    """Average the resource density over all injections into ranks 2 and 8."""
    left, right = np.array([1., 2.]), np.array([2., 3., 4., 5.])
    norm = sqrt(left @ left + right @ right)
    samples = []
    for first, second in product(permutations(range(2)), permutations(range(8), 4)):
        amplitude = np.zeros(10)
        amplitude[list(first)] = left / norm
        amplitude[2 + np.array(second)] = right / norm
        samples.append(amplitude)
    require(len(samples) == 3360, "injection count")
    states = np.stack(samples)
    return states.T @ states / len(states), 2 * left.sum() * right.sum() / (norm**2 * 4)


def check_protocol(d, m, t, binary, rectangular=False):
    """Sum the two flag parities over every classical record and output."""
    slots = m + m * t * t
    ident = np.eye(d * d)
    flip = swap(d)
    if rectangular:
        rho, visibility = rectangular_weights()
    else:
        a = np.r_[np.ones(m), np.ones(m * t * t) / t] / sqrt(2 * m)
        rho, visibility = np.outer(a, a), 1.
    effects = np.zeros((2, d * d, d * d), complex)
    response = np.zeros((slots, slots), complex)
    outgoing = np.arange(d * d).reshape(d, d).T.ravel()
    count = 0
    for maps in records(d, m, t, binary):
        count += 1
        # Sum the two X-basis flag outcomes of each parity. The first m slots
        # have flag 00, the others 11. Each flag pair contributes a factor 1/4.
        if rectangular:
            for index, sign in enumerate((1, -1)):
                signs = np.r_[np.ones(m), sign * np.ones(slots - m)]
                density = rho * np.outer(signs, signs)
                weighted = (density @ maps.reshape(slots, -1)).reshape(maps.shape)
                effects[index] += np.einsum("iox,ioy->xy", maps.conj(), weighted) / 2
        else:
            low = np.einsum("i,iox->ox", a[:m], maps[:m])
            high = np.einsum("i,iox->ox", a[m:], maps[m:])
            for index, arm in enumerate((low + high, low - high)):
                effects[index] += arm.conj().T @ arm / 2
        # Compress the signed measurement against SWAP, one slot pair at a time.
        response[:m, m:] += np.einsum(
            "iox,jox->ij", maps[:m].conj(), maps[m:][:, :, outgoing]
        ) / d**2
    require(count == m**2 * t**5, "transcript count")
    response += response.conj().T
    errors = [check_matrix(effects[0] + effects[1], ident, "normalization")]
    for effect, sign in zip(effects, (1, -1)):
        errors.append(check_matrix(effect, (ident + sign * visibility * flip) / 2, "effect"))
    require(abs(np.trace(rho @ response) - visibility) < TOL, "compressed bias")
    require(np.linalg.norm(response, 2) <= 1 + TOL, "contraction")
    require(np.abs(response).max() <= 1 / d + TOL, "entry bound")
    require(np.linalg.norm(response, axis=1).max() <= sqrt(t / d) + TOL, "row bound")
    group = "bitwise" if binary else "cyclic"
    print(f"{group:7}  d={d} m={m} t={t}  records={count:4}  "
          f"visibility={visibility:.8f}  max error={max(errors):.2e}")


def check_qubit_conversion():
    """At d=2 Alice can deterministically isolate a Bell pair without feedback."""
    amplitudes = np.array([1., .5, .5, .5, .5]) / sqrt(2)
    filters = np.column_stack((np.full(4, .5), np.eye(4)))
    check_matrix(np.diag((filters**2).sum(axis=0)), np.eye(5), "filter completeness")
    flip, ident = swap(2), np.eye(4)
    projectors = ((ident + flip) / 2, (ident - flip) / 2)
    effects = np.zeros((2, 4, 4), complex)
    for slot, factors in enumerate(filters, start=1):
        # Alice tells Bob which two Schmidt slots to identify with a qubit.
        pair = (factors * amplitudes)[[0, slot]]
        for direct, _ in common_records(2):
            transfer = np.einsum("i,iopxy->opxy", pair, direct).reshape(4, 4)
            for effect, projector in zip(effects, projectors):
                effect += transfer.conj().T @ projector @ transfer
    for effect, projector in zip(effects, projectors):
        check_matrix(effect, projector, "qubit conversion and local measurement")
    print("One-way qubit conversion and local SWAP test passed.")


def check_arithmetic():
    for n in range(2, 65):
        d = 1 << n
        # The entry and row estimates exclude every reply budget below n.
        require(2 * (d - 1)**2 > d**2, "feedback threshold")
        # The squared Schmidt weights are proportional to (d², 1, ..., 1).
        total = 2 * d**2
        require(d * d**2 > total, "majorization obstruction")
    for d in range(2, 25):
        for replies in (1, 2, 4, 8, 16, 32):
            for r in range(1, d + 1):
                for s in range(r, min(d * d // r, d * replies) + 1):
                    t = 1
                    while t * d < s:
                        t *= 2
                    m = max((d + t - 1) // t, r)
                    require(t <= replies and r <= m and s <= m * t * t, "support fit")
                    require(d <= m * t <= 2 * d, "padding cost")
    print("Integer feedback and support bounds passed.")


def check_reply_reduction():
    """Input-dependent replies. All path probabilities are exact fractions."""
    half, high = Fraction(1, 2), Fraction(9, 10)
    rows = (
        (half, (high, high)),
        (Fraction(8, 9), (0, high)),
        (Fraction(1, 9), (high, 0)),
    )
    joint = []
    forward = []
    unchecked = []
    for index, (p_zero, accept) in enumerate(rows):
        prob = (p_zero, 1 - p_zero)
        joint.append(tuple(prob[r] * accept[r] for r in range(2)))
        match = checked = ignored = 0
        for guess, actual in product(range(2), repeat=2):
            weight = half * prob[actual]
            if guess == actual:
                match += weight
                checked += weight * accept[actual]
                ignored += weight * accept[actual]
            else:
                checked += weight * half
                # An inconsistent echo never occurs in the original protocol.
                # Bob knows both signs here and could answer incorrectly on it.
                ignored += weight * int(index != 0)
        require(match == half, "total match probability")
        require(checked == half * sum(joint[-1]) + half**2, "affine identity")
        forward.append(checked)
        unchecked.append(ignored)

    require([sum(row) for row in joint] == [high, 1 - high, 1 - high], "actual law")
    require(forward == [Fraction(x, 10) for x in (7, 3, 3)], "checked guesses")
    for r in range(2):
        gaps = [joint[0][r] - row[r] for row in joint[1:]]
        require(sorted(gaps) == [Fraction(7, 20), Fraction(9, 20)], "joint gaps")
        require(any(row[r] == high for _, row in rows[1:]), "blind conditional branch")
    for i in (1, 2):
        require(forward[0] - forward[i] == Fraction(2, 5), "simultaneous gaps")
        require(sum(rows[i][1]) * half == Fraction(9, 20), "wrong conditional average")
        require(unchecked[0] < unchecked[i], "unchecked echo can reverse the gap")

    # An early terminal path uses a single all-zero suffix, even with no replies.
    for b in range(5):
        guesses = list(product(range(2), repeat=b))
        for length in range(b + 1):
            for path in product(range(2), repeat=length):
                matches = [s for s in guesses if s[:length] == path and not any(s[length:])]
                require(matches == [path + (0,) * (b - length)], "unique padded match")
    print("Checked reply guesses, simultaneous gaps and early stopping passed.")


if __name__ == "__main__":
    check_arithmetic()
    check_qubit_conversion()
    check_reply_reduction()
    for dimension in (2, 4):
        check_protocol(dimension, 1, dimension, True)
    for dimension in (2, 3, 4, 5):
        check_protocol(dimension, 1, dimension, False)
    check_protocol(3, 2, 2, True, rectangular=True)
