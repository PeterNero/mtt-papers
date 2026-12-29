"""Arithmetic of the printed frequency enclosures and two-contact tests.

The input brackets are derived profile summaries, not independently
estimated masses. No private source archive is required for this check.
"""
from itertools import product, combinations
from math import isqrt
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")

Q = sp.Rational
x = sp.Symbol("x")
F = 64*x**5-384*x**4+864*x**3-892*x**2+409*x-64
S = 10**17
BOUNDS = {"up":[1291499947163,761147630162930,102542721110437000],
          "electron":[291591564275,60291886945337,1013971148490693]}


def bands():
    out = []
    for (lo,hi),m in sp.Poly(F,x).intervals(eps=Q(1,S**2)):
        a = isqrt(int(lo*S**2))
        assert m == 1 and 0 < a < 2*S-2
        assert a*a <= S**2*lo <= S**2*hi <= (a+2)**2
        out.append(a)
    assert len(out) == 5
    return out


def gap(a):
    t = sorted(a)
    return min(y-x for x,y in zip(t,t[1:]))


def separate(name, values):
    # Both factors lie in [b,b+2]/S. Absolute product error < 10/S,
    # including floor rounding. Comparing two sums costs at most 80/S.
    roots = bands()
    sets = []
    for a in values:
        assert 0 < a < 2*S-2
        rates = [0]+[k*(a*b//S) for b in roots for k in (-1,1)]
        diff = {p-q for p,q in product(rates,repeat=2) if p != q}
        assert len(set(rates)) == 11 and len(diff) == 60
        for t in diff:
            assert sum(p-q == t for p,q in product(rates,repeat=2)) == (1 if t in {2*r for r in rates} else 2)
        sets.append(diff)
    all_d = [0]+[t for ds in sets for t in ds]
    both = [u+v for a,b in combinations(sets,2) for u,v in product(a,b)]
    same = {u+v for a in sets for u,v in product(a|{0},repeat=2)}
    tagged = sorted([(t,0) for t in same]+[(t,1) for t in both])
    dist = min(y-x for (x,u),(y,v) in zip(tagged,tagged[1:]) if u != v)
    assert len(both) == 10800
    assert min(gap(all_d),gap(both),dist) > 80+S//(10**7 if name=="up" else 10**9)
    print(name, len(all_d)-1, "differences,",len(both),"separated cross sums")


def centre():
    I = sp.eye(3)
    w = (-1+sp.I*sp.sqrt(3))/2
    R = sp.Matrix([[0,0,1],[1,1,0],[0,0,1]])
    A = (sp.kronecker_product(R,I)+sp.kronecker_product(I,R.T))/2
    B = A*A.H
    p = I.reshape(9,1)
    K = sp.Matrix.hstack(*[(B**k)*p for k in range(7)])
    assert K.rank() == 6 and B.rank() == 8
    assert ((B*(64*B**5-384*B**4+864*B**3-892*B**2+409*B-64*sp.eye(9)))*p).is_zero_matrix
    assert (B.charpoly(x).as_expr()-x*(16*x**3-32*x**2+12*x-1)*F/1024).expand() == 0
    M = sp.Matrix.hstack(R.reshape(9,1),sp.diag(0,-w.conjugate(),-w).reshape(9,1))
    assert (M.H*M/3).expand() == sp.Matrix([[4,1],[1,2]])/3
    assert (M.H*p*p.T*M/9).expand() == sp.Matrix([[4,2],[2,1]])/9
    print("Cyclic subspace and excursion Gram pass")


def contacts():
    u,v = sp.symbols("u v")
    d = (0,1,Q(1,2))
    basis = list(product(range(3),repeat=2))
    def band(z):
        return sum(t%3 != 0 for t in z)
    assert sp.Matrix([[1,4,4],[1,1,-2],[1,-2,1]])*sp.Matrix(d) == sp.Matrix([6,0,Q(-3,2)])
    for n in basis:
        amp = sum(d[band((n[0]-m[0],n[1]-m[1]))]*(1,u,v)[band(m)]*d[band(m)] for m in basis)
        amp = sp.sympify(amp)
        if n == (0,0):
            assert amp == 4*u+v
        assert amp.subs({u:1,v:1}) == (5,Q(7,2),Q(17,4))[band(n)]
    c,t = sp.symbols("c t",real=True)
    lhs = 3*(1+2*x*x*(2*c*c-1))-(1+2*x*c)**2-3*x*t-9*Q(11,168)
    rhs = 3*x*(1-t-c*c/2)+(3*x/2-6*x*x)*c*c+14*(x*c-Q(1,7))**2+(Q(1,4)-x)*(3+6*(Q(1,4)+x))
    assert (lhs-rhs).expand() == 0
    print("Elastic pair, shift-restart identity pass")


if __name__ == "__main__":
    centre()
    contacts()
    for key, row in BOUNDS.items():
        separate(key,row)
