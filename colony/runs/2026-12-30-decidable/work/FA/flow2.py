import math
from flow import run
up = run()
xs = [s[1][12] for s in up]; x8 = [s[1][14] for s in up]
print("up: X_N min %.5f max %.5f; X_8 min %.3e; xi_N range [%.4f, %.4f]" % (min(xs), max(xs), min(x8), 1/6+min(xs), 1/6+max(xs)))
i = xs.index(min(xs)); print("   min at t=%.2f mu=%.3g GeV" % (up[i][0], 173*math.exp(up[i][0])))
sol = (-0.18635866376255394, 0.0, 0.0006675883346013868)
dn = run(X0=sol)
xs = [s[1][12] for s in dn]; x8 = [s[1][14] for s in dn]
print("down: X_N min %.5f max %.5f; X_8 range [%.3e, %.3e]; end %s" % (min(xs), max(xs), min(x8), max(x8), dn[-1][1][12:15]))
print("   xi_N range [%.4f, %.4f]; B range [%.3f, %.3f]" % (1/6+min(xs), 1/6+max(xs), -48*max(xs), -48*min(xs)))
print("up B range [%.3f, %.3f]" % (-48*max(s[1][12] for s in up), -48*min(s[1][12] for s in up)))
# where k1 crosses zero; largest couplings
for s in up:
    if s[1][5] < 0:
        print("k1 < 0 from t=%.2f mu=%.3g GeV" % (s[0], 173*math.exp(s[0]))); break
print("max 8|k1| %.3f, 4|k3| %.3f, 4|k10| %.3f, 4|k8| %.4f, |k4| %.4f" % (max(8*abs(s[1][5]) for s in up), max(4*abs(s[1][7]) for s in up), max(4*abs(s[1][11]) for s in up), max(4*abs(s[1][10]) for s in up), max(abs(s[1][8]) for s in up)))
# step-size check
up2 = run(h=0.001)
print("step halved: X at ceiling", up2[-1][1][12:15], "vs", up[-1][1][12:15])
# heavier bottom coupling 4.18/246
up3 = run(yb=4.18/246)
print("yb=4.18/246: X at ceiling", up3[-1][1][12:15], " min X_8 %.3e" % min(s[1][14] for s in up3))
