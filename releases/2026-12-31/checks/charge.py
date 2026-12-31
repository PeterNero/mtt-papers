"""Finite incidence, trace normalization and transport tests, without a fit.
Requires python-flint and sympy. These are not measurements of gauge couplings.
"""
from flint import arb, ctx
from sympy import symbols, expand

if not __debug__:
    raise RuntimeError("Enable assertions")


def incidence():
    # Report all fermions left-handed, including conjugate singlets.
    quark, up, down, lepton, charged, neutral = y = (1, -4, 2, -3, 6, 0)
    weights = (6, 3, 3, 2, 1, 1)
    assert 2*quark + up + down == 3*quark + lepton == 0
    assert all(sum(n*q**p for n, q in zip(weights, y)) == 0 for p in (1, 3))
    # Centre of SU3 x SU2 x U1 in units of one sixth of a turn.
    kernel = []
    for c in range(3):
        for s in range(2):
            for t in range(6):  # charged singlet already forces this range
                phase = (2*c + 3*s, -2*c, -2*c, 3*s, 0, 0)
                if all((a+t*q) % 6 == 0 for a, q in zip(phase, y)):
                    kernel.append((c, s, t))
    assert set(kernel) == {(t % 3, t % 2, t) for t in range(6)}
    assert (3*sum(weights), 3*(3+1), 4*(3*(3+3)+3+2)) == (48, 12, 92)
    print("Z/6 centre; anomaly sums zero; 3 copies: 48, 12, 92/96")


def trace_test():
    q, l, u, d, e, x, y = symbols("q l u d e x y")
    h = q/6 + 4*u/3 + d/3 + l/2 + e
    w, c = (3*q+l)/2, q+(u+d)/2
    assert [v.subs({a: 3 for a in [q,l,u,d,e]}) for v in (h,w,c)] == [10,6,6]
    assert expand(h-3*w+4*c/3-2*(u-q)-(d-q)-(e-l)) == 0
    assert expand(h-3*w-2*c/3-(u-q)-(e-l)+4*q) == 0
    picked = {q: 12*x, l: 12*y, u: 6*x, d: 6*x, e: 6}
    Y, W, C = [expand(3*v.subs(picked)) for v in (3*h/5, w, c)]
    assert expand(Y-(108*x+54*y+54)/5) == W-54*x-18*y == C-54*x == 0
    assert expand(5*Y-9*W-2*C-54*(1-9*x-2*y)) == 0
    assert expand(5*Y-9*W+4*C-54*(1-3*x-2*y)) == 0
    print("3/5 convention and both density identities verified")


def orientations():
    # A and Q are Hermitian BEFORE split specialization; use [Q,A]^* = -[Q,A],
    # not complex conjugation inside the residue field. A nonzero minor
    # proves independence; the Gram determinant is then positive over C.
    from terminal import GRAM
    from flint import nmod_mat
    p = 18433
    Q = nmod_mat([[6,1,1],[1,3,1],[1,1,3]],p)
    for name in "uden":
        a = nmod_mat(GRAM[name],p)
        x = Q*a-a*Q
        y = x*a+a*x
        m = nmod_mat([[int(x[i,j]),int(y[i,j])] for i in range(3) for j in range(3)],p)
        assert m.rank() == 2
    print("Nonstationarity tests: four pairs of independent commutators")


def pair_test():
    from terminal import GRAM
    from flint import nmod_mat
    from sympy import eye, kronecker_product, Matrix
    def lift(x,y):
        return (kronecker_product(Matrix(GRAM[x]),eye(3))
                + kronecker_product(eye(3),Matrix(GRAM[y])))
    def bracket(t):
        return kronecker_product(t,eye(9))-kronecker_product(eye(9),t.T)
    A, B = lift("u","e"), lift("d","n")
    def rank(m):
        return nmod_mat([[int(z) for z in row] for row in m.tolist()],18433).rank()
    assert rank(bracket(A)) == 72
    assert rank(bracket(A).col_join(bracket(B))) == 80
    print("Pair family test: simple spectrum 72 and scalar joint commutant 80")


def common_time():
    ctx.prec = 200
    T = (4*(79*arb.pi()/448).sin()**2).log()/4
    C = arb(14)/3 + 6*T/7*52885889/2104433760
    L = 3 + T + 3*(C-arb(14)/3)/4
    E = L+C
    assert 0 < L < E < 15
    time = arb(448).log()/15
    x, y = (-time*E).exp(), (-time*L).exp()
    a = (108*x+54*y+54)/(5*(54*x+18*y))
    b = 54*x/(54*x+18*y)
    assert abs(a-arb("1.9568437044693519")) < arb("1e-15")
    assert abs(b-arb("0.3098373950028702")) < arb("1e-15")
    assert a-(9+2*b)/5 > arb("0.03290874")
    assert 1-9*x-2*y > arb("0.02319459")
    assert 1-9/(5*a) > arb("0.08015")
    residual = lambda t: 9*(-E*t).exp()+2*(-L*t).exp()-1
    lo, hi = arb("0.40221294"), arb("0.40221295")
    assert residual(lo) > 0 > residual(hi)
    assert (-15*hi).exp() > arb("0.00239782") > arb(1)/448
    print("a, b, Jensen upper bound:", a, b, 9*x+2*y)


if __name__ == "__main__":
    incidence()
    trace_test()
    orientations()
    pair_test()
    common_time()
