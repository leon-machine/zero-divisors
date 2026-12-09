import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from patchlib import *
i='synthesis.imported-haefner-nicolas-dirac-characteristic-problem-on-light-cones-near-the-vertex'
d=start(i)
rep(d+'/entity.md', "the store reads its scalars in span{1, I_4}, and nothing in the clause depends on the matrix form.",
 "the store reads its scalars in the unit of the Dirac field, which for the field of mass m > 0 in the even form is right multiplication by I sigma_3 and at m = 0 may be taken as I_4 (conventions, the massive Dirac field in the even form), and nothing in the clause depends on the matrix form or on which of the two is used: the clauses are statements about real norms and real-linear maps.")
v=bump(d, 'restatement of the unit of the cone-data space for the massive field (right I sigma_3; I_4 at m = 0); the imported statements are unchanged',
 'restatement',
 'the outside_ga declaration read the scalars of the cone-data space L^2 tensor C^2 of a Dirac field of mass m >= 0 in span{1, I_4}; for m > 0 the field\'s unit is right multiplication by I sigma_3 (conventions, decision of 4 December 2026)',
 'synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share: check.py::check_left_i4_reverses_the_mass_and_right_i_sigma3_keeps_it',
 'unit_audit_2026_12_09',
 'Version 2 -> 3 (op.massive-dirac-unit-audit, kind (a), wording only). The declaration\'s sentence on the scalars of the cone-data space names the field\'s unit. Clauses (a) to (c) are about real norms (the flux identity) and real-linear isometries and do not depend on the unit; no imported statement changed.')
print(i, v)
