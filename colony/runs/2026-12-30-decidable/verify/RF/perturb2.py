import subprocess,sys
S='/home/claude/zero-divisors/store/claims/synthesis.'
O=S+'one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point/check.py'
T=S+'tensor-harmonics-of-the-two-sphere-derived-with-their-completeness/check.py'
J=[(O,'p2_ricci','E[4 * A + nu][4 * A + nu] -= 2','E[4 * A + nu][4 * A + nu] -= 3'),
(O,'p2_omega_sign','w[16 + a][4 * A + mu] = N[A][a] / 2','w[16 + a][4 * A + mu] = -N[A][a] / 2'),
(O,'p2_riemann_sign','Om[4 * A + mu][4 * A + nu] += 1\n                    Om[4 * A + nu][4 * A + mu] -= 1','Om[4 * A + mu][4 * A + nu] -= 1\n                    Om[4 * A + nu][4 * A + mu] += 1'),
(O,'p2_doublet_yukawa','yq = QI(F(1, 2))','yq = QI(F(1, 3))'),
(O,'p2_doublet_gauge_landau','g0 = gamma(3, [g, g, g, gp]','g0 = gamma(2, [g, g, g, gp]'),
(T,'p2_no_trace_term','out = msc(tr(h), L["X_MV"])','out = msc(_p(0), L["X_MV"])')]
for f,n,a,b in J:
    t=open(f).read(); assert t.count(a)==1,(n,t.count(a)); open(n+'.py','w').write(t.replace(a,b))
    o=subprocess.run([sys.executable,'/home/claude/zero-divisors/colony/runcheck.py',n+'.py'],capture_output=True,text=True).stdout
    print(n,[l.split('(')[0] for l in o.splitlines() if l.startswith('FAIL')] or 'SURVIVES')
