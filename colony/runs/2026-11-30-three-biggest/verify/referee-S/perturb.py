import sys,subprocess,os
src,out,old,new=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
t=open(src).read(); assert t.count(old)>=1,(old,t.count(old)); t=t.replace(old,new,1)
os.makedirs(os.path.dirname(out),exist_ok=True); open(out,'w').write(t)
r=subprocess.run([sys.executable,'colony/runcheck.py',out],capture_output=True,text=True)
print('\n'.join(l[:160] for l in r.stdout.splitlines() if l.startswith(('PASS check','FAIL')))); print('exit',r.returncode)
