"""Rotation and contact tests in Recursive Closure, Full Q79 and the dark diagnostic.

Use the stated profile cone, Hilbert-Schmidt units and vacuum subtraction.
The checks concern a finite operator and a homogeneous variational example.
"""
from fractions import Fraction as F
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")


def angular():
    R = sp.Matrix([[0,0,1],[1,1,0],[0,0,1]])
    swap = sp.Matrix([[1,0,0],[0,0,1],[0,1,0]])
    U = [sp.eye(9)[:,k].reshape(3,3) for k in range(9)]
    J = sp.Matrix.hstack(*[(swap*x.T*swap).reshape(9,1) for x in U])
    T = sp.Matrix.hstack(*[((R*x+x*R)/2).reshape(9,1) for x in U])
    A = T*T.H
    assert A*J == J*A
    odd = (sp.eye(9)-J)/2
    x = sp.Symbol("x")
    f = 16*x**3-32*x**2+12*x-1
    assert odd.rank()==3 and sp.expand((A*odd).charpoly(x).as_expr()*16-f*x**6)==0
    assert sp.Poly(f,x).count_roots(0,2)==3
    axis = lambda w: sp.Matrix([[0,-w,sp.conjugate(w)],[-sp.conjugate(w),0,0],[w,0,0]]).reshape(9,1)/2
    V,Y = axis(1),axis(sp.I)
    assert odd*V==V and odd*Y==Y
    for j in range(3):
        assert sp.re((V.H*A**j*Y)[0])==0
        assert 16*(V.H*A**j*V)[0] == (16,6,7)[j]
        assert 16*(Y.H*A**j*Y)[0] == (16,6,3)[j]
    c2 = sp.invert(x+1,f,domain=sp.QQ).coeff(x,2)
    assert c2==sp.Rational(16,61) and (c2/32)**3/2 == sp.Rational(1,3631696)
    r,u,v=sp.symbols("r u v",real=True)
    b = [1+r*u,1+r*(-u+sp.sqrt(3)*v)/2,1+r*(-u-sp.sqrt(3)*v)/2]
    D = 1-3*r*r/4+r**3*(4*u**3-3*u)/4
    assert sp.expand(sp.prod(b)-D).subs(v**2,1-u*u).expand()==0
    assert sp.expand(sum(b[i]*b[(i+1)%3] for i in range(3))/3-1+r*r/4).subs(v**2,1-u*u).expand()==0
    j=sp.eye(3).reshape(9,1)
    moments=[(j.T*A**k*j)[0]/3 for k in range(9)]
    assert sp.Matrix(5,5,lambda i,k:moments[i+k]).det()==sp.Rational(613,509607936)
    print("Odd spectrum, two axes, three orientations and ordinary Hankel determinant pass")


def compression():
    z,x,s=F(1,20),F(7,3),F(32,3)
    h=F(40**3,8*6**3)
    U=1-5*z
    en,p=U+3*x*z+s*z/2, s*z/2-U
    assert 4*z*z*s/x**2==F(24,1225)
    assert (en,p,en+3*p)==(F(41,30),F(-29,60),F(-1,12))
    assert (s*z*h+6*s*x-9*x*x)/(x*(h+s/z)*(3*z+s*z/x))==F(9727,17914)
    lo,hi=F("5.28977848"),F("5.28977849")
    f=lambda t:(t-1)**2*(t*t+4)**4-29400*t*t*(t*t-2*t+6)
    assert f(lo)<0<f(hi)
    # Bound both increasing positive terms of the derivative on the bracket.
    lower=2*(lo-1)*(lo*lo+4)**4+8*lo*(lo-1)**2*(lo*lo+4)**3
    assert lower>29400*(4*hi**3+12*hi)
    xs=lambda t:(t-1)*(t*t+4)/(6*t)
    xl,xh=xs(lo),xs(hi)
    zl,zh=2/(hi*hi+4),2/(lo*lo+4)
    sl,sh=2-hi+4/hi+6*xl,2-lo+4/lo+6*xh
    assert xl>(hi-2/hi+1)/3
    low=x/xh*(1+(1-hi)*zh+3*xl*zl+sl*zl/2)
    high=x/xl*(1+(1-lo)*zl+3*xh*zh+sh*zh/2)
    assert F("1.22772")<low<high<F("1.22773")<en
    print("Rank-two example: positive constrained derivative, lower energy mixture at equal totals")


if __name__=="__main__":
    angular()
    compression()
