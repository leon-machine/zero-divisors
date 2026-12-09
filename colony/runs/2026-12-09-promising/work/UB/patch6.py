import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from patchlib import *
i='synthesis.spin-product-state-of-the-massless-dirac-field-is-odd-under-chirality-and-never-hadamard'
TU='synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share'
d=start(i)
import shutil, os
if os.path.exists(d+'/__pycache__'): shutil.rmtree(d+'/__pycache__')
rep(d+'/entity.md', "the field theory's unit the right unit $\\psi \\mapsto \\psi I_{4}$ (numbers read in $\\mathrm{span}\\{1, I_{4}\\}$)",
 "the field theory's unit the right unit $\\psi \\mapsto \\psi I_{4}$ (numbers read in $\\mathrm{span}\\{1, I_{4}\\}$; the spinor values lie in the left ideal $\\Cl(1,3)\\tfrac12(1 + e_{3}e_{0})$, on which this right unit is right multiplication by $I_{4}e_{3}e_{0}$, the unit of the Dirac field of mass $m > 0$ in the even form, \\claimref{"+TU+"}(iii), and gauge invariance of a state is meant for its phases)")
v=bump(d, "one sentence fixing the ideal on which the right unit acts, so that it is the unit of the massive field (right I sigma_3 on the even form); no clause changed",
 'restatement',
 "the right unit psi -> psi I_4 was stated on spinor values without saying on which left ideal; on Cl(1,3)(1 + e_3 e_0)/2 it is right multiplication by I sigma_3, the unit of the massive field in the even form, and on the complementary ideal it is minus it, so gauge invariance was not defined for m > 0",
 TU+': check.py::check_right_i4_on_the_bispinor_ideal_is_right_i_sigma3_on_the_even_field',
 'unit_audit_2026_12_09',
 "Version 3 -> 4 (op.massive-dirac-unit-audit, kind (a)). One sentence in the formal statement names the left ideal of the spinor values, on which the right unit I_4 is the massive field's unit. Clauses (i) and (ii) use only a right unit commuting with left multiplications and the chirality I_4 psi I_4; clause (iii) uses the two-level system whose unit is that right unit. No clause, number or check changed.")
print(i, v)
