"""Reproduce the two distinct heat comparisons. Python 3 + SymPy."""
from itertools import combinations
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")

Q = sp.Rational
x = sp.Symbol("x")
F = 64*x**5-384*x**4+864*x**3-892*x**2+409*x-64


def heat():
    a,b = map(Q,("1.9568437044693519","0.3098373950028702"))
    r,d = 3*(1/b-1),1+(5*a-3)/b
    Wp,Ws = 108+24*r+12*d,108+36*r
    M = Q(128,207)*Wp+Q(98,171)*Ws
    assert M < 540 and Wp+Ws < 900
    lo,hi = Q("1.9313090556"),Q("1.9313090557")
    poly = sp.Poly((16*x**3-32*x**2+12*x-1)*F,x)
    assert poly.count_roots(lo,hi) == 1 and poly.count_roots(hi,sp.oo) == 0
    y,g,lam = map(Q,("0.9318566040666996","1.1634274089369543","0.1262892135687109"))
    t,A = y*y,48*g*g
    u,N = t/hi,M-Q(256,23)
    assert 3*t*t/(8*g*g) > Q(".20890509")
    assert u > 16*A/(23*M)
    assert (46*t/(hi*Q(".16286544"))-16)**2 > 23*M
    floor = (23*u**2+(A-16*u)**2/N)/A
    assert Q(".169527265") < floor < Q(".169527275")
    rad = N*(A*lam-23*u*u)
    assert rad > 0 and 256*rad < (23*N*u)**2
    assert A*(1-Q(".22461976"))-16*u > 0
    assert (A*(1-Q(".22461976"))-16*u)**2 > rad
    print("SMDR: quartic",float(lam),"upper floors",float(46*t/(hi*(16+sp.sqrt(23*M)))),float(floor))
    print("Kinetic deficit above",float(1-(16*u+sp.sqrt(rad))/A))


def interval():
    al,ah = Q('1.95684'),Q('1.95685')
    yl,yh,wl,wh = map(Q,(".358348",".358841",".647368",".647830"))
    assert Q('-.0098') < Q(3,5)/yh**2-ah/wl**2 < Q(3,5)/yl**2-al/wh**2 < Q('.0098')
    assert (Q(41,10)+Q(19,6)*al)/(8*Q(22,7)**2) > Q(".13")
    assert Q(".0098")/Q(".13") < Q(".076")
    assert 3*Q(".81")**2/(8*Q("1.21")**2) > Q(".168")
    assert (46*Q(".81")/(Q("1.932")*Q(".150"))-16)**2 > 23*540
    assert Q(5,4)/Q(".45")**2+3/Q(".64")**2+Q(9,2)/Q("1.12")**2 < 18
    assert 1-Q(".14")/Q(".81")-18*Q(".0009") > Q(".81096")
    print("Gauge residual, scale window and necessary interval bounds pass")


def concentration():
    # Rounded sector moments of the separate archived M_Z Dirac profile.
    a = list(map(Q,("3.154676700034721","0.0020020339501695896","8.537527221715817e-26")))
    b = list(map(Q,("3.3169628499812016","1.2112682441944158e-6","6.879229974515301e-51")))
    k = [v/(u*u) for u,v in zip(a,b)]
    E = sum(b)/sum(a)**2
    cap = max(x*y/(x+y) for x,y in combinations(k,2))
    assert 4/E < Q('12.01656') < 16 < Q('16.23955') < 4/cap
    print("M_Z: effective count",float(4/E),"larger-domain minimum at least",float(4/cap))


if __name__ == "__main__":
    heat()
    interval()
    concentration()
