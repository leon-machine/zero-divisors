import subprocess,sys,glob
L="/home/claude/zero-divisors/"; R=L+"colony/runs/2026-12-22-helicity-three-halves/verify/R2/mut/"
A=glob.glob(L+"store/claims/synthesis.which-displacements*/check.py")[0]; B=glob.glob(L+"store/claims/synthesis.mirror-stress*/check.py")[0]
M=[("d1 plateau slope",A,"F(-min(x, d))","F(-min(x, d + 1))"),
("d2 field h33 sign",A,"h33=times(-1, half)","h33=half"),
("d3 G offdiag index",A,"times(-1, fwd(i, fwd(j, part(h, k, k), L), L))","times(1, fwd(i, fwd(j, part(h, k, k), L), L))"),
("d4 D doubled mixed term",A,"times(2, bwd(i, bwd(j","times(1, bwd(i, bwd(j"),
("d5 closed line slope",A,"F((x - 1) % L, L)","F((x - 1) % L, L + 1)"),
("d6 X sign",A,"key(times(-g, f)): GA.neg(w)","key(times(-g, f)): w"),
("m1 rho' sign",B,"(SR, NO, GA.neg(NI), -rho, 1)","(SR, NO, GA.neg(NI), rho, 1)"),
("m2 R2 frame not reversed",B,"(SR, GA.neg(NO), NI, -rho, -1)","(SR, GA.neg(NO), NI, -rho, 1)"),
("m3 vacuum s dropped",B,"vacuum = [[s * vac","vacuum = [[vac"),
("m4 maxwell s",B,"-s * sum(sq[k] * A[i][k]","-sum(sq[k] * A[i][k]"),
("m5 scalar R not flipped",B,"(s * R) * phi","R * phi"),
("m6 F' not negated",B,"Fr = {k: GA.neg(B) for","Fr = {k: B for"),
]
for i,(n,src,a,b) in enumerate(M):
    t=open(src).read(); assert t.count(a)>=1,n
    p=R+"c%d.py"%i; open(p,"w").write(t.replace(a,b))
    o=subprocess.run([sys.executable,L+"colony/runcheck.py",p],capture_output=True,text=True).stdout
    print(n,"->",[l.split()[1] for l in o.splitlines() if l.startswith(("FAIL","ERROR"))] or "SURVIVES")
