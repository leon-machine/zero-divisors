"""Optional: the inverted constant solution x W0(x B x) x / Q(x)^p solves grad W(B) = 0 for p = 5 (and the Maxwell
kernel x F x / Q^3 for comparison)."""
from core import *
from s3_stat import padd, pmul, pd, peval, QP

W = weyl_space()
X = [{tuple(1 if i == mu else 0 for i in range(4)): F(1)} for mu in range(4)]   # polynomials x^mu

def mv_pmul(A, B):
    """product of multivectors with polynomial coefficients: dict blade -> poly"""
    out = {}
    for b1, p1 in A.items():
        for b2, p2 in B.items():
            sgn, bl = GA.blade_mul(b1, b2, S)
            if sgn == 0:
                continue
            out[bl] = padd(out.get(bl, {}), pmul(p1, p2), sgn)
    return {b: p for b, p in out.items() if p}

XV = {(mu,): X[mu] for mu in range(4)}
const = lambda mvv: {b: {(0, 0, 0, 0): c} for b, c in mvv.items()}

def test(p, W0):
    bad = 0
    for j in range(6):
        xBx = mv_pmul(mv_pmul(XV, const(BIV[j])), XV)
        # apply W0 (constant linear map on bivectors) to polynomial-valued bivector
        img = {}
        for i in range(6):
            pol = {}
            for jj in range(6):
                if W0[i][jj] != 0 and BLADES2[jj] in xBx:
                    pol = padd(pol, xBx[BLADES2[jj]], W0[i][jj])
            if pol:
                img[BLADES2[i]] = pol
        num = mv_pmul(mv_pmul(XV, img), XV)       # numerator, over Q^p
        # grad (num / Q^p) = sum e^mu (d_mu num Q - p num d_mu Q) / Q^(p+1)
        tot = {}
        for mu in range(4):
            for bl, pol in num.items():
                dn = padd(pmul(pd(pol, mu), QP), pmul(pol, pd(QP, mu)), -p)
                if not dn:
                    continue
                sgn, b2 = GA.blade_mul((mu,), bl, S)
                tot[b2] = padd(tot.get(b2, {}), dn, sgn * ETA[mu])
        bad += sum(1 for b, pol in tot.items() if pol)
    return bad

for p in (3, 4, 5, 6):
    print("p", p, "nonzero components of grad W(B) over the ten basis maps:", [test(p, W0) for W0 in W])
# Maxwell control: x F x / Q^p
def testF(p, Fb):
    num = mv_pmul(mv_pmul(XV, const(Fb)), XV)
    tot = {}
    for mu in range(4):
        for bl, pol in num.items():
            dn = padd(pmul(pd(pol, mu), QP), pmul(pol, pd(QP, mu)), -p)
            if not dn:
                continue
            sgn, b2 = GA.blade_mul((mu,), bl, S)
            tot[b2] = padd(tot.get(b2, {}), dn, sgn * ETA[mu])
    return sum(1 for b, pol in tot.items() if pol)
for p in (2, 3, 4):
    print("Maxwell p", p, [testF(p, B) for B in BIV])
