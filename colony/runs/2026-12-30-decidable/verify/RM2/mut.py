import subprocess,os
V=os.path.dirname(os.path.abspath(__file__)); L='/home/claude/zero-divisors'
M={'curvature-couplings-of-the-linear-rung-field':[
 ("CONFORMAL = (F(1, 6),","CONFORMAL = (F(1, 5),"),
 ("CONFORMAL = (F(1, 6), F(0), F(0), F(0))","CONFORMAL = (F(1, 6), F(0), F(1, 9), F(0))"),
 ("== 8 * (1 - 6 * xs[0])","== 8 * (1 - 6 * (xs[0] + xs[1]))"),
 ("for a in range(8)) == 8\n    betas","for a in range(8)) == 7\n    betas"),
 ("want[B1R] = -lam / 3","want[B1R] = -lam / 6"),
 ("cs[B1R] == -lam / 6","cs[B1R] == lam / 6"),
 ("mz2 = (g * g + gp * gp) * lam * lam / 4\n        ok = ok and mz2 != 0","mz2 = (g * g) * lam * lam / 4\n        ok = ok and mz2 != 0"),
 ("GA.mat_rank(H + [cs]) == GA.mat_rank(H) == 3","GA.mat_rank(H + [cs]) == GA.mat_rank(H) == 4"),
 ("f0 == 1 - lam * lam / 6 and mix","f0 == 1 + lam * lam / 6 and mix"),
 ("s1 == lam * lam * (off[2] ** 2 + off[3] ** 2) != 0","s1 == lam * (off[2] ** 2 + off[3] ** 2) != 0"),
 ("betas == [F(0), F(0), F(0)]","betas == [F(0), F(0), F(1)]"),
 ("[F(1, 3), F(-1, 2), F(5, 6)]","[F(1, 3), F(1, 2), F(5, 6)]")],
 'capacity-and-sakharov':[
 ("sixth, 1) == 16 * (g - 3) for","sixth, 1) == 16 * (g - 2) for"),
 ("sixth, 1) == 0] == [3])","sixth, 1) == 0] == [4])"),
 ("quadratic(g, N_RUNG_COMPONENTS, sixth, 1) == 16","quadratic(g, N_RUNG_COMPONENTS, 0, 1) == 16")]}
for k,ms in M.items():
    s=open(f'{V}/{k}/orig.py').read()
    for n,t in enumerate([(None,None)]+ms):
        assert t[0] is None or s.count(t[0])==1,(t,s.count(t[0]))
        open(f'{V}/{k}/check.py','w').write(s if t[0] is None else s.replace(*t))
        r=subprocess.run(['python3','colony/runcheck.py',f'{V}/{k}/check.py'],cwd=L,env=dict(os.environ,PYTHONPYCACHEPREFIX=f'/tmp/rm2/pc/{k[:4]}{n}'),capture_output=True,text=True)
        o=r.stdout+r.stderr; print(k[:12],'BASE' if t[0] is None else t[1][:60].replace('\n',' '),'->rc',r.returncode,o.strip().splitlines()[-1][:120],flush=True)
    open(f'{V}/{k}/check.py','w').write(s)
