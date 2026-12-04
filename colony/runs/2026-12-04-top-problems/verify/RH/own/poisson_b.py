# Referee's own numerical test in double precision (not evidence): clause (iv) of the split-of-(Q) entity,
#   sum_k e^{-w_k z}/(1+e^{-beta w_k}) = I L sum_m e^{2 pi I m delta} g(I z - m L),  w_k = (kappa/r)(k+delta), L = r beta
import cmath, math
pi = math.pi
def g(s, kappa): return kappa/(2*pi)/(2*cmath.sinh(kappa*s/2))
def lhs(delta, r, kappa, z, K=4000):
    beta = 2*pi/kappa; c = kappa/r; tot = 0
    for k in range(-K, K+1):
        w = c*(k+delta)
        # stable form of e^{-wz}/(1+e^{-beta w})
        tot += cmath.exp(-w*z)/(1+math.exp(-beta*w)) if w >= 0 else cmath.exp(w*(beta-z))/(1+math.exp(beta*w))
    return tot
def rhsB(delta, r, kappa, z, M=400):
    beta = 2*pi/kappa; L = r*beta; tot = 0
    for m in range(-M, M+1):
        arg = 1j*z - m*L
        if abs((kappa*arg/2).real) > 300: continue
        tot += cmath.exp(2j*pi*m*delta)*g(arg, kappa)
    return 1j*L*tot
for delta, r, kappa, z in [(0.5,1,1,complex(1.3,0.4)),(0.5,1,2,complex(0.7,-1.1)),(0.0,1,1,complex(2.0,0.3)),
                           (1/3,2,1,complex(3.1,0.9)),(0.75,0.5,3,complex(0.5,2.2)),(0.2,3,0.5,complex(9.0,-4.0))]:
    a, b = lhs(delta, r, kappa, z), rhsB(delta, r, kappa, z)
    print("delta=%.3f r=%s kappa=%s z=%s  |lhs-rhsB|=%.2e  lhs=%s" % (delta, r, kappa, z, abs(a-b), a))
# wrong phase / wrong length controls
a = lhs(0.5,1,1,complex(1.3,0.4)); print("control phase +1: %.3e ; control L doubled: %.3e" % (abs(a-rhsB(0.0,1,1,complex(1.3,0.4))), abs(a-rhsB(0.5,2,1,complex(1.3,0.4)))))
# sea function and weight-s kernel
for kappa, z in [(1, complex(0.8,0.3)), (2, complex(5,1))]:
    print("sea diff %.2e" % abs(sum(cmath.exp(-kappa*(k+0.5)*z) for k in range(3000)) - 2*pi/kappa*g(z, kappa)))
def binom(k, two_s):
    out = 1.0
    for j in range(1, k+1): out *= (two_s-1+j)/j
    return out
for s in (0.5, 1, 1.5, 0.25):
    sig = complex(0.9, 0.2)
    print("weight", s, "diff %.2e" % abs((2*cmath.sinh(sig/2))**(-2*s) - sum(binom(k, 2*s)*cmath.exp(-(k+s)*sig) for k in range(400))))
