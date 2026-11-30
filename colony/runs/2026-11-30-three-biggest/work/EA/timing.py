import time, admcheck_lib as A
t=time.time()
H1=A.field(5)
G1,G2,fld=A.st.einstein_orders(H1)
print(time.time()-t)
t=time.time()
C0,Ca,det,TH=A.adm_side(H1,A.WPOT)
print(time.time()-t)
