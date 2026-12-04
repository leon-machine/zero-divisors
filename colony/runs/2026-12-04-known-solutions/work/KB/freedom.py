import sys; sys.path.insert(0,'/home/claude/phys-graph/lib')
exec(open("/home/claude/phys-graph/store/claims/synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field/check.py").read().replace("from tp_premise import premise","premise=lambda x:None"))
BL=GA.all_blades(4)
def comm(a,b): return GA.sub(mul(a,b),mul(b,a))
BIV=[mul(G[i],G[j]) for i in range(4) for j in range(i+1,4)]
def unpack(u,off): return {BL[i]:u[off+i] for i in range(16) if u[off+i]!=0}
def eqs(u, reflect, ward, sigma=True, vertex=True):
    X0=unpack(u,0); X=[unpack(u,16*(1+n)) for n in range(4)]; Y=[unpack(u,80+16*n) for n in range(4)]
    out=[]
    def put(mv):
        out.extend(mv.get(b,Fr(0)) for b in BL)
    for B in BIV:
        if sigma:
            put(comm(B,X0))
            for n in range(4):
                v=comm(B,G[n]); put(GA.sub(GA.add(*[GA.scal(v.get((mu,),Fr(0)),X[mu]) for mu in range(4)]),comm(B,X[n])))
        if vertex:
            for n in range(4):
                v=comm(B,G[n]); put(GA.sub(GA.add(*[GA.scal(v.get((mu,),Fr(0)),Y[mu]) for mu in range(4)]),comm(B,Y[n])))
    if reflect:
        if sigma:
            put(GA.sub(mul(G[0],X0,G[0]),X0))
        for n in range(4):
            v=mul(G[0],G[n],G[0])
            if sigma: put(GA.sub(GA.add(*[GA.scal(v.get((mu,),Fr(0)),X[mu]) for mu in range(4)]),mul(G[0],X[n],G[0])))
            if vertex: put(GA.sub(GA.add(*[GA.scal(v.get((mu,),Fr(0)),Y[mu]) for mu in range(4)]),mul(G[0],Y[n],G[0])))
    if ward:
        for n in range(4): put(GA.add(X[n],Y[n]))
    return out
def nullity(reflect, ward, sigma, vertex, nun):
    cols=[]
    for j in range(144):
        u=[Fr(0)]*144; u[j]=Fr(1); cols.append(eqs(u,reflect,ward,sigma,vertex))
    # unknowns used
    used=[j for j in range(144) if (sigma and j<80) or (vertex and j>=80)]
    M_=[[cols[j][i] for j in used] for i in range(len(cols[0]))]
    return len(used)-GA.mat_rank(M_)
print("sigma cov", nullity(False,False,True,False,80))
print("sigma cov+refl", nullity(True,False,True,False,80))
print("vertex cov", nullity(False,False,False,True,64))
print("vertex cov+refl", nullity(True,False,False,True,64))
print("joint cov+refl+ward", nullity(True,True,True,True,144))
print("joint cov+ward", nullity(False,True,True,True,144))
