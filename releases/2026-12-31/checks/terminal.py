"""Finite rank certificates for the last-visitor experiment of Full Q79 12.

Numerical inputs: reductions of Y_i Y_i^* and the two normalized launch
velocities. Matrix entries are residues, not measured charge amplitudes.
This verifies lower minors, not controllability of a physical apparatus.
Requires numpy and python-flint.
"""
from itertools import combinations
import numpy as np
from flint import nmod_mat

if not __debug__:
    raise RuntimeError("Enable assertions")

I = np.eye(3, dtype=np.int64)
Z = np.roll(I, 1, axis=0)
# All four left matrices in their common bases, i=6531 mod 18433.
GRAM = {
    "u": [[776, 3730, 17185], [2735, 15422, 17648], [12764, 8951, 6732]],
    "d": [[15792, 5109, 13639], [10838, 8884, 13875], [8574, 6812, 3442]],
    "e": [[12950, 0, 0], [0, 256, 0], [0, 0, 13233]],
    "n": [[15434, 10976, 16990], [4622, 16606, 460], [9184, 15624, 12580]],
}
# The down-sector eigenvalue test uses the second specialization.
DOWN = [[44651, 46661, 2248], [16212, 4750, 30110], [35450, 2878, 57009]]
ROOTS = {"u": (4025, 4176, 14729), "d": (55807, 38432, 12171),
         "e": (13233, 12950, 256), "n": (0, 17696, 8491)}


def rank(matrix, p):
    return nmod_mat(matrix.tolist(), p).rank()


def mul(a, b, j, p):
    """Coefficient of t^j, with reduction between products."""
    return sum(a[k] @ b[j-k] for k in range(j+1)) % p


def motion(p, unit, root, writer, order=12):
    w = ((unit*root-1)*pow(2, -1, p)) % p
    assert (unit**2+1) % p == (w*w+w+1) % p == 0
    x = np.diag([1, w, w*w % p])
    assert not np.any((x@Z-w*(Z@x)) % p)
    if writer == 0:
        F = np.array([[0, 1, 0], [1, 0, -1], [0, -1, 0]])*pow(2, -1, p) % p
    else:
        F = np.array([[0, -2, 1], [-2, 0, 1], [1, 1, 0]])
    # Empty evolution. Store forward and inverse series separately since
    # complex conjugation is not an automorphism of the split prime field.
    H = [-unit*F % p]
    L = [[x], [Z], [x@x % p], [Z.T]]
    for j in range(order):
        def loop(i, step):
            a, b, c, d = (L[(i+step*r) % 4] for r in range(4))
            ab = [mul(a, b, k, p) for k in range(j+1)]
            cd = [mul(c, d, k, p) for k in range(j+1)]
            return mul(ab, cd, j, p)
        def alternating(start, step):
            return sum((-1)**k*loop(start+step*k, step) for k in range(4)) % p
        dK = (w*alternating(1, -1)-(w*w % p)*alternating(0, 1)) % p
        for sign, link in zip((1, -1, 1, -1), L):
            v = (mul(H, link, j, p)-mul(link, H, j, p)) % p
            link.append(sign*pow(j+1, -1, p)*v % p)
        H.append(dK*pow(6*(j+1), -1, p) % p)

    U, V, Us, Vs = L
    Q, P, R, Rs, S, Ss = [], [], [], [], [], []
    def jordan(D):
        return ((np.kron(D, I)+np.kron(I, D.T)) % p)*pow(2, -1, p) % p
    for j in range(order+1):
        e = I if j == 0 else 0*I
        assert np.array_equal(mul(U, Us, j, p), e)
        assert np.array_equal(mul(V, Vs, j, p), e)
        Q.append((2*e-U[j]-Us[j])*pow(3, -1, p) % p)
        P.append(((2*e-(w*w % p)*U[j]-w*Us[j]) % p)*pow(3, -1, p) % p)
        R.append(jordan(Q[j]+mul(V, P, j, p)))
        Rs.append(jordan(Q[j]+mul(P, Vs, j, p)))
        S.append(jordan((e+U[j]-2*Us[j])*pow(3, -1, p) % p))
        Ss.append(jordan((e+Us[j]-2*U[j])*pow(3, -1, p) % p))
    return [(R, Rs), (S, Ss)]


def brackets(family, curves, p):
    D = [np.kron(GRAM[a], mul(T, star, j, p)) % p
         for a, (T, star) in zip(family, curves) for j in (0, 1)]
    even = [(x@y-y@x) % p for x, y in combinations(D, 2)]
    layer = D[0][None, :, :]
    rows = [layer]
    for _ in range(4):
        layer = np.concatenate([(B@layer-layer@B) % p for B in even])
        rows.append(layer)
    W = np.concatenate(rows).reshape(-1, 729)
    assert W.shape == (1555, 729) and rank(W, p) == 729


def propagators(curve, b, p, unit):
    T, star = curve
    size = 18 if b else 9
    H = [np.block([[0*t, b*t % p], [a, 0*t]]) if b else 0*t for t, a in zip(T, star)]
    F = [np.eye(size, dtype=np.int64)]
    B = [F[0]]
    for j in range(len(T)-1):
        f = unit*pow(j+1, -1, p) % p
        F.append(f*mul(F, H, j, p) % p)
        B.append(-f*mul(H, B, j, p) % p)
        assert not mul(F, B, j+1, p).any()
    return [m[:, :9] for m in F], [n[:9, :] for n in B]


def corners(name, curve, p, unit):
    A = np.array(DOWN if name == "d" else GRAM[name])
    roots = ROOTS[name]
    assert len(set(roots)) == 3 and all(rank((A-b*I) % p, p) == 2 for b in roots)
    blocks = [propagators(curve, b, p, unit) for b in roots]
    for F, _ in blocks:
        for _, B in blocks:
            coeff = [sum(np.kron(F[k], B[j-k].T) for k in range(j+1)) % p
                     for j in range(len(B))]
            M = np.hstack(coeff)
            assert rank(M, p) == M.shape[0]
    return sum(F[0].shape[0] for F, _ in blocks)


def moving_axis(writer):
    """Check cubic rigidity. An upper triangular block tracks the first
    finite-duration correction. It is essential for the second writer.
    """
    from itertools import combinations_with_replacement
    p, unit = 18433, 6531
    w = ((unit*4167-1)*pow(2, -1, p)) % p
    X = np.diag([1, w, w*w % p])
    F = np.array([[0, -2, 1], [-2, 0, 1], [1, 1, 0]])
    G = np.array([[0, 639, 107], [-639, 0, -532], [-107, 532, 0]])
    if not writer:
        F = np.array([[0, 1, 0], [1, 0, -1], [0, -1, 0]])*pow(2, -1, p) % p
        G *= 0
    m = 128
    L = np.zeros((m, 4, 6, 6), dtype=np.int64)
    L[0] = [np.kron(np.eye(2, dtype=np.int64), A) for A in (X, Z, X@X % p, Z.T)]
    K = np.zeros((m, 1, 6, 6), dtype=np.int64)
    K[0, 0] = np.block([[-unit*F, G*pow(125, -1, p)], [0*I, -unit*F]]) % p
    pairs = np.zeros((m, 8, 6, 6), dtype=np.int64)
    a = [0, 1, 2, 3, 1, 0, 3, 2]
    b = [1, 2, 3, 0, 0, 3, 2, 1]
    c = [2, 3, 0, 1, 6, 7, 4, 5]
    signs = np.array([1, -1, 1, -1], dtype=np.int64)[:, None, None]
    for k in range(m-1):
        inv = pow(k+1, -1, p)
        left = K[:k+1]@L[k::-1]
        right = L[:k+1]@K[k::-1]
        L[k+1] = (left-right).sum(axis=0)*signs*inv % p
        pairs[k] = (L[:k+1, a]@L[k::-1, b]).sum(axis=0) % p
        loops = (pairs[:k+1]@pairs[k::-1, c]).sum(axis=0) % p
        torque = (signs*(w*loops[4:]-(w*w % p)*loops[:4])).sum(axis=0) % p
        K[k+1, 0] = torque*pow(6*(k+1), -1, p) % p
    curves = L[:, 0]+L[:, 2]
    curves[0] += np.eye(6, dtype=np.int64)
    e = np.stack((curves[:, :3, :3], curves[:, :3, 3:]), axis=1)*pow(3, -1, p) % p
    def certify(q):
        A, B = (q[:, i].reshape(len(q), -1) for i in range(2))
        d = rank(A, p)
        return d, rank(np.block([[A, B], [0*A, A]]), p)-d
    linear = certify(e)
    e[0, 0] = (e[0, 0]-I*pow(3, -1, p)) % p
    v = e.reshape(m, 2, 9)[:, :, :8]
    product = np.zeros((m, 2, 8, 8), dtype=np.int64)
    for k in range(m):
        product[k, 0] = (v[:k+1, 0].T@v[k::-1, 0]) % p
        product[k, 1] = (v[:k+1, 1].T@v[k::-1, 0]+v[:k+1, 0].T@v[k::-1, 1]) % p
    gradient = np.zeros((m, 8, 2, 120), dtype=np.int64)
    for col, indices in enumerate(combinations_with_replacement(range(8), 3)):
        for j in indices:
            rest = list(indices)
            rest.remove(j)
            gradient[:, j, :, col] += product[:, :, rest[0], rest[1]]
    cubic = certify(gradient.reshape(-1, 2, 120) % p)
    assert (linear, cubic) == (((8, 9), (119, 120)) if writer else ((9, 9), (120, 120)))
    print("Moving axis and symmetric cubic ranks (constant, through linear)", linear, cubic)


def verify():
    weights = (12, 0, 0, 0, 0, -3, -3, -3, -3)
    assert [sum(g**k for g in weights) for k in (1, 2, 3)] == [0, 180, 1620]
    for d, e in ((-8, -2), (-5, -1), (-1, 0), (0, 0)):
        # d is twice a spectral value of M; e twice the value of L.
        assert -d*(d+1)*(2*d+31) == 420*e
    for writer in range(2):
        moving_axis(writer)
        dims = {}
        for p, unit, root in ((18433, 6531, 4167), (61441, 28946, 28845)):
            curves = motion(p, unit, root, writer)
            if p == 18433:
                for family in ("ud", "en"):
                    brackets(family, curves, p)
            for name in ("uen" if p == 18433 else "d"):
                dims[name] = corners(name, curves[int(name in "dn")], p, unit)
        ranks = [sum(dims[n]**2 for n in pair) for pair in ("ud", "en")]
        assert ranks == [5832, 4941]
        print("PASS witness", writer+1, "odd bracket ranks 729,729; sector sizes", dims, "ranks", ranks)


if __name__ == "__main__":
    verify()
