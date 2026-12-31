"""Reproduce the two forward CKM comparisons in SM v13 with Arb balls.

Uses python-flint. Inputs are rounded enclosures of the positive singular
values, not errors on measured quark masses. The angular comparison rows
are read only after solving. No fit or search over branches.
"""
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 200
A = arb
DEG = A.pi()/180
theta = 360*DEG*79/448


def enclosed(numbers, radius):
    return [A(t)*(1+A(0, radius)) for t in numbers.split()]


def solve(magnitudes, phase):
    u, c, t, d, s, _ = magnitudes
    weights = [(4+5*theta.sin())/6, A(5*79+21)/18,
               (A(3).sqrt()+3*79*abs(theta.cos())/2)/8]
    a, b, h = (1+w/448 for w in weights)
    X, y, z = a*(d/s).sqrt(), b*(u/t).sqrt(), h*(u/c).sqrt()
    assert 0 < X < A(".228") and 0 < y < A(".004") and 0 < z < A(".043")
    assert abs(phase.sin()) > A(".85")
    cy, cz = (1-y*y).sqrt(), (1-z*z).sqrt()
    assert X*X*cy/(cz*abs(phase.sin())) < A(1)/16
    x = A(0).union(A(1)/4)
    floor = A(".998")
    assert cz-y*z*x/(1-x*x).sqrt() > floor
    assert (X/floor.sqrt())*y*z/(2*floor*(1-x*x)**(A(3)/2)) < A(1)/40000
    for _ in range(12):
        r = y*z*x/(1-x*x).sqrt()
        den = ((cz-r*phase.cos())**2+(r*phase.sin())**2).sqrt()
        x = X*(cy/den).sqrt()
        assert 0 < x < A(1)/4
    return (x, y, z)


def check():
    values = enclosed("1.2914999471632702e-5 .007611476301629308 1.02542721110437 "
                      "2.8087585565748394913953e-5 .00055876385776201895533404 "
                      ".025152320394104905828194", "1e-20")
    phase = A("65.6958864865", "1e-9")*DEG
    fixed = solve(values, phase)
    bare = solve(values, theta)
    wide = enclosed("1.2915e-5 .00761148 1.02543 2.80876e-5 .000558764 .0251523", "1e-5")
    assert all(v.contains(w) for v, w in zip(wide, values))
    boxes = solve(wide, A(60).union(A(70))*DEG)
    away = values.copy()
    away[3] *= A("1.01")
    away[4] *= A(".99")
    perturbed = solve(away, theta)

    target = list(map(A, (".22501", ".0037319623148002927", ".04181996708259999")))
    errors = list(map(A, (".00068", ".00010433003851211641", ".0008244605619689196")))
    for name, row, threshold in (("retained", fixed, ".000236"),
                                 ("bare", bare, ".000236"), ("input box", boxes, ".01")):
        scores = [abs((x-y)/s) for x, y, s in zip(row, target, errors)]
        assert all(w < A(threshold) for w in scores)
        print(name, *(x.str(14) for x in row), "separate distances", *(d.str(6) for d in scores))
    assert (perturbed[0]-target[0])/errors[0] > A("3.32")
    for row, x in [(fixed, ".225009981033"), (bare, ".225010122666")]:
        expected = [x, ".003731986900", ".041819976102"]
        assert all(abs(a-A(b)) < A("5e-13") for a, b in zip(row, expected))

    rho, eta = A(".1591"), A(".3523")
    w = A(".826")*A(".22501")**2
    leading = A.atan2(eta, rho)/DEG
    exact = A.atan2(eta, rho-w*w*(rho*rho+eta*eta))/DEG
    low = A.atan2(A(".3452"), A(".1685"))/DEG
    h = (eta-rho*theta.tan())/(A(".0071")+A(".0094")*theta.tan())
    assert phase.contains(leading*DEG)
    assert theta/DEG < low < leading < exact
    assert abs(exact-A("65.7311985790")) < A("1e-9")
    assert abs(h-A("1.28933109")) < A("1e-8")
    print("degrees: bare, rectangle minimum, leading, exact", *(z.str(14) for z in (theta/DEG,low,leading,exact)))
    print("simultaneous rectangle expansion",h.str(12))


if __name__ == "__main__":
    check()
