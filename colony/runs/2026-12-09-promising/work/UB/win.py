import re,sys
i,fn,pat,w=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
t=open(f'/home/claude/zero-divisors/store/claims/{i}/{fn}').read()
last=-1
for m in re.finditer(pat,t):
    if m.start()<last: continue
    ln=t.count('\n',0,m.start())+1
    print(f'--- {fn}:{ln}'); print(t[max(0,m.start()-w):m.end()+w].replace('\n',' ⏎ ')); last=m.end()+w
