import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib'); sys.path.insert(0, sys.argv[1])
import tp_premise; tp_premise.configure('/home/claude/zero-divisors/store')
from check import *
sq, e, f, v, w, p, n, P0 = modes(1)
rho = thermal(n[0], F(1,3))
plus = lin((HALF, ONE), (HALF, e[0])); minus = lin((HALF, ONE), (-HALF, e[0]))
print('1mode', density(lin((F(2, 3), P0), (F(1, 3), n[0]))) == density(rho), tau(rho))
dec, rest = decompose(sq, density(rho), [plus, minus])
print(rest, [(lam*tau(A), A, tau(prod(sq,A,n[0]))/tau(A)) for lam, A in dec])
print(prod(sq, dec[0][1], dec[1][1]) if len(dec)>1 else None)
sq, e, f, v, w, p, n, P0 = modes(2)
psi = lin((3, w[0]), (4, w[1]), (2, ONE), (1, prod(sq, w[0], w[1])))
A = orbit_atom(sq, P0, psi); rho = density(A)
plus = lin((HALF, ONE), (HALF, e[0]))
records = [n[0], GA.sub(ONE, n[0]), n[1], plus]
print([tau(prod(sq, rho, R)) for R in records], [corner(sq,R) for R in records], [is_atom(sq,R) for R in records])
for R in records:
    c = condition(sq, rho, R); print(proportional_to_an_atom(sq, c), c == density(orbit_atom(sq, A, R)))
seq = [n[0], plus, n[1]]; cur, total = rho, F(1)
for R in seq:
    total *= tau(prod(sq, cur, R)); cur = condition(sq, cur, R)
chain = prod(sq, seq[2], seq[1], seq[0])
print(total, tau(prod(sq, chain, A, dagger(chain, sq))) / tau(A))
print(tau(prod(sq, n[0], plus, A, plus, n[0])) / tau(A), tau(prod(sq, plus, n[0], A, n[0], plus)) / tau(A))
U = lin((F(3, 5), ONE), (F(4, 5), prod(sq, e[0], e[1]))); print(prod(sq, U, dagger(U, sq)) == ONE)
for t0, t1 in [(F(1, 3), F(1, 4)), (F(1, 2), F(1, 2)), (F(1, 3), F(0))]:
    rho2 = density(prod(sq, thermal(n[0], t0), thermal(n[1], t1)))
    c = condition(sq, rho2, n[0])
    dec, rest = decompose(sq, c, blade_atoms(sq))
    print(tau(prod(sq, rho2, n[0])), tau(prod(sq, c, n[0])), tau(prod(sq, c, n[1])), proportional_to_an_atom(sq, c), rest=={}, sorted(lam * tau(B) for lam, B in dec))
for R in (n[1], GA.sub(ONE, n[1]), lin((HALF, ONE), (HALF, e[1]))):
    s = prod(sq, R, p[0]); print(is_projector(sq,R), is_atom(sq,R), prod(sq, R, s, R) == s, dagger(s, sq) == s, tau(s))
rho2 = density(prod(sq, thermal(n[0], F(1, 3)), thermal(n[1], F(1, 4))))
B = orbit_atom(sq, P0, lin((1, ONE), (2, prod(sq, w[0], w[1]))))
print(condition(sq, rho2, B) == density(B), tau(prod(sq, rho2, B)))
R = [n[0], GA.sub(ONE, n[0])]
avg = GA.add(*[prod(sq, Rj, rho, Rj) for Rj in R])
x = prod(sq, R[0], lin((1, w[0]), (1, v[0])), R[1]); x = GA.add(x, dagger(x, sq))
print('interf', tau(prod(sq, rho, x)), tau(prod(sq, avg, x)), x)
rho3 = density(prod(sq, thermal(n[0], F(1, 3)), lin((1, ONE), (HALF, e[1]))))
print(GA.add(*[prod(sq, Rj, rho3, Rj) for Rj in R]) == rho3)
seeds = [orbit_atom(sq, P0, y) for y in (ONE, w[1], w[0], prod(sq, w[0], w[1]))]
dec, rest = decompose(sq, rho3, seeds)
print(rest == {}, len(dec), sorted(lam * tau(Bq) for lam, Bq in dec), [any(prod(sq, Rj, Bq) == Bq for Rj in R) for lam,Bq in dec])
sq1 = GA.sig(1, 0); print(blade_atoms(sq1))
