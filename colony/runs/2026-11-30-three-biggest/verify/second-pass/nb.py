from fractions import Fraction as F
MW=F('80.3692'); MZ=F('91.1880'); MP=F('1.220890e19')
for v in (F('246.22'),F('246.21'),F('246.23')):
    fl=v*v*MW*MW/8; vd=v*v*MW*MW*MZ*MZ/(8*(MZ*MZ-MW*MW))
    print(v, 'v2MW2/8 floor', fl//1, 'vs 83^4',83**4,'84^4',84**4, fl>83**4, fl<84**4, 'cond', vd//1, vd>121**4, vd<122**4)
# also with MW = 80.37 rounded
v=F('246.22'); print('MW 80.37:', (v*v*F('80.37')**2/8)//1)
# N_dS bound with stored central values; pi bounds
for pi in (F(223,71),F(22,7)):
    v=F('246.22'); vd=v*v*MW*MW*MZ*MZ/(8*(MZ*MZ-MW*MW))
    n2=3*MP**4/(8*pi*vd); print('N2max', float(n2), 'N<', float(n2)**0.5)
# exact closed form m*: kappa=0 stored models, level 52000/9
g2=F(4,9); gp2=F(1,4); xi=F(52000,9)
print('Vpure', g2*gp2*xi**2/(8*(g2+gp2)), F(54080000,81))
