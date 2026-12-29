"""Full Q79 manuscript 11: exact short-word and force certificates.

Run with Python 3 and SymPy. All inputs are in this file. This tests local
linear algebra, not the physical choice of an action or a packet.
"""
from itertools import product
from math import comb
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

I = s.eye(3)
O = s.zeros(3)
i, h = s.I, s.sqrt(3)
w = (-1 + i*h)/2
X = s.diag(1, w, w.conjugate())
Z = s.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
P = s.Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
R = s.Matrix([[0, 0, 1], [1, 1, 0], [0, 0, 1]])
assert (2*I-X-X**2 + Z*(2*I-w.conjugate()*X-w*X**2)-3*R).expand() == O
E = [I[:,j]*I[:,(j+1) % 3].T for j in range(3)]
A, B = E[0]-E[1], E[2]-E[1]
axes = [A+A.T, B+B.T, i*(A-A.T)/h, i*(B-B.T)/h]
g = s.kronecker_product(s.diag(3, 1), s.Matrix([[2, 1], [1, 2]]))
dv = [(i*(H*Z-Z*H)).expand() for H in axes]
assert s.Matrix(4,4,lambda j,k:(dv[j].H*dv[k]).trace()/2).expand() == g
units = [s.eye(9)[:,j].reshape(3,3) for j in range(9)]
angular = [b*R-R*b for b in [u+u.T for u in units]]


def flat(x):
    return x.reshape(9,1)


def even(x):
    return (x+P*x.T*P)/2


def dual(word_class):
    if word_class == "signed":
        d = [4,-18,0,0,-2,12,-18,3,-2]
        C = s.Matrix([d, [-z for z in d], [0]*9, [0]*9])
        m = s.Matrix([0,-8,26,26,0,-2,-8,20,0] + [0]*9)
        return C, m, 2, (0,1,2,3), s.Rational(1352,2475)
    eps = 1 if word_class == "forward" else -1
    d = [2,-9,0,0,-1,6,-9,0,-1]
    a = [eps*z for z in (-2,-1,0,0,1,4,-1,0,1)]
    C = s.Matrix([d, [-z for z in d], a, a])
    m = s.Matrix([0,-2,13,13,0,-2,-2,10,0, 0,0,-3*eps,3*eps,0,0,0,0,0])
    return C, m, 3, ((0,1) if eps == 1 else (2,1)), s.Rational(169,342)


def marked(x):
    return flat(s.re(x)).col_join(flat(s.im(x))/h).expand()


def jets(seq, cut):
    # Normalized trace of a prefix times the untraced suffix.
    links = (X,Z,X.H,Z.H)
    def value(letters):
        a,b = I,I
        for j,L in enumerate(letters):
            if j < cut:
                a = a*L
            else:
                b = b*L
        return (a.trace()*b/3).expand()
    vals = [links[k] for k in seq]
    deriv = []
    for motion in dv:
        changes = (O,motion,O,motion.H)
        deriv.append(sum((value(vals[:k]+[changes[a]]+vals[k+1:])
                          for k,a in enumerate(seq) if a in (1,3)),O))
    return value(vals),deriv


def verify_class(name):
    C,m,n,alphabet,bound = dual(name)
    rhs = m.dot(marked(R))
    norm = (C.T*g*C).trace()
    assert rhs**2/norm == bound
    cols = []
    for length in range(n+1):
        for word in product(alphabet,repeat=length):
            for cut in range(1+length):
                v,motions = jets(word,cut)
                for scale in (s.Integer(1),w):
                    a = marked((scale*v).expand())
                    D = s.Matrix.vstack(*(flat(even(s.im((scale*b).expand()))).T for b in motions))
                    assert (C.T*D).trace().expand() == m.dot(a).expand(), (name,word,cut)
                    cols.append(a.col_join(D.reshape(36,1)))
    for k in range(4):
        for b in angular:
            d = s.zeros(4,9)
            d[k,:] = flat(even(b)).T
            assert (C.T*d).trace() == 0
            cols.append(s.zeros(18,1).col_join(d.reshape(36,1)))
    # Products of traces add no first jets: linearize one factor at a time.
    target = marked(R).col_join((g*C*rhs/norm).reshape(36,1))
    mat = s.Matrix.hstack(*cols)
    assert mat.rank() == mat.row_join(target).rank() == 38
    print(name, "pairing",rhs, "dual norm squared",norm, "minimum",bound)


def jordan(a,b):
    return (a*b+b*a)/2


def response():
    v = [I]
    for k in range(11):
        v.append(jordan(R.T if k%2 == 0 else R, v[-1]))
    def entry(j,B):
        n = 2*j+1
        return (-1)**j*sum(comb(n,k)*(v[k].T*jordan(B,v[n-k])).trace() for k in range(0,n,2))
    M = s.Matrix(6,9,lambda j,k:entry(j,units[k]))
    assert M.rank() == 6 and all(even(row) == row for row in [M[j,:].reshape(3,3) for j in range(6)])
    ratio = s.Matrix([[15643,16750,4340,316]])*M[:4,:]
    first = s.Matrix([[-534,-199,-16]])*M[:3,:]
    for b in angular:
        assert (ratio*flat(b))[0] == (first*flat(b))[0] == 0
    assert (ratio*flat(R))[0] == 0 and (first*flat(R))[0] == 158
    right = s.diag(1,0,1)
    for u in units:
        b = u*Z*right
        if u == u.T or u in (E[0],E[1],E[2]):
            b = (u+u.T)*Z*right
            assert (ratio*flat(b))[0] == -307*(R.adjugate()*b).trace()
    b = s.im(dv[0]*right)
    assert (ratio*flat(b))[0] == -921
    b = s.Matrix([[1,0,0],[0,0,1],[1,0,-2]])
    theta = s.Symbol("theta",real=True)
    total = sum((first*flat(b+sign*theta*R))[0] for sign in (-1,1))
    assert total == -158
    print("Six force rows independent; first rotation -921; calibrated sum",total)


if __name__ == "__main__":
    for group in ("signed","forward","reverse"):
        verify_class(group)
    response()
