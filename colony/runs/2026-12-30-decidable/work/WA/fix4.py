d='/home/claude/zero-divisors/store/claims/synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace/'
e=open(d+'entity.md').read()
a='''    orthogonal groups; M. F. Atiyah, R. Bott and A. Shapiro, 1964, "Clifford modules", for the classes of
    Clifford modules as generators of the real K-groups of spheres, of which clauses (5), (9) and (10) are
    the cases proved here by hand;'''
b='''    orthogonal groups; M. F. Atiyah, R. Bott and A. Shapiro, "Clifford modules" (received 1963; journal data
    from memory: Topology 3, supplement 1, 1964), whose Theorem (11.5) states that the map from the groups of
    Clifford modules modulo those that extend by one generator to the real K-groups of a point in negative
    degrees is a ring isomorphism, with the groups Z_2, Z_2, 0, Z, 0, 0, 0, Z in its Table 2 (statement and
    table read on a copy of the paper on 30 December 2026; its proof rests on Bott's theorem; not imported,
    not used), of which clauses (5), (9) and (10) are the cases proved here by hand;'''
assert a in e
e=e.replace(a,b)
a2='''    that the class itself is not zero there is classical (the periodicity theorem of Bott in the form of
    Atiyah, Bott and Shapiro, from memory, not imported, not used), and the invariant of clause (8) cannot
    see it.'''
b2='''    that the class itself is not zero there is classical (the periodicity theorem of Bott in the form of
    Atiyah, Bott and Shapiro, not imported, not used), and the invariant of clause (8) cannot see it.'''
assert a2 in e
e=e.replace(a2,b2)
open(d+'entity.md','w').write(e)
print('ok')
