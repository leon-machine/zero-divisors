"""Scratch: load the stored closure check's machinery (read-only) and compute the linear map
X -> 16 pi^2 beta_X on the four invariant quadratic forms N, m, Re Q, Im Q."""
import importlib.util, os, sys
from fractions import Fraction as F
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import GA, tp_premise
tp_premise.configure(os.path.join(LAB, "store"))
p = os.path.join(LAB, "store/claims/synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings/check.py")
spec = importlib.util.spec_from_file_location("closure", p)
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
QI = GA.QI

def forms():
    QR, QIm, gens = C.setting()
    I8 = [[F(1) if i == j else F(0) for j in range(8)] for i in range(8)]
    Nh = [[x / 2 for x in r] for r in I8]
    mh = [[(F(1, 2) if i < 4 else F(-1, 2)) if i == j else F(0) for j in range(8)] for i in range(8)]
    return [Nh, mh, QR, QIm], gens

def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(8)) for j in range(8)] for i in range(8)]

def quad(M, phi):
    return sum(M[i][j] * phi[i] * phi[j] for i in range(8) for j in range(8))

def gamma_L(g, gp, ys, gens, coef=3):
    Y2 = C.y2_matrix(ys) if ys is not None else [[F(0)] * 8 for _ in range(8)]
    gc = [g, g, g, gp]
    G = [[sum(coef * gc[A] ** 2 * sum(gens[A][i][m_] * gens[A][m_][j] for m_ in range(8)) for A in range(4)) for j in range(8)] for i in range(8)]
    return [[Y2[i][j] + G[i][j] for j in range(8)] for i in range(8)]

def Lmatrix(k, g, gp, ys):
    """L_ij: coefficient of 2 B_i in 4 tr(V'' Bhat_j) + 4 phi.gamma_L.Bhat_j.phi."""
    B, gens = forms()
    lam = C.tensor_of(k)
    gam = gamma_L(g, gp, ys, gens)
    pts = C.POINTS[:6]
    rows = [[2 * quad(Bi, p) for Bi in B] for p in pts]
    assert GA.rank_of_vectors(rows) == 4
    L = [[None] * 4 for _ in range(4)]
    for j in range(4):
        gB = mm(gam, B[j])
        rhs = []
        for p in pts:
            V2, _ = C.derivs(lam, p)
            tr = sum(V2[a][b] * B[j][a][b] for a in range(8) for b in range(8))
            rhs.append(4 * tr + 4 * quad(gB, p))
        aug = [r + [x] for r, x in zip(rows, rhs)]
        assert GA.rank_of_vectors(aug) == 4, "does not close on the four invariants"
        m_ = [r[:] for r in aug]
        for col in range(4):
            piv = next(r for r in range(col, len(m_)) if m_[r][col] != 0)
            m_[col], m_[piv] = m_[piv], m_[col]
            m_[col] = [x / m_[col][col] for x in m_[col]]
            for r in range(len(m_)):
                if r != col and m_[r][col] != 0:
                    f = m_[r][col]
                    m_[r] = [x - f * y for x, y in zip(m_[r], m_[col])]
        for i in range(4):
            L[i][j] = m_[i][4]
    return L
