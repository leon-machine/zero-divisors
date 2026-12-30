from common import *
Z0 = [F(0)] * 10
def unit(i):
    k = Z0[:]; k[i] = F(1); return k
names = ["k1","k2","k3","k4","k5","k6","k7","k8","k9","k10"]
def show(tag, L):
    print(tag); [print("   ", [str(x) for x in r]) for r in L]
parts = {}
for i in range(10):
    parts[names[i]] = Lmatrix(unit(i), F(0), F(0), None)
    show("d/d" + names[i], parts[names[i]])
parts["g2"] = Lmatrix(Z0, F(1), F(0), None); show("g^2", parts["g2"])
parts["gp2"] = Lmatrix(Z0, F(0), F(1), None); show("g'^2", parts["gp2"])
# family: ys = (y, yt, y, yt) covariant
def fam(y, yt): return Lmatrix(Z0, F(0), F(0), (y, yt, y, yt))
show("y=1, yt=0", fam(QI(1), QI(0)))
show("y=0, yt=1", fam(QI(0), QI(1)))
show("y=1, yt=1", fam(QI(1), QI(1)))
show("y=1, yt=I", fam(QI(1), QI(0, 1)))
show("y=2+I, yt=1/2-3I", fam(QI(2, 1), QI(F(1, 2), -3)))
y, yt = QI(2, 1), QI(F(1, 2), -3)
S = (y.conj() * y + yt.conj() * yt).re; z = y.conj() * yt
print("S", S, "z", z.re, z.im)
# linearity check at a combined point
k = [F(1,3), F(-2,5), F(1,2), F(3,7), F(-1,4), F(2,3), F(1,5), F(-1,6), F(2,7), F(5,4)]
g, gp = F(3,5), F(2,7)
full = Lmatrix(k, g, gp, (y, yt, y, yt))
lin = [[sum(k[i] * parts[names[i]][a][b] for i in range(10)) + g*g*parts["g2"][a][b] + gp*gp*parts["gp2"][a][b] + fam(y, yt)[a][b] for b in range(4)] for a in range(4)]
print("linear in the couplings:", full == lin)
