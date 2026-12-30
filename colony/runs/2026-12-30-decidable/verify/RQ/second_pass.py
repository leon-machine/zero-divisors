import re
from nu_own import *
def isq(z): return (z[0]**2,z[1]**2)
t=open('/home/claude/zero-divisors/store/claims/synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120/entity.md').read()
t=t[t.find('## formal'):t.find('## technical')]
def num(s):
    s=s.replace('\\;','').strip(); sg=-1 if s.startswith('-') else 1; s=s.lstrip('-')
    m=re.fullmatch(r'\\tfrac\{?(\d+?)\}?\{?(10\^\{?\d+\}?|\d+)\}?',s)
    if s.startswith('\\tfrac'):
        r=s[6:]
        if r[0]=='{': a,b=re.fullmatch(r'\{(\d+)\}\{(.+)\}',r).groups()
        else: a,b=r[0],r[1:].strip('{}') 
        p=re.fullmatch(r'10\^\{?(\d+)\}?',b); return sg*F(int(a),10**int(p[1]) if p else int(b))
    p=re.fullmatch(r'10\^\{?(\d+)\}?',s); return sg*F(10**int(p[1]) if p else int(s))
pts=[]
for m in re.findall(r'\$\((-?\\tfrac[^$]*?|-?\\tfrac[^$]*?)\)\$',t):
    q=[num(x) for x in re.split(r'[,;](?!\s*$)',m.replace('\\;','')) if x.strip()]
    if len(q)==7: pts.append(q)
print(len(pts),'points parsed from the statement')
W={'N19':(F(430,1000),F(596,1000),F(2023,10**5),F(2376,10**5)),'N24':(F(435,1000),F(585,1000),F(2030,10**5),F(2388,10**5)),
   'I19':(F(437,1000),F(597,1000),F(2053,10**5),F(2397,10**5)),'I24':(F(440,1000),F(584,1000),F(2060,10**5),F(2409,10**5))}
import nu_own
for k,q in enumerate(pts):
    inv=k==len(pts)-1; a,b,r=q[:3],q[3:6],q[6]
    Me,N=texture(a),light(b,r); le,ln=roots(Me),roots(N); s=lambda l:sorted(range(3),key=lambda i:ab(l[i])[1])
    oe,on=s(le),s(ln); on=[on[1],on[2],on[0]] if inv else on
    P=[proj(Me,le,i) for i in oe]; Q=[proj(N,ln,i) for i in on]
    def U(i,j):
        z=(F(0),F(0))
        for x in range(3):
            for y in range(3): z=iadd(z,imul(P[i][x][y],Q[j][x][y]))
        return z
    s13=U(0,2); c=isub((F(1),)*2,s13); s12=idiv(U(0,1),c); s23=idiv(U(1,2),c)
    me=[ab(le[i]) for i in oe]; m=[ab(ln[i]) for i in on]; em,mt=idiv(me[0],me[1]),idiv(me[1],me[2])
    In=lambda z,l,h:l<=z[0] and z[1]<=h
    d21=isub(isq(m[1]),isq(m[0])); d31=isub(isq(m[1]),isq(m[2])) if inv else isub(isq(m[2]),isq(m[0]))
    lo=(max(F(73,10**6)/d21[1],F(245,10**5)/d31[1]),max(F(73,10**6)/d21[0],F(245,10**5)/d31[0])); hi=(min(F(77,10**6)/d21[1],F(255,10**5)/d31[1]),min(F(77,10**6)/d21[0],F(255,10**5)/d31[0]))
    base=In(em,F(483,10**5),F(484,10**5)) and In(mt,F(594,10**4),F(596,10**4)) and In(s12,F(275,1000),F(345,1000)) and lo[1]<hi[0]
    met=[w for w,(p,q1,u,v) in W.items() if w[0]==('I' if inv else 'N') and In(s23,p,q1) and In(s13,u,v)]
    L=m[2] if inv else m[0]; S=(sum(z[0] for z in m),sum(z[1] for z in m)); f=lambda z,x:1e3*(float(z)**2*float(x))**.5
    print('abcdefghij'[k],base,met,'m1 %.4f..%.4f sum %.3f..%.3f'%(f(L[0],lo[0]),f(L[1],hi[1]),f(S[0],lo[0]),f(S[1],hi[1])),'|A| %.4f |B| %.4f B2rho %.3f'%(norm(a),norm(b),norm(b)**2*abs(float(r))),'s12 %.6f s23 %.6f s13 %.6f'%tuple(float(z[0]) for z in(s12,s23,s13)))
# mirror rebuttal, exact, with coefficients from mirror_own.py (own chemical-potential route)
C={'sym':((F(6,13),F(12,37),F(198,481)),(-185,52,711),F(28,79),F(7821,6734)),'br':((F(206,461),F(140,461),F(198,461)),(-95,16,333),F(12,37),F(1221,922))}
for ph,((p,q,k),(u,v,w),c,s) in C.items():
    for D in((F(1,2),F(1,5),F(3,10)),(F(-3,4),F(2),F(-1,4)),(F(1,3),F(3,5),F(1,15))):
        eq=F(u,w)*D[0]+F(v,w)*(D[1]+D[2]); y=F(1,50); n=F(1); eq0=F(u+2*v,3*w)
        own=(p*D[0]+q*(D[1]+D[2])+k*(eq+y))/c==1+s*y; ef=(p*D[0]+q*(D[1]+D[2])+k*(eq0+y))/c==1+s*y
        print(ph,D,'sum',sum(D),'own-value slope',own,'| equal-flavour reference gives slope',ef)
