"""R2: image of D on boxes, by exact elimination mod a large prime and over Q for the 3-box; also the converse on random sigma."""
from lattice import *
import random
random.seed(7)
P=2**61-1
def rank(rows):
    piv={}
    for r in rows:
        r={k:(v.numerator*pow(v.denominator,-1,P))%P for k,v in r.items()}
        while r:
            k=min(r)
            if k in piv:
                c=r[k]; q=piv[k]
                for a,v in q.items():
                    n=(r.get(a,0)-c*v)%P
                    if n: r[a]=n
                    else: r.pop(a,None)
            else:
                i=pow(r[k],-1,P); piv[k]={a:v*i%P for a,v in r.items()}; break
    return len(piv)
for n in (3,4,5):
    box=set(itertools.product(range(n),repeat=3)); rows=[]
    # fields whose D stays in the box: b_i b_j and Delta_i generators (combos of h_ii), all inside
    for at in itertools.product(range(-1,n+1),repeat=3):
        for i,j in ((0,1),(0,2),(1,2)):
            r=Dop({(i,j):{at:H}}); 
            if set(r)<=box: rows.append(r)
        for i in range(3):
            r=Dop({(m,m):{at:H if m==i else -H} for m in range(3)})
            if set(r)<=box: rows.append(r)
    print(n,"rank",rank(rows),"expected",n**3-4)
    for _ in range(3):
        sg={x:F(random.randint(-5,5)) for x in box}
        r0=rank(rows); M=[sum(sg.values())]+[sum(v*x[i] for x,v in sg.items()) for i in range(3)]
        bad=rank(rows+[sg])-r0
        # correct the moments with four sites
        z=(0,0,0); c=dict(sg)
        for i in range(3):
            e=tuple(int(i==k) for k in range(3)); c[e]-=M[i+1]; c[z]+=M[i+1]
        c[z]-=M[0]; c={k:v for k,v in c.items() if v}
        print("  random sigma in span:",bad==0,"; with moments removed:",rank(rows+[c])-r0==0)
