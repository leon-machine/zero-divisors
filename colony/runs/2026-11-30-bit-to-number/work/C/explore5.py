"""KC5 beyond n = 10: maximal dimension of a doubly-even code in (n,0), n = 11, 12, by exhaustive enumeration
of doubly-even codes up to equivalence-free canonical form (reduced echelon basis as a sorted tuple)."""
import sys
def pc(x): return bin(x).count("1")
def run(n):
    sing = [s for s in range(1, 2 ** n) if pc(s) % 4 == 0]
    level = {(0,)}
    level = {frozenset([0])}
    k = 0
    while True:
        nxt = set()
        for C in level:
            for s in sing:
                if s in C: continue
                if all(pc(s & c) % 2 == 0 for c in C):
                    nxt.add(frozenset(C | {x ^ s for x in C}))
        if not nxt: break
        level = nxt; k += 1
        print(n, "dim", k, "codes", len(level), flush=True)
    return k
for n in (11, 12):
    print("max doubly-even dim", n, run(n), "n/2 =", n / 2, flush=True)
