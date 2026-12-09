"""synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp: exact checks.

Cl_Q(p,q) on blades; the dagger sends a blade to its inverse; tau is the scalar part. A state is given by
its density rho (self-adjoint, tau(rho) = 1, tau(rho y y^dagger) >= 0): omega(x) = tau(rho x). An atom is a
projector whose corner has only its own multiples as self-adjoint elements; the state sharp on an atom A
has density A / tau(A).

(i)   compression by an atom: P h P = (tau(P h)/tau(P)) P for self-adjoint h, so conditioning any real
      functional on an atom gives the atom's functional.
(ii)  the reduction step rho -> rho - rho P rho / c: the subtracted element is a positive multiple of an
      atom, the remainder is non-negative and annihilates P; iterated over a blade family it writes sampled
      states as mixtures of at most 2^m atoms, in corners of real, complex and quaternion type.
(iii) conditioning on a record: a sharp state stays sharp and the weights of a sequence multiply; a mixed
      state conditioned on a record that is not an atom is in general sharp on no atom.
(iv)  a mixture of atoms below the records exists exactly for states without interference between records.
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

ONE = GA.sc(F(1))
HALF = F(1, 2)
BORN = "synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional"
CAR = "tower.ladder-pairs-satisfy-car-vectors"
SIGS = [(1, 0), (0, 1), (1, 1), (2, 0), (0, 2), (3, 0), (0, 3), (2, 1), (1, 2), (1, 3), (2, 2), (3, 1), (0, 4),
        (4, 0)]
# number of atoms in the mixture found for the sampled full-rank state, and (corner, self-adjoint corner)
EXPECTED_TERMS = {(1, 0): (2, 1, 1), (0, 1): (1, 2, 1), (1, 1): (2, 1, 1), (2, 0): (2, 1, 1), (0, 2): (1, 4, 1),
                  (3, 0): (2, 2, 1), (0, 3): (2, 4, 1), (2, 1): (4, 1, 1), (1, 2): (2, 2, 1), (1, 3): (2, 4, 1),
                  (2, 2): (4, 1, 1), (3, 1): (4, 1, 1), (0, 4): (2, 4, 1), (4, 0): (2, 4, 1)}
SEED = [1, 2, 0, -1, 3, 0, 1, 1, -2, 1, 0, 2, 1, -1, 0, 3, 2, 0, 1, 0, 0, 1, 0, -1, 1, 1, 3, 0, 0, -2, 1]


def dsign(b, sq):
    g = len(b)
    s = (-1) ** (g * (g - 1) // 2)
    for i in b:
        s *= sq[i]
    return s


def dagger(x, sq):
    return {b: c * dsign(b, sq) for b, c in x.items()}


def prod(sq, *xs):
    r = ONE
    for x in xs:
        r = GA.mul(r, x, sq)
    return r


def lin(*terms):
    r = {}
    for c, x in terms:
        r = GA.add(r, GA.scal(F(c), x))
    return r


def tau(x):
    return x.get((), F(0))


def blade(b):
    return {tuple(b): F(1)}


def blades_commute(b1, b2):
    return (len(b1) * len(b2) - len(set(b1) & set(b2))) % 2 == 0


def maximal_set(sq):
    """Greedy maximal independent commuting set of blades of square +1."""
    gens, group = [], {(): F(1)}
    for b in GA.all_blades(len(sq)):
        if not b or dsign(b, sq) != 1 or b in group:
            continue
        if any(not blades_commute(b, g) for g in gens):
            continue
        new = {}
        for t, s in group.items():
            c, bb = GA.blade_mul(t, b, sq)
            new[bb] = s * c
        group.update(new)
        gens.append(b)
    return gens


def blade_atoms(sq):
    gens = maximal_set(sq)
    out = []
    for mask in range(2 ** len(gens)):
        P = ONE
        for i, b in enumerate(gens):
            s = -1 if (mask >> i) & 1 else 1
            P = prod(sq, P, lin((HALF, ONE), (HALF * s, blade(b))))
        out.append(P)
    return out


def vec(x, blades):
    return [x.get(b, F(0)) for b in blades]


def corner(sq, P):
    """(dimension of P A P, dimension of its self-adjoint part)."""
    blades = GA.all_blades(len(sq))
    full, sym = [], []
    for b in blades:
        y = prod(sq, P, blade(b), P)
        full.append(vec(y, blades))
        sym.append(vec(GA.add(y, dagger(y, sq)), blades))
    return GA.rank_of_vectors(full), GA.rank_of_vectors(sym)


def is_projector(sq, P):
    return P != {} and dagger(P, sq) == P and prod(sq, P, P) == P


def is_atom(sq, P):
    return is_projector(sq, P) and corner(sq, P)[1] == 1


def element(sq, shift):
    blades = GA.all_blades(len(sq))
    x = {b: F(SEED[(i * 7 + shift) % len(SEED)]) for i, b in enumerate(blades)}
    return {b: c for b, c in x.items() if c != 0}


def orbit_atom(sq, P, y):
    lam = tau(prod(sq, P, dagger(y, sq), y)) / tau(P)
    return GA.scal(F(1) / lam, prod(sq, y, P, dagger(y, sq)))


def density(A):
    return GA.scal(F(1) / tau(A), A)


def sample_density(sq, nterms, shift):
    rho = {}
    for k in range(nterms):
        y = element(sq, 3 * k + shift)
        rho = GA.add(rho, prod(sq, y, dagger(y, sq)))
    return density(rho)


def reduce_once(sq, rho, P):
    """One step: (weight of the atom's density, the atom, the remainder), for tau(rho P) > 0."""
    c = tau(prod(sq, P, rho)) / tau(P)
    M = prod(sq, rho, P, rho)
    n = tau(prod(sq, P, rho, rho)) / tau(P)
    A = GA.scal(F(1) / n, M)
    return n / c, A, GA.sub(rho, GA.scal(F(1) / c, M))


def decompose(sq, rho, seeds):
    """rho = sum_i lam_i A_i with atoms A_i and lam_i > 0; each seed is used at most once."""
    out = []
    for P in seeds:
        if rho == {}:
            break
        if tau(prod(sq, P, rho)) > 0:
            lam, A, rho = reduce_once(sq, rho, P)
            out.append((lam, A))
    return out, rho


def proportional_to_an_atom(sq, rho):
    """Is the density rho the density of an atom (rho = A / tau(A), A an atom)?"""
    r2 = prod(sq, rho, rho)
    if r2 == {}:
        return False
    c = tau(r2) / tau(rho)
    if GA.sub(r2, GA.scal(c, rho)) != {}:
        return False
    return is_atom(sq, GA.scal(F(1) / c, rho))


def condition(sq, rho, R):
    M = prod(sq, R, rho, R)
    return GA.scal(F(1) / tau(M), M)


def modes(m):
    sq = tuple(s for _ in range(m) for s in (1, -1))
    e = [GA.gen(2 * k) for k in range(m)]
    f = [GA.gen(2 * k + 1) for k in range(m)]
    v = [lin((HALF, e[k]), (HALF, f[k])) for k in range(m)]
    w = [lin((HALF, e[k]), (-HALF, f[k])) for k in range(m)]
    p = [prod(sq, f[k], e[k]) for k in range(m)]
    n = [prod(sq, w[k], v[k]) for k in range(m)]
    P0 = ONE
    for k in range(m):
        P0 = prod(sq, P0, lin((HALF, ONE), (HALF, p[k])))
    return sq, e, f, v, w, p, n, P0


def thermal(n_k, t):
    return lin((t, n_k), (1 - t, GA.sub(ONE, n_k)))


def check_compression_by_an_atom_and_conditioning_on_an_atom():
    premise(BORN)
    ok = True
    # values of the non-positive functional on the blade atom and on the orbit atom; trace of the atoms
    expected = {(2, 2): (F(3, 4), F(59, 84), F(1, 4)), (3, 0): (F(3, 2), F(5, 6), HALF),
                (1, 3): (F(3, 2), F(83, 74), HALF), (0, 3): (F(3, 2), F(3, 2), HALF)}
    got = {}
    for p, q in [(2, 2), (3, 0), (1, 3), (0, 3)]:
        sq = GA.sig(p, q)
        blades = GA.all_blades(p + q)
        P = blade_atoms(sq)[0]
        Q = orbit_atom(sq, P, element(sq, p + 2 * q))
        # a real functional that is not positive: density 1 + 2 b for a blade b of square +1
        b1 = next(b for b in blades if b and dsign(b, sq) == 1)
        nu = lin((1, ONE), (2, blade(b1)))
        z = lin((1, ONE), (-1, blade(b1)))
        ok = ok and tau(prod(sq, nu, z, dagger(z, sq))) == -2            # nu is not positive
        got[(p, q)] = (tau(prod(sq, nu, P)), tau(prod(sq, nu, Q)), tau(Q))
        for A in (P, Q):
            ok = ok and is_atom(sq, A)
            for b in blades:
                h = GA.add(blade(b), dagger(blade(b), sq))        # self-adjoint: 2b or 0
                ok = ok and prod(sq, A, h, A) == GA.scal(tau(prod(sq, A, h)) / tau(A), A)
            den = tau(prod(sq, nu, A))
            if den != 0:
                for b in blades:
                    lhs = tau(prod(sq, nu, A, blade(b), A)) / den
                    ok = ok and lhs == tau(prod(sq, A, blade(b))) / tau(A)
            ok = ok and den != 0
    ok = ok and got == expected
    GA.check("P h P = (tau(P h)/tau(P)) P for self-adjoint h and blade and orbit atoms in (2,2), (3,0), (1,3), "
             "(0,3); a real functional that is not positive, conditioned on the atom, is the atom's functional", ok)
    return ok


def check_reduction_step_remainder_is_non_negative_and_annihilates_the_seed():
    premise(BORN)
    ok = True
    # weight of the atom split off, for the blade seed and for the orbit seed
    expected = {(1, 1): [F(137, 242), F(949, 1474)], (3, 0): [F(55, 81), F(383, 981)],
                (1, 3): [F(57, 80), F(11865, 22928)], (2, 2): [F(2143, 5152), F(69975, 191072)],
                (0, 3): [F(23, 30), F(23, 30)]}
    got = {}
    for p, q in [(1, 1), (3, 0), (1, 3), (2, 2), (0, 3)]:
        sq = GA.sig(p, q)
        rho = sample_density(sq, 3, p + 2 * q)
        got[(p, q)] = []
        for P in (blade_atoms(sq)[0], orbit_atom(sq, blade_atoms(sq)[0], element(sq, 11))):
            if not tau(prod(sq, P, rho)) > 0:
                ok = False
                continue
            lam, A, rest = reduce_once(sq, rho, P)
            got[(p, q)].append(lam * tau(A))
            ok = ok and tau(rest) == 1 - lam * tau(A)
            ok = ok and lam > 0 and is_atom(sq, A) and tau(A) == tau(P)
            ok = ok and prod(sq, rest, P) == {} and prod(sq, P, rest) == {} and dagger(rest, sq) == rest
            ok = ok and GA.add(rest, GA.scal(lam, A)) == rho
            for k in range(4):
                z = element(sq, 5 * k + 1)
                ok = ok and tau(prod(sq, rest, z, dagger(z, sq))) >= 0
    ok = ok and got == expected
    GA.check("reduction step in (1,1), (3,0), (1,3), (2,2), (0,3), blade and orbit seeds: the subtracted element "
             "is a positive multiple of an atom of the seed's trace, the remainder is self-adjoint, annihilates "
             "the seed on both sides and is non-negative on sampled y y^dagger", ok)
    return ok


def check_sampled_states_are_mixtures_of_at_most_two_to_the_m_atoms():
    premise(BORN)
    ok = True
    table = {}
    for p, q in SIGS:
        sq = GA.sig(p, q)
        seeds = blade_atoms(sq)
        dims = corner(sq, seeds[0])
        for nterms in (1, 2, 6):
            rho = sample_density(sq, nterms, p + 2 * q)
            dec, rest = decompose(sq, rho, seeds)
            total = {}
            for lam, A in dec:
                ok = ok and lam > 0 and is_atom(sq, A)
                total = GA.add(total, GA.scal(lam, A))
            ok = ok and rest == {} and total == rho and len(dec) <= len(seeds)
            ok = ok and sum(lam * tau(A) for lam, A in dec) == 1
            if nterms == 6:
                table[(p, q)] = (len(dec),) + dims
    ok = ok and table == EXPECTED_TERMS
    # a state that is not given as a sum of squares: density 1 + b/2, b a blade of square +1
    for p, q in [(2, 0), (3, 0), (1, 3), (2, 2)]:
        sq = GA.sig(p, q)
        b1 = next(b for b in GA.all_blades(p + q)[::-1] if b and dsign(b, sq) == 1)
        rho = lin((1, ONE), (HALF, blade(b1)))
        dec, rest = decompose(sq, rho, blade_atoms(sq))
        total = {}
        for lam, A in dec:
            ok = ok and lam > 0 and is_atom(sq, A)
            total = GA.add(total, GA.scal(lam, A))
        ok = ok and rest == {} and total == rho
    GA.check("in 14 signatures with p + q <= 4 the sampled states of rank 1, 2 and full are mixtures of atoms with "
             "positive rational weights of sum 1, at most 2^m of them; counts and corner dimensions as tabled "
             "(corners of dimension 1, 2 and 4); densities 1 + b/2 likewise", ok)
    return ok


def check_one_mode_mixtures_are_not_unique_and_the_commutative_case_is():
    premise(BORN)
    premise(CAR)
    sq, e, f, v, w, p, n, P0 = modes(1)
    ok = prod(sq, v[0], P0) == {} and GA.add(P0, n[0]) == ONE and is_atom(sq, P0) and is_atom(sq, n[0])
    t = F(1, 3)
    rho = thermal(n[0], t)
    plus = lin((HALF, ONE), (HALF, e[0]))
    minus = lin((HALF, ONE), (-HALF, e[0]))
    # occupation mixture: weights 2/3 (empty) and 1/3 (full); in units tau(atom) = 1/2 the density is
    # (2/3) 2 P0 + (1/3) 2 n
    ok = ok and density(lin((F(2, 3), P0), (F(1, 3), n[0]))) == density(rho)
    dec, rest = decompose(sq, density(rho), [plus, minus])
    ok = ok and rest == {} and len(dec) == 2
    weights = [lam * tau(A) for lam, A in dec]
    ok = ok and weights == [F(5, 9), F(4, 9)]
    A1, A2 = dec[0][1], dec[1][1]
    # the first atom is that of the ray 2 + w on the vacuum, the second is (1 - e)/2; they are not orthogonal
    ok = ok and A1 == orbit_atom(sq, P0, lin((2, ONE), (1, w[0]))) and A2 == minus
    ok = ok and tau(prod(sq, A1, n[0])) / tau(A1) == F(1, 5) and tau(prod(sq, A2, n[0])) / tau(A2) == HALF
    ok = ok and A1 not in (P0, n[0]) and prod(sq, A1, A2) != {}
    ok = ok and all(is_atom(sq, A) for A in (A1, A2))
    # same weights of every projector from both mixtures
    for E in (plus, n[0], orbit_atom(sq, P0, lin((3, ONE), (4, w[0])))):
        a = F(2, 3) * tau(prod(sq, P0, E)) / tau(P0) + F(1, 3) * tau(prod(sq, n[0], E)) / tau(n[0])
        b = sum(wt * tau(prod(sq, A, E)) / tau(A) for wt, (lam, A) in zip(weights, dec))
        ok = ok and a == b == tau(prod(sq, density(rho), E))
    # half weight: two different orthogonal mixtures with the same weights
    ok = ok and lin((HALF, P0), (HALF, n[0])) == lin((HALF, plus), (HALF, minus)) == GA.scal(HALF, ONE)
    # Cl(1,0): the two atoms are the only ones
    sq1 = GA.sig(1, 0)
    atoms1 = blade_atoms(sq1)
    cnt = 0
    for a in range(-3, 4):
        for b in range(-3, 4):
            x = lin((F(a, 2), ONE), (F(b, 2), GA.gen(0)))
            if is_projector(sq1, x) and corner(sq1, x)[1] == 1:
                cnt += 1
                ok = ok and x in atoms1
    ok = ok and cnt == 2 and len(atoms1) == 2
    GA.check("one mode, weight 1/3: the occupation mixture (2/3, 1/3) and a second mixture of two other "
             "atoms, not orthogonal, with weights (5/9, 4/9) give every sampled projector the same weight; the half "
             "weight is two different equal mixtures; Cl(1,0) has exactly two atoms", ok)
    return ok


def check_conditioning_a_sharp_state_on_records_keeps_it_sharp_and_weights_multiply():
    premise(BORN)
    premise(CAR)
    sq, e, f, v, w, p, n, P0 = modes(2)
    psi = lin((3, w[0]), (4, w[1]), (2, ONE), (1, prod(sq, w[0], w[1])))
    A = orbit_atom(sq, P0, psi)
    rho = density(A)
    plus = lin((HALF, ONE), (HALF, e[0]))
    records = [n[0], GA.sub(ONE, n[0]), n[1], plus]
    weights = [tau(prod(sq, rho, R)) for R in records]
    ok = weights == [F(1, 3), F(2, 3), F(17, 30), F(5, 6)]
    for R in records:
        ok = ok and not is_atom(sq, R) and corner(sq, R) == (4, 3)
        c = condition(sq, rho, R)
        ok = ok and proportional_to_an_atom(sq, c)
        ok = ok and c == density(orbit_atom(sq, A, R))          # the atom R A R / n
    # a sequence of three records: the weight is a product of conditional weights, each from an atom
    seq = [n[0], plus, n[1]]
    cur, total = rho, F(1)
    for R in seq:
        total *= tau(prod(sq, cur, R))
        cur = condition(sq, cur, R)
        ok = ok and proportional_to_an_atom(sq, cur)
    chain = prod(sq, seq[2], seq[1], seq[0])
    direct = tau(prod(sq, chain, A, dagger(chain, sq))) / tau(A)
    ok = ok and total == direct == F(1, 60)
    # the order of two records that do not commute matters
    ok = ok and tau(prod(sq, n[0], plus, A, plus, n[0])) / tau(A) == F(5, 12)
    ok = ok and tau(prod(sq, plus, n[0], A, n[0], plus)) / tau(A) == F(1, 6)
    # unitaries keep sharpness: an even unitary with rational coefficients
    U = lin((F(3, 5), ONE), (F(4, 5), prod(sq, e[0], e[1])))
    ok = ok and prod(sq, U, dagger(U, sq)) == ONE
    ok = ok and is_atom(sq, prod(sq, U, A, dagger(U, sq)))
    GA.check("two modes, the state sharp on the atom of 3w0 + 4w1 + 2 + w0w1: records n0, 1 - n0, n1, (1 + e0)/2 "
             "(none an atom, corners (4,3)) have weights 1/3, 2/3, 17/30, 5/6 and each conditional state is "
             "sharp on the atom R A R/n; the sequence n0, (1 + e0)/2, n1 has weight 1/60, the product of the "
             "conditional weights; the two orders of n0 and (1 + e0)/2 give 5/12 and 1/6", ok)
    return ok


def check_mixed_state_conditioned_on_a_record_that_is_not_an_atom_is_sharp_on_no_atom():
    premise(BORN)
    premise(CAR)
    sq, e, f, v, w, p, n, P0 = modes(2)
    ok = True
    results = []
    for t0, t1 in [(F(1, 3), F(1, 4)), (F(1, 2), F(1, 2)), (F(1, 3), F(0))]:
        rho = density(prod(sq, thermal(n[0], t0), thermal(n[1], t1)))
        c = condition(sq, rho, n[0])
        ok = ok and tau(prod(sq, rho, n[0])) == t0
        ok = ok and tau(prod(sq, c, n[0])) == 1                       # sharp on the record
        ok = ok and tau(prod(sq, c, n[1])) == t1                      # the other mode is untouched
        results.append(proportional_to_an_atom(sq, c))
        # no atom has value 1: the largest value of an atom in the conditional state is max(t1, 1 - t1)
        occupation = [orbit_atom(sq, P0, y) for y in (ONE, w[1], w[0], prod(sq, w[0], w[1]))]
        dec, rest = decompose(sq, c, occupation)
        ok = ok and rest == {} and sorted(lam * tau(A) for lam, A in dec) == sorted(x for x in (t1, 1 - t1) if x)
        ok = ok and all(prod(sq, n[0], A) == A for lam, A in dec)
    ok = ok and results == [False, False, True]
    # a record on the record mode alone is never an atom of the algebra of system and record
    for R in (n[1], GA.sub(ONE, n[1]), lin((HALF, ONE), (HALF, e[1]))):
        s = prod(sq, R, p[0])
        ok = ok and is_projector(sq, R) and not is_atom(sq, R)
        ok = ok and prod(sq, R, s, R) == s and dagger(s, sq) == s and tau(s) == 0 and s != {}
    # (GS) is sufficient, not necessary: an equal mixture of one atom below each record is not sharp,
    # and both conditional states are sharp on atoms
    up, down = prod(sq, n[0], n[1]), prod(sq, GA.sub(ONE, n[0]), GA.sub(ONE, n[1]))
    mixed = lin((2, up), (2, down))
    ok = ok and tau(mixed) == 1 and not proportional_to_an_atom(sq, mixed)
    ok = ok and is_atom(sq, up) and is_atom(sq, down) and tau(up) == F(1, 4)
    ok = ok and condition(sq, mixed, n[0]) == density(up) and tau(prod(sq, mixed, n[0])) == HALF
    ok = ok and condition(sq, mixed, GA.sub(ONE, n[0])) == density(down)
    # conditioning on an atom makes any state sharp
    rho = density(prod(sq, thermal(n[0], F(1, 3)), thermal(n[1], F(1, 4))))
    A = orbit_atom(sq, P0, lin((1, ONE), (2, prod(sq, w[0], w[1]))))
    ok = ok and condition(sq, rho, A) == density(A) and tau(prod(sq, rho, A)) == F(1, 6)
    GA.check("two modes with occupation weights (1/3, 1/4) and (1/2, 1/2): the conditional state on the record n0 "
             "is sharp on n0 and on no atom (a mixture with weights t1, 1 - t1); with (1/3, 0) it is sharp on an "
             "atom; a projector of the second mode alone is not an atom; conditioning the first state on the "
             "atom of 1 + 2 w0 w1 (weight 1/6) gives that atom's state", ok)
    return ok


def check_mixture_of_atoms_below_the_records_exists_exactly_without_interference():
    premise(BORN)
    premise(CAR)
    sq, e, f, v, w, p, n, P0 = modes(2)
    R = [n[0], GA.sub(ONE, n[0])]
    psi = lin((3, w[0]), (4, w[1]), (2, ONE), (1, prod(sq, w[0], w[1])))
    A = orbit_atom(sq, P0, psi)
    rho = density(A)
    avg = GA.add(*[prod(sq, Rj, rho, Rj) for Rj in R])
    ok = avg != rho and tau(avg) == 1
    # the averaged state: a mixture of the two conditional atoms, each below its record
    parts = [orbit_atom(sq, A, Rj) for Rj in R]
    wts = [tau(prod(sq, rho, Rj)) for Rj in R]
    ok = ok and wts == [F(1, 3), F(2, 3)]
    ok = ok and avg == GA.add(*[GA.scal(wt, density(B)) for wt, B in zip(wts, parts)])
    ok = ok and all(prod(sq, Rj, B) == B and is_atom(sq, B) for Rj, B in zip(R, parts))
    # the sharp state itself: its atom is below neither record, and its interference is not zero
    ok = ok and all(prod(sq, Rj, A) != A for Rj in R)
    x = prod(sq, R[0], lin((1, w[0]), (1, v[0])), R[1])
    x = GA.add(x, dagger(x, sq))
    ok = ok and tau(prod(sq, rho, x)) == F(2, 3) and tau(prod(sq, avg, x)) == 0
    # a mixed state without interference: its reduction seeded below the records stays below them
    rho2 = density(prod(sq, thermal(n[0], F(1, 3)), lin((1, ONE), (HALF, e[1]))))
    ok = ok and GA.add(*[prod(sq, Rj, rho2, Rj) for Rj in R]) == rho2
    seeds = [orbit_atom(sq, P0, y) for y in (ONE, w[1], w[0], prod(sq, w[0], w[1]))]
    dec, rest = decompose(sq, rho2, seeds)
    ok = ok and rest == {} and len(dec) == 4
    ok = ok and all(any(prod(sq, Rj, B) == B for Rj in R) and is_atom(sq, B) for lam, B in dec)
    ok = ok and sorted(lam * tau(B) for lam, B in dec) == [F(1, 8), F(5, 24), F(1, 4), F(5, 12)]
    # not sharp: two different mixtures below the records n1, 1 - n1 (half weight on the spectator mode 0)
    plus = lin((HALF, ONE), (HALF, e[0]))
    minus = lin((HALF, ONE), (-HALF, e[0]))
    four = [prod(sq, B, n[1]) for B in (GA.sub(ONE, n[0]), n[0], plus, minus)]
    ok = ok and all(is_atom(sq, B) and prod(sq, n[1], B) == B for B in four)
    ok = ok and lin((HALF, four[0]), (HALF, four[1])) == lin((HALF, four[2]), (HALF, four[3]))
    ok = ok and len({tuple(sorted(B.items())) for B in four}) == 4
    GA.check("two modes, records n0 and 1 - n0: the sharp state has interference 2/3 on one element and its atom "
             "is below neither record; its average over the records is the mixture (1/3, 2/3) of the two "
             "conditional atoms, each below its record; a mixed state without interference is a mixture of four "
             "atoms below the records with weights 1/8, 5/24, 1/4, 5/12", ok)
    return ok
