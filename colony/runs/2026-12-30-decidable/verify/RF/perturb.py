import subprocess,sys
R='/home/claude/zero-divisors/colony/runcheck.py'
J=[('orig_one-lo.py','m1_transverse_s2','2 * (trp(NNt, NNt) + 4 * c * tr(NNt))','2 * (trp(NNt, NNt) + 3 * c * tr(NNt))'),
('orig_one-lo.py','m2_wick_two','wick = 1 + F(1, 2) + F(1, 2)','wick = 1 + F(1, 2)'),
('orig_one-lo.py','m3_L_offdiag','12 * (k4 - k6), 12 * (k5 - k7)],','12 * (k4 + k6), 12 * (k5 - k7)],'),
('orig_one-lo.py','m4_mix_block','M[A][8 + a] = M[8 + a][A] = om * N[A][a]','M[A][8 + a] = M[8 + a][A] = 2 * om * N[A][a]'),
('orig_spinor.py','s1_no_cot','msc(COS_TH * HALF, Phi)','msc(COS_TH, Phi)'),
('orig_spinor.py','s2_wrong_divisor','F(1, 2 * k + 1), L["vgrad"](h)','F(1, 2 * k + 2), L["vgrad"](h)'),
('orig_spinor.py','s3_dagger','(len(b) * (len(b) - 1) // 2) % 2 == 0','True'),
('orig_tensor.py','t1_no_trace_term','out = msc(tr(h), L["X_MV"])','out = msc(_p(0), L["X_MV"])'),
('orig_tensor.py','t2_hess_no_inner_proj','tproj(dirder(tproj(unit(i)), G))','tproj(dirder(unit(i), G))'),
('orig_tensor.py','t3_factor','cl = F(-1, (l - 1) * (l + 2))','cl = F(-1, l * (l + 1))'),
('orig_tensor.py','t4_Zclosed','Y * (l * (l - 1))','Y * (l * (l + 1))')]
for f,n,a,b in J:
    t=open(f).read(); assert t.count(a)>=1,(n,t.count(a)); open(n+'.py','w').write(t.replace(a,b,1))
    o=subprocess.run([sys.executable,R,n+'.py'],capture_output=True,text=True).stdout
    print(n,'count',t.count(a),'FAIL:',[l.split()[1] for l in o.splitlines() if l.startswith('FAIL')] or 'none (survives)')
