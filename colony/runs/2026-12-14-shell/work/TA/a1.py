from h import *

NULLS = [(1, 0, 0, 1), (3, 2, 2, 1), (-5, 3, 0, 4), (7, 2, 3, 6), (9, 1, 4, 8)]
MASSIVE = [((5, 3, 0, 0), 4), ((7, 2, 3, 0), 6), ((3, 2, 2, 0), 1), ((-5, 0, 0, 3), 4), ((9, 1, 4, 0), 8)]
OFF = [((5, 3, 0, 0), 3), ((1, 2, 0, 0), 1), ((0, 1, 1, 3), 2), ((2, 0, 0, 0), 0), ((1, 2, 0, 0), 0)]
for c in NULLS: assert Q(c) == 0
for c, mm in MASSIVE: assert Q(c) == mm * mm, (c, Q(c))

print("== null k: kernels of L_k")
for c in NULLS:
    k = vec(c)
    KL = kernel_of(lambda x: m(k, x), BL)      # {x: k x = 0}
    KR = kernel_of(lambda x: m(x, k), BL)      # {x: x k = 0}
    KE = kernel_of(lambda x: m(k, x), EVEN)
    KB = kernel_of(lambda x: m(k, x), BIV)
    two = kernel_of(lambda x: add(m(k, x), scal(7, m(x, k))) if False else None, BL) if False else None
    # two-sided: stack
    cols = [comp(m(k, {b: F(1)})) + comp(m({b: F(1)}, k)) for b in BL]
    M = [[cols[j][i] for j in range(16)] for i in range(32)]
    M = [r for r in M if any(r)]
    T = [{BL[j]: v[j] for j in range(16) if v[j] != 0} for v in GA.field_kernel(M)]
    # image k Cl k
    img = [m(k, {b: F(1)}, k) for b in BL]
    pure = {g: span_rank([grade(x, g) for x in KL if True]) for g in range(5)}
    # pure-grade elements of KL: kernel on each grade
    pg = [len(kernel_of(lambda x: m(k, x), [b for b in BL if len(b) == g])) for g in range(5)]
    print(c, "dim ker L", len(KL), "ker R", len(KR), "even", len(KE), "biv", len(KB), "two-sided", len(T),
          "grades of two-sided", sorted({len(b) for x in T for b in x}), "pure-grade dims", pg,
          "rank kClk", span_rank(img), "kClk = two-sided", span_rank(img + T) == len(T),
          "im L = ker L", span_rank([m(k, {b: F(1)}) for b in BL] + KL) == len(KL))
    Tev = [x for x in kernel_of(lambda x: m(k, x), EVEN) ]
    cols = [comp(m(k, {b: F(1)})) + comp(m({b: F(1)}, k)) for b in EVEN]
    M = [[cols[j][i] for j in range(8)] for i in range(32)]
    M = [r for r in M if any(r)]
    T2 = [{EVEN[j]: v[j] for j in range(8) if v[j] != 0} for v in GA.field_kernel(M)]
    print("    even two-sided dim", len(T2), "grades", sorted({len(b) for x in T2 for b in x}),
          "equals biv kernel", span_rank(T2 + KB) == 2 == len(KB))

print("== massive: k - m")
for c, mm in MASSIVE + OFF:
    k = vec(c)
    a = sub(k, GA.sc(mm))
    KL = kernel_of(lambda x: m(a, x), BL)
    pg = [len(kernel_of(lambda x: m(a, x), [b for b in BL if len(b) == g])) for g in range(5)]
    KE = kernel_of(lambda x: m(a, x), EVEN)
    KO = kernel_of(lambda x: m(a, x), ODD)
    line = (c, mm, "Q-m^2", Q(c) - mm * mm, "dim ker", len(KL), "pure-grade", pg, "even", len(KE), "odd", len(KO))
    if mm != 0 and Q(c) == mm * mm:
        e = scal(F(1, 2), add(ONE, scal(F(1, mm), k)))
        eb = sub(ONE, e)
        line += ("e^2=e", GA.eq(m(e, e), e), "(k-m)e=0", GA.is_zero(m(a, e)), "k-m = -2m(1-e)", GA.eq(a, scal(-2 * mm, eb)),
                 "central?", all(GA.commutes(e, g, S) for g in E),
                 "ker = e Cl", span_rank([m(e, {b: F(1)}) for b in BL] + KL) == len(KL) == span_rank([m(e, {b: F(1)}) for b in BL]),
                 "pinv", GA.eq(m(a, scal(F(1, 4 * mm * mm), a), a), a))
    elif Q(c) != mm * mm:
        inv = scal(F(1) / (Q(c) - mm * mm), add(k, GA.sc(mm)))
        line += ("inverse (k+m)/(Q-m^2)", GA.eq(m(a, inv), ONE) and GA.eq(m(inv, a), ONE))
    print(*line)
