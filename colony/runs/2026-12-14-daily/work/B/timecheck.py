import sys, time, importlib.util, os
LAB='/home/claude/zero-divisors'
sys.path.insert(0, LAB+'/lib')
import tp_premise, GA
tp_premise.configure(LAB+'/store')
path=sys.argv[1]
sys.path.insert(0, os.path.dirname(path))
spec=importlib.util.spec_from_file_location('c', path); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
for n in sorted(x for x in dir(mod) if x.startswith('check_')):
    t=time.time(); r=getattr(mod,n)(); print('%6.2fs %s %s' % (time.time()-t, r, n))
