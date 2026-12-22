"""R2 own code: lattice gravity as Laurent polynomials in t1,t2,t3 (no use of the entity's helpers)."""
from fractions import Fraction as F
import itertools
H=F(1,2)
def mul(a,b):
    o={}
    for x,u in a.items():
        for y,v in b.items():
            k=tuple(i+j for i,j in zip(x,y)); o[k]=o.get(k,0)+u*v
    return {k:v for k,v in o.items() if v}
def add(*a):
    o={}
    for p in a:
        for k,v in p.items(): o[k]=o.get(k,0)+v
    return {k:v for k,v in o.items() if v}
def sc(c,a): return {k:c*v for k,v in a.items() if c*v}
def T(i,n=1): return {tuple(n if j==i else 0 for j in range(3)):F(1)}
ONE={(0,0,0):F(1)}
b=[add(ONE,sc(-1,T(i))) for i in range(3)]
s=[add(T(i,-1),sc(-1,ONE)) for i in range(3)]
Lp=[mul(b[i],s[i]) for i in range(3)]
def g(h,i,j): return h.get((min(i,j),max(i,j)),{})
def Dop(h):
    o={}
    for i,j in ((0,1),(0,2),(1,2)): o=add(o,sc(2,mul(mul(b[i],b[j]),g(h,i,j))))
    for i in range(3):
        for k in range(3):
            if k!=i: o=add(o,sc(-1,mul(Lp[k],g(h,i,i))))
    return o
def Gop(h):
    G={}
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]
        G[i,i]=add(sc(H,mul(Lp[k],g(h,j,j))),sc(H,mul(Lp[j],g(h,k,k))),sc(-1,mul(mul(b[j],b[k]),g(h,j,k))))
    for i,j in ((0,1),(0,2),(1,2)):
        k=3-i-j
        G[i,j]=sc(H,add(sc(-1,mul(Lp[k],g(h,i,j))),mul(mul(s[i],b[k]),g(h,j,k)),mul(mul(s[j],b[k]),g(h,i,k)),sc(-1,mul(mul(s[i],s[j]),g(h,k,k)))))
    return G
def C(p,i): return add(mul(s[i],g(p,i,i)),*[mul(b[j],g(p,i,j)) for j in range(3) if j!=i])
KEYS=[(i,j) for i in range(3) for j in range(i,3)]
if __name__=="__main__":
    # identities C G=0, tr G=-D/2, on each generator
    for k in KEYS:
        h={k:ONE}; G=Gop(h)
        assert all(C(G,i)=={} for i in range(3)); assert add(G[0,0],G[1,1],G[2,2])==sc(-H,Dop(h))
    print("C G = 0 and tr G = -D/2 identically: ok")
    # stated ray along axis cut at N, d=4
    N=15;d=4
    phi={(n,0,0):F(-min(n,d)) for n in range(1,N)}
    f={(0,0):sc(H,phi),(1,1):sc(-H,phi),(2,2):sc(-H,phi)}
    D=Dop(f); print("ray D near:",{k:v for k,v in D.items() if k[0]<N-1})
    G=Gop(f)
    for m in range(1,9):
        print("cross-section n=",m,"nonzero",sum(1 for c in G for x in G[c] if x[0]==m), end=";")
    print()
    base=lambda m:{(c,x[1:]):v for c in G for x,v in G[c].items() if x[0]==m}
    print("first section from which G is constant:",min(m for m in range(1,9) if all(base(q)==base(8) for q in range(m,9))),"d=",d)
    print("trace on plateau zero:",all(sum(base(7).get(((i,i),y),0) for i in range(3))==0 for y in itertools.product((-1,0,1),repeat=2)))
    # energy per unit length <f,G f> on plateau
    w=lambda c:1 if c[0]==c[1] else 2
    e=lambda m:sum(w(c)*v*f.get(c,{}).get(x,0) for c in G for x,v in G[c].items() if x[0]==m)
    print("<f,G[f]> per plateau section:",e(7),"(= d^2 =",d*d,")")
    # periodic count
    L=9
    wrap=lambda p:{k:v for k,v in add(*[{tuple(q%L for q in k):v} for k,v in p.items()]).items()} if p else {}
    ph={(n,0,0):F((n-1)%L,L) for n in range(L)}
    fp={(0,0):sc(H,ph),(1,1):sc(-H,ph),(2,2):sc(-H,ph)}
    print("periodic D:",wrap(Dop(fp)),"count",sum(len(wrap(v)) for v in Gop(fp).values()))
    # (v)
    ph={(1,0,0):F(-1),**{(n,0,0):F(-2) for n in range(2,7)}}
    print("partner:",Dop({(0,0):sc(H,ph),(1,1):sc(-H,ph),(2,2):sc(-H,ph)}))
    # NEW: a dressing along ANY lattice path to infinity, finite tests: staircase
    # local dressing of (1 - t^{+-e_j}) (1-t_1) shifted along the path
    def local(j,sgn,at,i=0):
        # field l with D l = (1 - t_j^{sgn}) (1 - t_i) t^{at}
        shift={at:F(1)} if sgn>0 else mul({at:F(-1)},T(j,-1))
        if j!=i: return {(min(i,j),max(i,j)):sc(H,shift)}
        p=mul(shift,T(i,1))         # b_i^2 = t_i Delta_i
        return {(m,m):sc(H if m==i else -H,p) for m in range(3)}
    path=[(1,1),(2,1),(0,1),(0,1),(1,-1),(2,1),(0,-1),(2,1)]; at=(0,0,0); tot={}
    for j,sg in path:
        l=local(j,sg,at); 
        for k,v in l.items(): tot[k]=add(tot.get(k,{}),v)
        at=tuple(a+(sg if q==j else 0) for q,a in enumerate(at))
    # D tot = b_1 (1 - t^at)  -> -D tot = delta_{e1}-delta_0 + far end
    print("arbitrary path, end",at,"D:",Dop({k:sc(-1,v) for k,v in tot.items()}))
