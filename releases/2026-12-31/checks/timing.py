"""Short-visit and ordered-link witnesses. Requires sympy and python-flint.
All calculations are at the specified 3 by 3 mark, not a cosmological clock.
"""
from itertools import product
from math import comb
import sympy as s
from flint import nmod_mat

if not __debug__:
    raise RuntimeError("Enable assertions")

I, ii, O = s.eye(3), s.I, s.zeros(3)
w = (-1+ii*s.sqrt(3))/2
Z = I[:, [1, 2, 0]]
Q, P = s.diag(0, 1, 1), s.diag(1, 0, 1)
R, S = Q+Z*P, s.diag(0, -w.conjugate(), -w)
F = (s.Matrix([[0,1,0],[1,0,-1],[0,-1,0]])/2,
     s.Matrix([[0,-2,1],[-2,0,1],[1,1,0]]))
comm = lambda a, b: a*b-b*a
J = lambda m: (s.kronecker_product(m, I)+s.kronecker_product(I, m.T))/2
square = lambda m: (J(m)*J(m).H).expand()
B, G = square(R), square(S)
dR = lambda h, k: ii*(comm(h,Q)+Z*comm(h,P)+comm(k,Z)*P)
vec = lambda m: m.reshape(m.rows*m.cols, 1)
axes = [I[:,j]*I[:,j].T for j in range(3)]
for j in range(3):
    for k in range(j+1, 3):
        e = I[:,j]*I[:,k].T
        axes.extend((e+e.T, ii*(e-e.T)))
pi = lambda a: a-s.diag(*a.diagonal())
pz = lambda a: (2*a-Z*a*Z.T-Z.T*a*Z)/3
inverse = lambda a: (3*a-pi(a)-pz(a))/2


def launch(m, z, value):
    u = vec(m)
    def impulse(form):
        def dual(leg):
            return sum((x*form(x,O)/s.trace(x*x) if leg == 0 else
                        x*form(O,x)/s.trace(x*x) for x in axes), O)
        return dual(0), dual(1)
    def read(wave):
        return s.im((u.H*wave*u)[0].expand())
    h,k = impulse(lambda a,b: -z*read(J(dR(a,b))*J(R).H)/3)
    a0 = inverse(h+k)
    assert h-pi(a0) == -value and k-pz(a0) == value
    if m == I-P:
        # Correction from actual duration, not a free velocity.
        dQ,dP,dZ = ii*comm(h,Q)/3, ii*comm(h,P)/3, ii*comm(k,Z)/3
        R1 = dQ+dZ*P+Z*dP
        def correction(a,b):
            D1 = ii*(comm(a,dQ)+dZ*comm(a,P)+Z*comm(a,dP)
                     +comm(b,dZ)*P+comm(b,Z)*dP)
            return -2*z*read(J(D1)*J(R).H+J(dR(a,b))*J(R1).H/4)/15
        h1,k1 = impulse(correction)
        du = ii*(comm(h,pi(a0))-pi(comm(h,a0)))/3
        dv = ii*(comm(k,pz(a0))-pz(comm(k,a0)))/3
        a1 = inverse(h1+k1-du-dv)
        f1 = (k1-dv-pz(a1)-ii*comm(a0,value)/3).expand()
        assert f1 == ii*s.Matrix([[0,639,107],[-639,0,-532],[-107,532,0]])/125


def structure():
    assert G.eigenvals() == {1:2, s.Rational(1,4):6, 0:1}
    assert (B*G*B**2*G**2).trace() == s.Rational(11041,2048)
    for i, j in product((1,2), repeat=2):
        assert (B**i*G**j).trace() > 0
    assert (J(R).rank(), J(S).rank()) == (8,8)
    D = s.Matrix.hstack(*(vec(dR(a,O)) for a in axes[3:]),
                        *(vec(dR(O,b)) for b in axes))
    assert D.as_real_imag()[0].col_join(D.as_real_imag()[1]).rank() == 12
    diag = s.Matrix.hstack(*(ii*comm(b,Z).diagonal().T for b in axes))
    assert s.Matrix.vstack(*diag.as_real_imag()).rank() == 4
    flip = I[:,[0,2,1]]
    rev = lambda m: flip*m.T*flip
    K = s.Matrix.hstack(*(vec(rev(x.reshape(3,3))) for x in s.eye(9).columnspace()))
    assert rev(R) == R and rev(S) == S.H
    assert K*K == s.eye(9) and B*K == K*B and G*K == K*G
    def adjoint(x):
        return s.kronecker_product(x,s.eye(9))-s.kronecker_product(s.eye(9),x.T)
    A = 4*adjoint(B).col_join(adjoint(G))
    assert all(v.is_Integer for v in A)
    assert nmod_mat([[int(z) for z in row] for row in A.tolist()],1009).rank() == 79
    print("Pair derivative 12; relative diagonal 4; commutator 79; last word 11041/2048")


def currents():
    v = vec(I)
    powers = [B**k*v for k in range(4)]
    d = lambda a,b:(powers[a].T*G*powers[b])[0]/3
    assert [(v.T*powers[2])[0]/3,d(1,0),d(2,0),d(3,0),d(2,2)] == [
        s.Rational(13,6),1,s.Rational(5,3),s.Rational(35,12),s.Rational(887,192)]
    t = (-282*powers[1]+320*powers[2]-96*powers[3]).reshape(3,3)
    assert (t+t.T)/2 == s.diag(-42,-43,-43)
    c = powers[2].reshape(3,3)
    assert list(c.diagonal()) == [s.Rational(3,2),s.Rational(5,2),s.Rational(5,2)]
    assert [c[1,2],c[2,1]] == [s.Rational(1,4),s.Rational(1,2)]
    assert sum(z*z for i,z in enumerate(powers[1]) if i%4!=0)/12 == s.Rational(1,12)
    a,u,b,h,f,phase = s.symbols("a u b h f phase",real=True)
    H = s.Matrix([[a,u,b],[u,h,f],[b,f,-a-h]])
    T = s.Matrix([[1,0,0],[0,0,1],[1,0,-2]])
    for offset, expected in [(False,s.Rational(673,240)),(True,s.Rational(437,210))]:
        M = T+comm(H,R)+(phase*R if offset else O)
        E = s.trace(M*M.T)+2*u**2+2*b**2+6*f**2
        unknowns = [a,u,b,h,f]+([phase] if offset else [])
        assert s.hessian(E,unknowns).is_positive_definite
        minimum = s.solve([E.diff(x) for x in unknowns],unknowns)
        assert E.subs(minimum) == expected
    print("Marked currents, discarded weight 1/12 and material bounds 673/240, 437/210")


def mark_series():
    # Coefficient by nested commutators, not an evolution fit.
    H = s.zeros(18)
    H[:9,9:], H[9:,:9] = J(R), J(R).H
    v = vec(I).col_join(s.zeros(9,1))
    Qr = s.Rational
    for M in (s.kronecker_product(I-Q,I),s.kronecker_product(I,I-Q)):
        Z = s.diag(M,M)
        values = []
        for j in range(11):
            values.append((v.H*Z*v)[0]/3)
            Z = ii*comm(H,Z)/(j+1)
        assert values == [Qr(1,3),0,0,0,0,0,-Qr(1,864),0,Qr(1,3840),0,-Qr(157,5806080)]
    print("Both endpoint masks: first nonconstant orders 6, 8, 10")


def witness(n, f):
    # Constant-generator paths are correct through degree two at the mark.
    y = s.Symbol("y", real=True)
    l1 = 2*ii*comm(f,Z)
    l2 = -2*comm(f,comm(f,Z))
    l = Z+y*l1+y**2*l2
    D = l.multiply_elementwise(Z)
    M = comm(l,D.H)
    grad = ((M-M.H)/(2*ii)).expand()
    assert grad.applyfunc(lambda z: sum(z.coeff(y,i)*y**i for i in range(3))) == 6*y*f
    dr, ds = dR(-f,f), -ii*comm(f,S)
    misorder = (J(ds)*J(S).H-J(ds).H*J(S)).expand()
    assert s.trace(misorder*misorder.H).expand() == (s.Rational(15,8),s.Rational(21,2))[n]
    p, b = dr.trace(), (R.adjugate()*dr).trace()
    assert b**2-p*b == (-3,-72)[n]
    if n == 0:
        assert (J(R).adjugate()*J(dr)).trace() == 3*ii/16
    A = Q+l*P
    assert (A.det()-l[0,0]-l[1,1].conjugate()).expand().coeff(y,1) == 0
    chi = comm(A,A.H).det().expand()
    assert [chi.coeff(y,i) for i in (0,1,2)] == [0,0,(-3,48)[n]]
    # Relative contrast in the j and w readings; scale by physical v/z.
    v = (s.Rational(-1,9),s.Rational(5,144))[n]
    return v**2*s.re(l2[2,2])/2, -v**2*s.Abs(l1[1,1])**2/5


def packet_check(results):
    """Optional end-to-end comparison to the archived family inputs."""
    from hashlib import sha256
    import json
    from pathlib import Path
    from terminal import DOWN, GRAM
    from math import isqrt
    pins = {
        "q79_superconnection_02c1_c5/artifact.json": "f4a4f8e22fc1454004e5d29fffe14168caf9af952a5f1a780cf4e32af563e78e",
        "physical_df_96/artifact.json": "ad1af2f80691c2cfe2fd73ea96d1448113dd67ba9dce8fbba295c7c9e8381079",
        "charged_yukawa_higgs_profile/artifact.json": "9648804f5b9f0867ccfa55b3b1bc9cc11332576d41e573b5900c4caafca90ad9",
        "neutral_two_primitive_profile/artifact.json": "c934af81cd3b5058205199295c914601751750f4eeb9adf1d1fee76152ef1ea7"
    }
    def packet(name):
        key = name + "/artifact.json"
        raw = (Path(results)/"release"/"results"/key).read_bytes()
        assert sha256(raw).hexdigest() == pins[key], key
        return json.loads(raw, parse_float=s.Rational)

    finite = packet("q79_superconnection_02c1_c5")
    assert finite["exact_reduction"]["P_phys_rank"] == 96
    assert finite["finite_algebra_first_order_lift"]["upper_representation"].startswith("pi_up(a)=I_HS")
    assert packet("physical_df_96")["physical_DF"]["reference_scale"] == "M_Z"
    charged = packet("charged_yukawa_higgs_profile")["values"]
    neutral = packet("neutral_two_primitive_profile")["matrices"]["Y_nu"]
    Y = {}
    for c in "uedn":
        data = neutral if c == "n" else charged[f"Y_{c}_MZ_firstpass"]
        Y[c] = s.Matrix([[x+s.I*y for x, y in row] for row in data])
        assert not Y[c].atoms(s.Float) and Y[c].shape == (3, 3)
    assert [Y[c].rank() for c in "uedn"] == [3, 3, 3, 2]
    A = {c:(y*y.H).expand() for c,y in Y.items()}
    for c, p, root, target in [(t,18433,6531,GRAM[t]) for t in "uden"]+[("d",61441,28946,DOWN)]:
        def residue(z):
            a,b = z.as_real_imag()
            v = a+root*b
            return int(v.p)*pow(int(v.q),-1,p) % p
        assert A[c].applyfunc(residue).tolist() == target
        assert A[c].charpoly().discriminant() != 0
    for f, g in ("ud","en"):
        assert comm(A[f],A[g]).det().expand() != 0
    print("All four exact input packets and the five residue matrices agree")

    z = s.Symbol("z")
    den = 64*z**5-384*z**4+864*z**3-892*z**2+409*z-64
    num = 192*z**5-896*z**4+1472*z**3-996*z**2+247*z-16
    v = vec(I)
    assert s.cancel((v.T*(z*s.eye(9)-B).inv()*v)[0]/3-num/(3*z*den)) == 0
    assert s.gcd(num,z*den) == 1
    scale = 10**32
    def roots(poly, size):
        out = s.intervals(poly,eps=s.Rational(1,scale**2))
        assert len(out) == size and all(m == 1 and x[0] > 0 for x,m in out)
        return [r for r,_ in out]
    bands = roots(den,5)
    def rates(c):
        pos = []
        for l,h in roots(A[c].charpoly().as_expr(),3):
            values = [(isqrt(int(scale**2*l*a)),isqrt(int(scale**2*h*b))+1) for a,b in bands]
            for j,(a,b) in enumerate(values):
                pos.extend([(a,b),(2*a,2*b)])
                for x,y in values[:j]:
                    pos.extend([(a+x,b+y),(a-y,b-x)])
        assert len(pos)==90 and min(pos)[0]>0
        return [(0,0)]+pos+[(-b,-a) for a,b in pos]
    a,b = rates("u"), rates("e")
    for group, n, threshold in ((a,181,"1.7e-7"),(b,181,"3.9e-8"),
        ([(x+u,y+v) for x,y in a for u,v in b],32761,"6.8e-11")):
        group.sort()
        assert len(group) == n
        assert min(l-y for (x,y),(l,h) in zip(group,group[1:])) > scale*s.Rational(threshold)
    print("Free signed delay frequencies 181, 181, 32761 with separated bands")
    fixed_pulses(Y)


def fixed_pulses(Y):
    """Directed rounding for the two-window comparison in Projected
    Information Loss. Local names use J for the vectorized identity.
    """
    from fractions import Fraction
    from math import factorial
    from flint import arb, arb_mat, arb_poly, ctx
    sp = s
    T = J(R)
    source = vec(I)
    def interval(poly, n):
        out = sp.intervals(poly, eps=sp.Rational(1,10**124))
        assert len(out) == n and all(k == 1 and x[0]>0 for x,k in out)
        return [r for r,_ in out]

    ctx.prec = 512
    N = 44
    ERR = arb(1) / (4**N * factorial(N))


    def rat(x):
        p, q = map(int, sp.Rational(sp.expand(x)).as_numer_denom())
        return arb(p) / q


    def roots(X, count):
        # The intervals from root isolation have width at most 10^-124.
        bands = interval(X, count)
        assert all(hi-lo <= sp.Rational(1, 10**124) for lo, hi in bands)
        return [rat(a) + arb(0, "1e-123") for a, _ in bands]


    def vdm(b):
        return arb_mat([[x**i if i else arb(1) for i in range(len(b))] for x in b])


    def family():
        A, D = [(Y[k]*Y[k].H).expand() for k in "ud"]
        x, y, lam = roots(A.charpoly().as_expr(), 3)
        d = roots(D.charpoly().as_expr(), 3)
        # First three D-moments on the largest phase family, by spectral projection.
        tr = [[rat((A**l * D**j).trace()) for l in range(3)] for j in range(3)]
        p = [(c-(x+y)*b+x*y*a)/((lam-x)*(lam-y)) for a,b,c in tr]
        weights = vdm(d).transpose().solve(arb_mat([[v] for v in p])).entries()
        assert all(v > 0 for v in weights) and sum(weights).contains(1)
        return lam, [t.sqrt() for t in d], weights


    def sheet(lam):
        z = sp.Symbol("z")
        V = sp.Matrix.hstack(*[(B**k)*source for k in range(6)])
        g = sp.cancel((source.T*(z*sp.eye(9)-B).inv()*source/3)[0])
        b = [arb(0)] + roots(sp.cancel(g.as_numer_denom()[1]/z), 5)
        E = arb_mat([[rat(x) for x in row] for row in V.tolist()])*vdm(b).inv()
        # E contains unnormalized spectral vectors P_k source. E = real.
        U, L = E.tolist()[0], E.tolist()[4]
        assert all((L[i]-E[8,i]).contains(0) for i in range(6))
        w = [(U[i]+2*L[i])/3 for i in range(6)]
        assert all(x>0 for x in w) and sum(w).contains(1)
        zed = [2*v/(3*t) for v,t in zip(L,w)]
        M = E.transpose()*arb_mat([[rat(x) for x in row] for row in T.tolist()])*E
        trace = [[M[r,k]/(3*b[r].sqrt()) for k in range(6)] for r in range(1,6)]
        centre = [sum(row)*w[k] for row in trace for k in range(6)]
        return [(lam*t).sqrt() for t in b], U, L, w, zed, centre, sum(trace, [])


    def moments():
        # Normalized compact pulse on [-1,1]. Integral over x < y and over product.
        taps = [(2*i, arb(35)*v/32) for i,v in enumerate([1,-3,3,-1])]
        def even(n):
            return arb(2)/(n+1) if n%2==0 else arb(0)
        n = 2*N-1
        m = [sum(c*even(j+i) for i,c in taps) for j in range(2*n+8)]
        def ordered(j,k):
            return sum(c*(m[j+i+1+k]-(-1)**(j+i+1)*m[k])/(j+i+1) for i,c in taps)
        D = arb_mat([[ordered(j,k) for k in range(n)] for j in range(n)])
        w = arb_mat([[t] for t in m[:n]])
        R = w*w.transpose()
        assert m[0].contains(1) and (D+D.transpose()-R).contains(arb_mat(n,n))
        return D, R


    def trig(rate, mid, orientation=1):
        assert abs(rate)<2
        z = mid*rate
        c, s = z.cos(), z.sin()
        a, d = [c], [s]
        for j in range(1,N):
            c, s = -s*orientation*rate/(8*j), c*orientation*rate/(8*j)
            a.append(c)
            d.append(s)
        return arb_poly(a), arb_poly(d)


    def columns(polys):
        return arb_mat([[p[i] for p in polys] for i in range(2*N-1)])


    def table(a, b, mu, omega, nu, alpha):
        # Left columns are C_a and S_a; right columns C_(5-b).
        left = [trig(x,a) for x in omega]
        left = [p for p,_ in left]+[p for _,p in left]
        right = [trig(x,5-b,-1)[0] for x in omega]
        def pair(f,g):
            value = columns([p*f for p in left]).transpose()*mu*columns([p*g for p in right])
            # Each entry integrates 4 factors bounded by one, under mass <=1.
            return value+arb_mat(12,6,[arb(0, 6*ERR) for _ in range(72)])
        def cosine(v):
            ca,sa=trig(v,a)
            cb,sb=trig(v,b)
            return pair(ca,cb)+pair(sa,sb)
        def shift(div):
            return sum((cosine(v/div)*w for v,w in zip(nu,alpha)),arb_mat(12,6))
        return pair(arb_poly([1]),arb_poly([1])), shift(1), shift(2)


    def main():
        lam, nu, alpha = family()
        omega, u, v, w, z, centre, trace = sheet(lam)
        D, R = moments()
        ca, sa = [(t*5).cos() for t in omega], [(t*5).sin() for t in omega]
        free = [-2*sa[r]*ca[k]*w[r]*w[k]/3 for r in range(1,6) for k in range(6)]
        def test(a,b):
            base, move, half = table(a,b,D if a==b else R,omega,nu,alpha)
            def row(middle):
                def band(j):
                    k = j%6
                    return (middle[j,k]
                        + (1-z[k])*sum(u[i]*(base[j,i]-middle[j,i]) for i in range(6))
                        + z[k]*sum(v[i]*(move[j,i]-middle[j,i]) for i in range(6)))
                p = [band(j) for j in range(12)]
                return [2*(sa[r]*p[k]+ca[k]*p[6+r])*w[r]*w[k]/3
                        for r in range(1,6) for k in range(6)]
            return row(base), row(half)
        alt, actual = test(1,2)
        A = arb_mat([free, centre, trace, *test(1,1), *test(2,2), alt])
        b = arb_mat([actual]).transpose()
        # Real unscaled sine-times-cosine product coordinates of the comparison.
        coeff = (A*A.transpose()).solve(A*b)
        res = b - A.transpose()*coeff
        dist = (res.transpose()*res)[0,0].sqrt()
        assert dist>0
        assert (A*res).contains(arb_mat(8,1))
        assert dist/13 > arb("7.70346e-9") and dist/13 < arb("7.70348e-9")
        # Compensated, randomized probability over powers r=0,...,15.
        m = 15
        rem = Fraction(2*4**32, factorial(32))*Fraction(33,29)
        bound = Fraction("7.70346e-9")/(2*m*m)-rem
        assert rem < Fraction("1.60e-16") and bound > Fraction("1.71e-11")
        print("Fixed contrast: full >1.71e-11, diagonal-right absolute <1.60e-16")
        print("Largest phase eigenvalue",lam.str(16),"shift diagonal",sum(v*v*w for v,w in zip(nu,alpha)).str(16))
        print("Residual",dist.str(20),"mixed separation",(dist/13).str(20))
    main()


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--results",help="Root of the pinned mtt-results-repro checkout")
    source = parser.parse_args().results
    if source:
        packet_check(source)
    launch(I/s.sqrt(3), -9, F[0])
    launch(I-P, s.Rational(144,5), F[1])
    structure()
    currents()
    mark_series()
    ratios = []
    for i, f in enumerate(F):
        a,b = witness(i,f)
        ratios.append(b/a)
        print("Writer", i, "two leading coefficients:", a, b)
    assert ratios == [-s.Rational(16,5), -s.Rational(6,5)]
    for p in range(5):
        assert sum((-1)**(j-1)*comb(5,j)*j**p for j in range(1,6)) == int(p==0)
    print("Gap ratios", ratios, "positive-duration weights checked through power four")
