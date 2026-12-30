# Referee RS: own route. 4x4 rational matrices (Jordan-Wigner), explicit areas and grid enumeration.
from fractions import Fraction as F
from itertools import product, permutations
from math import comb, factorial
def mm(A,B): return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
def kr(A,B): return [[a*b for a in ra for b in rb] for ra in A for rb in B]
def ad(*Ms): return [[sum(M[i][j] for M in Ms) for j in range(len(Ms[0]))] for i in range(len(Ms[0]))]
def sc(c,A): return [[F(c)*x for x in r] for r in A]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def T(A): return [list(r) for r in zip(*A)]
I=[[1,0],[0,1]];X=[[0,1],[1,0]];W=[[0,1],[-1,0]];Z=mm(W,X)
I4=kr(I,I)
e1,f1=kr(X,I),kr(W,I); p1=mm(f1,e1); e2,f2=mm(p1,kr(I,X)),mm(p1,kr(I,W)); p2=mm(f2,e2)
assert mm(e1,e1)==I4 and mm(f1,f1)==sc(-1,I4) and mm(e1,e2)==sc(-1,mm(e2,e1)) and mm(f1,f2)==sc(-1,mm(f2,f1))
A=[e1,p1];B=[mm(e2,p1),p2]
rho0=sc(F(1,4),mm(ad(I4,mm(A[0],B[0])),ad(I4,sc(-1,mm(A[1],B[1])))))
def rho(u):
    r=ad(I4,sc(u,mm(B[0],B[1]))); R=mm(mm(r,rho0),T(r)); return sc(1/tr(R),R)
R=rho(F(-1,2)); val=lambda x:tr(mm(R,x))
E={(i,j):val(mm(A[i],B[j])) for i in(0,1) for j in(0,1)}
print("E",[str(E[k]) for k in sorted(E)],"marg",[str(val(x)) for x in A+B],"S",E[0,0]+E[0,1]+E[1,0]-E[1,1])
Sg=sc(F(1,2),ad(I4,mm(A[0],B[0]),sc(-1,mm(mm(A[0],A[1]),mm(B[0],B[1]))),mm(A[1],B[1])))
print("Sigma",mm(Sg,Sg)==I4,T(Sg)==Sg,[mm(mm(Sg,A[i]),Sg)==B[i] for i in(0,1)],all(mm(mm(Sg,rho(F(u))),Sg)==rho(F(u)) for u in(0,1,-3,F(-1,2),F(2,7))))
# exact areas: cell decomposition by all thresholds; one representative per cell
sg=lambda c:1 if c else -1
def seq(first,x,y,e,shared):
    if first=='A': a=sg(x<F(1,2)); return a,sg(y<(1+a*e)/2)
    if shared: b=sg(x<F(1,2)); return sg(y<(1+b*e)/2),b
    b=sg(y<F(1,2)); return sg(x<(1+b*e)/2),b
for sh in(False,True):
  for e in(F(3,5),F(4,5),F(-3,5)):
    c=sorted({F(0),F(1),F(1,2),(1-e)/2,(1+e)/2}); w=0; wt={'A':{}, 'B':{}}
    for x0,x1 in zip(c,c[1:]):
      for y0,y1 in zip(c,c[1:]):
        ar=(x1-x0)*(y1-y0); d={o:seq(o,x0,y0,e,sh) for o in 'AB'}
        w+=ar*(d['A']!=d['B'])
        for o in 'AB': wt[o][d[o]]=wt[o].get(d[o],0)+ar
    print("shared" if sh else "own",e,"order-dep",w,all(wt[o][k]==(1+k[0]*k[1]*e)/4 for o in 'AB' for k in wt[o]))
    print("   counts",[sum(seq('A',F(k,2**n),F(l,2**n),e,sh)!=seq('B',F(k,2**n),F(l,2**n),e,sh) for k in range(2**n) for l in range(2**n)) for n in range(1,6)])
print("FINITE n: freq of (+,+) and marginals, own rungs, E=3/5; (P): 2/5, 1/2")
for n in(1,2,4,6):
  N=2**n
  for o in 'AB':
    c={}
    for k in range(N):
      for l in range(N):
        d=seq(o,F(k,N),F(l,N),F(3,5),False); c[d]=c.get(d,0)+1
    print("  n",n,"first",o,"(++)",F(c[1,1],N*N),"a=+",F(c[1,1]+c.get((1,-1),0),N*N),"b=+",F(c[1,1]+c.get((-1,1),0),N*N))
# distant-setting dependence of A-then-B
c=sorted({F(0),F(1)}|{(1+s*t)/2 for s in(1,-1) for t in(F(3,5),F(4,5))}); nl=0;dist={}
for a in(1,-1):
  for y0,y1 in zip(c,c[1:]):
    b={k:sg(y0<(1+a*E[k])/2) for k in E}; ar=F(1,2)*(y1-y0)
    if any(b[0,j]!=b[1,j] for j in(0,1)): nl+=ar
    s=a*(b[0,0]+b[0,1]+b[1,0]-b[1,1]); dist[s]=dist.get(s,0)+ar
print("nonlocal weight",nl,{k:str(v) for k,v in dist.items()})
# clause (vi)
for j in(0,1):
  for y0,y1 in zip(c,c[1:]):
    r=[sum(F(1,2)*(y0<(1+a*E[i,j])/2) for a in(1,-1)) for i in(0,1)]
    if r[0]!=r[1]: print("  (vi) j",j+1,[str(y0),str(y1)],[str(q) for q in r])
# (iv) two-second-events solution counts
for e in(F(3,5),F(4,5),F(-3,5)):
  c=[F(0),(1-abs(e))/2,(1+abs(e))/2,F(1)];cnt={}
  for x0,x1 in zip(c,c[1:]):
    for y0,y1 in zip(c,c[1:]):
      k=sum(a==sg(x0<(1+b*e)/2) and b==sg(y0<(1+a*e)/2) for a in(1,-1) for b in(1,-1)); cnt[k]=cnt.get(k,0)+(x1-x0)*(y1-y0)
  print("both-second",e,{k:str(v) for k,v in cnt.items()})
# joint rule on ONE shared reading with a fixed party label, no event order, no distinct rungs
for k,e in E.items():
  cuts=[(1+e)/4,F(1,2),(3-e)/4,F(1)]; w=[cuts[0]]+[cuts[i]-cuts[i-1] for i in(1,2,3)]
  assert w==[(1+e)/4,(1-e)/4,(1-e)/4,(1+e)/4]
print("joint one-reading rule (++),(+-),(-+),(--) by party label: exact weights at all settings")
# ENTITY 1
y=lambda s:sum(F(b,2**(k+1)) for k,b in enumerate(s)); st=list(product((0,1),repeat=4)); P=[F(9,25),F(16,25),F(25,169),F(64,289)]
for t in(F(1,2),F(1,3),F(1,5)):
  r=[sum(t**sum(s)*(1-t)**(4-sum(s)) for s in st if y(s)<p) for p in P]; print(t,[str(q) for q in r],[abs(q-p)>F(1,16) for q,p in zip(r,P)])
ch=lambda g:[sum((y(s)<p)!=(y(g(s))<p) for s in st) for p in P]
print("flip1",ch(lambda s:(1-s[0],)+s[1:]),"rev",ch(lambda s:s[::-1]),"halves",ch(lambda s:s[2:]+s[:2]))
def G(s): return sum(F(sum(s[:k+1])%2,2**(k+1)) for k in range(len(s)))
print("Gray diff",ch(lambda s:s), [sum((y(s)<p)!=(G(s)<p) for s in st) for p in P])
def pair(p1,c1,c0):
  d={}
  for s in st:
    for t in st:
      a=int(y(s)<p1); b=int(y(t)<(c1 if a else c0)); d[a,b]=d.get((a,b),0)+1
  return d
print("on1 then on2",pair(P[0],0,1),"on2 then on1",pair(P[1],0,1),"uncond both", sum(y(s)<P[0] and y(t)<P[1] for s in st for t in st))
# counterexample to 'the symmetric extension alone': two later rungs, density (1/4)(1+e)(1+e') type (matrices), pure, uniform on strings
up=sc(F(1,4),mm(ad(I4,e1),ad(I4,mm(e2,p1))))   # e1 and e2 p1 commute, squares 1: pure state
on1=sc(F(1,2),ad(I4,p1));on2=sc(F(1,2),ad(I4,p2))
off=lambda o:ad(I4,sc(-1,o))
print("pure:",mm(up,up)==up and tr(up)==1,"string weights",[str(tr(mm(up,mm(q,r)))) for q in(on1,off(on1)) for r in(on2,off(on2))],"value of e1:",tr(mm(up,e1)))
ev=sc(F(1,4),ad(I4,sc(1,mm(A[0],B[0]))))    # even: e1 e2 p1 even
print("even, uniform, not symmetric:",[str(tr(mm(ev,mm(q,r)))) for q in(on1,off(on1)) for r in(on2,off(on2))],"value of e1(e2p1):",tr(mm(ev,mm(A[0],B[0]))),"projector",mm(sc(2,ev),sc(2,ev))==sc(2,ev))
# ENTITY 2
for n in(2,3):
  S=list(product((0,1),repeat=n)); D=[F(m,2**n) for m in range(2**n)]; aff=0;tot=0
  for perm in permutations(D):
    FF=dict(zip(S,perm)); tot+=1; z=FF[(0,)*n]; u=[FF[tuple(int(i==k) for i in range(n))]-z for k in range(n)]
    aff+=all(FF[s]==z+sum(a*b for a,b in zip(u,s)) for s in S)
  print(n,tot,aff,2**n*factorial(n))
for n in range(2,11):
  q={0}
  for j in range(n+1): q|={a+comb(n,j) for a in q}
  print(n,[m for m in range(2**n+1) if m not in q][:4],end='; ')
print()
for n in(4,8,16):
  q=[F(sum(comb(n,j) for j in range(c)),2**n) for c in range(n+2)]; print(n,[str(min(abs(p-a) for a in q)) for p in P],F(comb(n,n//2),2**(n+1)))
