p='/home/claude/zero-divisors/store/claims/synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace/check.py'
s=open(p).read()
def rep(a,b,count=1):
    global s
    assert a in s, a[:70]
    s=s.replace(a,b,count)
rep('''    for m, dim in zip(ALL_M, expected):
        if m + 8 in ALL_M:
            ok = ok and ideal(m + 8)[0] == 16 * dim
''','''    period = 8
    for m, dim in zip(ALL_M, expected):
        if m + period in ALL_M:
            ok = ok and ideal(m + period)[0] == 16 * dim
''')
rep("        for seed in SEEDS[:3]:\n            g = lin(sphere_point(seed, m), mats)\n            image", "        for seed in FEW_SEEDS:\n            g = lin(sphere_point(seed, m), mats)\n            image")
rep("OFF_SPHERE = [F(1, 2), F(1, 3), 2]\n", "OFF_SPHERE = [F(1, 2), F(1, 3), 2]\nFEW_SEEDS = SEEDS[:3]\n")
rep("            u = sphere_point(seed, m - 1)                       # a point of the equator\n", "            u = equator_point(seed, m)\n")
rep('''def circle_point(a, b):''','''def equator_point(seed, m):
    """Rational unit vector orthogonal to the pole e_m (m - 1 coordinates)."""
    return sphere_point(seed, m - 1)


def circle_point(a, b):''')
rep('''    d, mats = ideal(2)
    e1 = reference(mats)
    ok = ok and mm(e1, e1) == ident(d) and mm(mscal(-1, e1), e1) == mscal(-1, ident(d))
''','''    # and P_+ is a line, so on k copies its determinant at -e_1 is (-1)^k
    d, mats = ideal(2)
    gamma = mm(lin([-1], mats), reference(mats))
    ok = ok and d == 2 and gamma == mscal(-1, ident(d)) and tr(madd(ident(d), pole(mats, d))) == 2
''')
rep('''    for m in ODD_M:
        sq = GA.sig(m, 0)
        n = m - 2
        bs = standard_frame_values(m)
        equator = {tuple(range(m - 1)): F(1)}
        sign = 1 if m % 4 == 1 else -1
        ok = ok and len(bs) == n
        ok = ok and GA.eq(alt_product_ga(bs, sq), GA.scal(sign * factorial(n), equator))
''','''    for m in ODD_M:
        n = m - 2
        sign = 1 if m % 4 == 1 else -1
        ok = ok and len(standard_frame_values(m)) == n
        ok = ok and GA.eq(alt_standard(m), GA.scal(sign * factorial(n), equatorial_pseudoscalar(m)))
''')
rep('''def top_power(mats, u, tang):''','''def alt_standard(m):
    """The alternating product of the values of omega at the standard frame, in Cl(m,0)."""
    return alt_product_ga(standard_frame_values(m), GA.sig(m, 0))


def equatorial_pseudoscalar(m):
    """e_1 e_2 ... e_{m-1} in Cl(m,0)."""
    return {tuple(range(m - 1)): F(1)}


def top_power(mats, u, tang):''')
open(p,'w').write(s)
print('ok')
