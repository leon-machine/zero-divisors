exec(open('scratch.py').read().split('# Pizzetti vs moments')[0])
H = {}
def lapmat(m):
    rows = mons(m - 2); cols = mons(m)
    return [[lap({c: F(1)}).get(r, F(0)) for c in cols] for r in rows], cols
for m in range(0, 7):
    if m < 2: H[m] = [{e: F(1)} for e in mons(m)]
    else:
        M, cols = lapmat(m)
        H[m] = [{cols[i]: v[i] for i in range(len(cols)) if v[i] != 0} for v in GA.field_kernel(M)]
def vadd(*vs): return [padd(*[v[k] for v in vs]) for k in range(3)]
def vscale(c, v): return [pscale(c, p) for p in v]
def vdot(a, b): return padd(*[pmul(a[k], b[k]) for k in range(3)])
def grad(f): return [pd(f, i) for i in range(3)]
def gradS(f): return vadd(grad(f), vscale(-1, [pmul(X[k], euler(f)) for k in range(3)]))
def proj(A): xa = vdot(X, A); return vadd(A, vscale(-1, [pmul(X[k], xa) for k in range(3)]))
def div(B): return padd(*[pd(B[i], i) for i in range(3)])
def divS(B):
    xB = [padd(*[pmul(X[j], pd(B[k], j)) for j in range(3)]) for k in range(3)]
    return padd(div(B), pscale(-1, vdot(X, xB)))
def curlvec(B): return [padd(pd(B[2],1), pscale(-1,pd(B[1],2))), padd(pd(B[0],2), pscale(-1,pd(B[2],0))), padd(pd(B[1],0), pscale(-1,pd(B[0],1)))]
def curlS(B): return vdot(X, curlvec(B))
def star(B): return [padd(pmul(X[1],B[2]), pscale(-1,pmul(X[2],B[1]))), padd(pmul(X[2],B[0]), pscale(-1,pmul(X[0],B[2]))), padd(pmul(X[0],B[1]), pscale(-1,pmul(X[1],B[0])))]
def onS0(p): return mean(pmul(p, p)) == 0
def veq0(v): return mean(vdot(v, v)) == 0
ok = True
allm = [{e: F(1)} for d in range(5) for e in mons(d)]
for f in allm:
    ok &= onS0(padd(divS(gradS(f)), pscale(-1, lap(f)), euler(euler(f)), euler(f)))
    ok &= onS0(curlS(gradS(f)))
    ok &= onS0(divS(star(gradS(f))))
    ok &= onS0(padd(curlS(star(gradS(f))), pscale(-1, divS(gradS(f)))))
print("identities", ok)
ok = True
for l in range(5):
    for Y in H[l]:
        ok &= onS0(padd(divS(gradS(Y)), pscale(l*(l+1), Y)))
print("eigen", ok)
# tangent fields from A = e_i x^alpha
ok = True
tang = []
for d in range(4):
    for e in mons(d):
        for i in range(3):
            A = [{}, {}, {}]; A[i] = {e: F(1)}
            tang.append(proj(A))
for b in tang:
    ok &= mean(divS(b)) == 0 and mean(curlS(b)) == 0
    ok &= onS0(padd(curlS(b), divS(star(b))))
print("div thm and curl=-div star", ok)
# polynomial hodge
basis = [(l, Y) for l in range(1, 7) for Y in H[l]]
def hcomp(f, L):
    # project f (on S) onto H_L via sphere Gram
    B = H[L]
    G = [[mean(pmul(a, b)) for b in B] for a in B]
    r = [mean(pmul(a, f)) for a in B]
    co = GA.field_solve(G, r)
    return padd(*[pscale(c, b) for c, b in zip(co, B)])
ok = True
maxdeg = 0
for b in tang:
    d = divS(b); c = curlS(b)
    p = {}; q = {}
    for L in range(1, 7):
        p = padd(p, pscale(F(-1, L*(L+1)), hcomp(d, L)))
        q = padd(q, pscale(F(-1, L*(L+1)), hcomp(c, L)))
    res = vadd(b, vscale(-1, gradS(p)), vscale(-1, star(gradS(q))))
    ok &= veq0(res)
    maxdeg = max([maxdeg] + [sum(e) for e in p] + [sum(e) for e in q])
print("poly hodge", ok, maxdeg)
# addition theorem and grad norm
ok = True
for l in range(5):
    B = H[l]; G = [[mean(pmul(a, b)) for b in B] for a in B]
    n = len(B)
    Ginv = [GA.field_solve(G, [F(int(i == j)) for i in range(n)]) for j in range(n)]
    S = padd(*[pscale(Ginv[j][i], pmul(B[i], B[j])) for i in range(n) for j in range(n)])
    ok &= onS0(padd(S, pscale(-(2*l+1), ONE)))
    for Y in B:
        ok &= mean(vdot(grad(Y), grad(Y))) == l*(2*l+1)*mean(pmul(Y, Y))
print("addition, gradnorm", ok)
# extension identity: A = star(grad Y) (x cross grad Y), homog deg l, tangent everywhere
ok = True
for l in range(1, 5):
    for Y in H[l]:
        A = star(grad(Y))
        ok &= vdot(X, A) == {}
        xc = [padd(*[pmul(X[j], padd(pd(A[k], j), pscale(-1, pd(A[j], k)))) for j in range(3)]) for k in range(3)]
        ok &= all(padd(xc[k], pscale(-(l+1), A[k])) == {} for k in range(3))
print("extension", ok)
