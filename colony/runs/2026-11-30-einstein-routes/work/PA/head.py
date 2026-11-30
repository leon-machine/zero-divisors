"""Path independence with one generator: exact checks.

Space is the plane e_0 . x = const of Cl(1,3), signature (+,-,-,-). The first-order field in the gauge
h(e_0) = 0 is a symmetric map h of the three space directions with momentum pi, and the matter enters through
its energy density E, momentum density P_a and stress S_ab, as in the stored closure result, whose polynomial
and flow engines are reused here (same conventions, same sample data).

Part B (flows). For fields with quadratic generators every flow is a linear map A_F(z) = {z, F} of the field
data, and the flow of a bracket is the commutator of the flows; relations between generators are checked as
identities between such maps on polynomial data (the three space labels are the first three variables).
Part T (three test objects). A local functional linear in pi, in a test field theta of symmetric maps and
bilinear in two lapses N, M is a polynomial in three momenta: N ~ e^{p.x}, M ~ e^{q.x}, theta ~ e^{r.x} and
pi ~ e^{k.x} with k = -(p + q + r); equality modulo total derivatives is equality of polynomials. Variables
3..5 are q and 6..8 are r.

Units: gamma = g = s = 1 in Part T (the general case follows by the scaling h -> s h, pi -> s pi of the
stored result).
"""
from fractions import Fraction as F

import GA
from GA import gen
from tp_premise import premise

CLOSURE_ID = "synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order"
MODELS_ID = "synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models"
WEYL_FLAT_ID = ("synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-"
                "is-the-trace-free-channel")
MAXWELL_ID = "synthesis.imported-maxwell-stress-spacetime-algebra"

SP = (0, 1, 2)
NVAR = 9


