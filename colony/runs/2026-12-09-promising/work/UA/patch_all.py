import sys; sys.path.insert(0,'colony/runs/2026-12-09-promising/work/UA')
from mkpatch import *
REF=r'Theorem \claimref{%s}'%NEW
def add_premise(dst,fn):
    c=open(dst+'/check.py').read()
    a='def '+fn+'():\n'
    assert c.count(a)==1
    c=c.replace(a,a+'    premise("'+NEW+'")  # the unit of the generator field values and the one null vacuum\n')
    open(dst+'/check.py','w').write(c)

def finish(dst,fm,body,note,k,what,full=None):
    txt=full if full is not None else NOTE_COMMON%what
    fm=fm[:k]+note%(txt.replace("'","''"))+fm[k:]
    open(dst+'/entity.md','w').write(fm+body)

# ---- 55 flat null planes
i='synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes'
dst=start(i); e=open(dst+'/entity.md').read()
fm,body,nv,note,k=header(e,'restatement of the unit on the generator field values of the massive field: right multiplication by I sigma_3, with the definition of gauge invariance (audit of op.massive-dirac-unit-audit)',
 'version 5 read the unit of the compressed kernels of the mass-m_0 field as left multiplication by I_4 on the even values (proof, (ii): "on the compressed, even kernels below it is the same as the left unit") and did not say for which phase its states are gauge-invariant; for m_0 > 0 left I_4 reverses the sign of the mass and is not a unit of the field')
a=r"and $K = L^{2}(\R^{2}, d^{2}y)\otimes V_{\Lambda}$."
b=a+r" The unit of the field of mass $m_{0}$ on its even values, and so of $V_{\Lambda}$, of $K$ and of the kernels below, is right multiplication by $I\sigma_{3}$ ($I\sigma_{3} = e_{2}e_{1}$), and a gauge-invariant state is one invariant under the charge phase $\psi \mapsto \psi e^{I\sigma_{3}\theta}$; numbers are written in $\mathrm{span}\{1, I_{4}\}$ and act on $V_{\Lambda}$ through that unit. At $m_{0} = 0$ left multiplication by $I_{4}$ may be used instead; on $V_{\Lambda}$ the two agree on one half and are opposite on the other, and the null vacuum is the same state for both (" + REF + r"(i), (iv))."
body=rep(body,a,b,None)
assert body.count(b)>=1
finish(dst,fm,body,note,k,'the formal statement names the unit of V_Lambda and K as right multiplication by I sigma_3 and gauge invariance as invariance under psi -> psi e^{I sigma_3 theta}; the proof of (ii) no longer identifies the right unit of the bispinor kernels with left multiplication by I_4 on the compressed kernels; at m_0 = 0 left I_4 may still be used.')
p=open(dst+'/proof-main.tex').read()
p=rep(p,r"on the compressed, even kernels below it is the same as the left unit)", r"under $\psi \mapsto \psi(1 + e_{0})\tfrac12(1 + e_{3}e_{0})$ it is right multiplication by $I\sigma_{3}$ on the even field, " + REF + r"(iii); on the compressed kernels below it stays this right unit, a number in front of $\Lambda$, which for $m_{0} > 0$ is not left multiplication by $I_{4}$ on $V_{\Lambda}$: the two agree on one half of $V_{\Lambda}$ and are opposite on the other, its (i), and at $m_{0} = 0$ either may be used)")
open(dst+'/proof-main.tex','w').write(p)
add_premise(dst,'check_good_part_projector_drops_the_mass')

# ---- 78 propagator
i='synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface'
dst=start(i); e=open(dst+'/entity.md').read()
fm,body,nv,note,k=header(e,'restatement of the unit on the even spinor values: right multiplication by I sigma_3 for every mass (audit of op.massive-dirac-unit-audit)',
 'version 5 took the spinors to be even multivectors of a field of mass m_0 >= 0 and let the unit I_4 act on them from the right; on even values right and left I_4 agree and reverse the sign of the mass, so for m_0 > 0 that is not a unit of the field')
a=r"(the field theory's unit $I_{4}$; numbers are read in $\mathrm{span}\{1, I_{4}\}$)"
b=r"(numbers are read in $\mathrm{span}\{1, I_{4}\}$ and act on the even values of $V_{\Lambda}$ through the field's unit, right multiplication by $I\sigma_{3}$, for every $m_{0} \ge 0$; a gauge-invariant state is one invariant under $\psi \mapsto \psi e^{I\sigma_{3}\theta}$; at $m_{0} = 0$ left multiplication by $I_{4}$ may be used instead, and the null vacuum is the same state for both, " + REF + r"(i), (iv))"
body=rep(body,a,b)
finish(dst,fm,body,note,k,'in the Conventions of the proof the unit acting on the right of the even spinors is I sigma_3, which commutes with the mass term and every left factor and is the right unit x -> x I_4 of the bispinor kernels; the formal statement says through which unit the numbers of W_0 act on V_Lambda and for which phase the states are gauge-invariant.')
p=open(dst+'/proof-main.tex').read()
p=rep(p,r"and the mass term and the unit $I_{4}$ (the field theory's unit) act on the right, so they commute with every left factor; numbers are read in $\mathrm{span}\{1, I_{4}\}$,",
 r"and the mass term and the field's unit act on the right, so they commute with every left factor: on the even values the unit is right multiplication by $I\sigma_{3}$, which commutes with the mass term for every $m_{0} \ge 0$ and is the right unit $x \mapsto xI_{4}$ of the bispinor kernels (" + REF + r"(ii), (iii); right, equivalently left, multiplication of even values by $I_{4}$ reverses the sign of $m_{0}$ and serves only at $m_{0} = 0$); numbers are read in $\mathrm{span}\{1, I_{4}\}$ and act through that unit,")
open(dst+'/proof-main.tex','w').write(p)
add_premise(dst,'check_projector_algebra_of_the_null_trace')

# ---- 105 (HS)
i='synthesis.hadamard-scaling-limit-premise'
dst=start(i); e=open(dst+'/entity.md').read()
fm,body,nv,note,k=header(e,'restatement of the unit of the generator field values and of gauge invariance for the field of mass m_0 >= 0: right multiplication by I sigma_3 (audit of op.massive-dirac-unit-audit)',
 "version 8 named the unit of W_0 and of the generator field values, for every m_0 >= 0, as the field theory's unit I_4 of the single-algebra field (even chiral values, a massless field) and did not say for which phase its states are gauge-invariant; for m_0 > 0 left I_4 on the even values reverses the sign of the mass and is not a unit of the field")
a=r"(the unit is the field theory's unit $I_{4}$, Definition \claimref{obj.field-theory.single-algebra-field}; numbers are read in $\mathrm{span}\{1, I_{4}\}$)"
b=r"(numbers are read in $\mathrm{span}\{1, I_{4}\}$; on the even values $V_{\Lambda}$ of the generator field they act through the unit of the Dirac field of mass $m_{0}$ in the even form, right multiplication by $I\sigma_{3}$, and a gauge-invariant state is one invariant under the charge phase $\psi \mapsto \psi e^{I\sigma_{3}\theta}$; at $m_{0} = 0$ the unit may equally be the field theory's $I_{4}$ of Definition \claimref{obj.field-theory.single-algebra-field}, by left multiplication; on $V_{\Lambda}$ the two agree on one half and are opposite on the other, and the null vacuum is the same state for both, " + REF + r"(i), (iv))"
body=rep(body,a,b,None)
finish(dst,fm,body,note,k,"the formal statement and the Conventions of the proof say that the numbers of W_0 act on the generator field values through right multiplication by I sigma_3 and that gauge invariance is invariance under psi -> psi e^{I sigma_3 theta}; the reading with the single-algebra field's I_4 is kept for m_0 = 0. Clauses (a), (b) and the local form of (N+) are statements about the limit state, which is the same for both units.")
p=open(dst+'/proof-main.tex').read()
p=rep(p,r"(the unit is the field theory's unit $I_{4}$; numbers are read in $\mathrm{span}\{1, I_{4}\}$, and",
 r"(numbers are read in $\mathrm{span}\{1, I_{4}\}$ and act on the even values $V_{\Lambda}$ through the field's unit, right multiplication by $I\sigma_{3}$, for every $m_{0} \ge 0$, with gauge invariance meant for $\psi \mapsto \psi e^{I\sigma_{3}\theta}$; at $m_{0} = 0$ left multiplication by $I_{4}$ may be used instead, and the null vacuum is the same state for both, " + REF + r"(i), (iv); and")
open(dst+'/proof-main.tex','w').write(p)
add_premise(dst,'check_projector_identity_and_null_flux_of_the_dirac_current')

# ---- 117 Dimock (imported)
i='synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field'
dst=start(i); e=open(dst+'/entity.md').read()
fm,body,nv,note,k=header(e,"restatement of the reading of the source's unit on the even spinor values: right multiplication by I sigma_3 for every mass (audit of op.massive-dirac-unit-audit)",
 "version 3 read the factor of the source's normalisation as -I_4 with I_4 the field's unit on the (even) spinor values, for every m_0 >= 0; for m_0 > 0 left I_4 on even values reverses the sign of the mass and is not the unit of the field",add_use=False)
a=r"(in the source's normalisation the formula carries a factor $-I_{4}$, $I_{4}$ the field's unit on the spinor values, with $p'$"
b=r"(in the source's normalisation the formula carries minus the field's unit as a factor, which on the even spinor values is $\Phi \mapsto -\Phi I\sigma_{3}$, right multiplication, for every $m_{0} \ge 0$, and on bispinor values the right unit $x \mapsto -xI_{4}$; at $m_{0} = 0$ left multiplication by $I_{4}$ also serves, and for $m_{0} > 0$ it reverses the sign of the mass; with $p'$"
n=body.count(a); assert n>=1
body=body.replace(a,b)
finish(dst,fm,body,note,k,None,full="Audit of op.massive-dirac-unit-audit (Leon's decision of 4 December 2026). Kind (a): the parenthesis on the source's normalisation in clause (b) gave the unit I_4 to the spinor values of the Dirac field of mass m_0 >= 0. Restated with right multiplication by I sigma_3 on the even values (the right unit x -> x I_4 on bispinor values), not by a restriction to m_0 = 0. The Fact's content (the field algebra, the reproducing formula in the store's normalisation and the anticommutator pairing) does not contain the unit and is unchanged; the source_formal field keeps the earlier form. This imported Fact has no derivation, so no premise is added; the relation of the two readings is " + NEW + " (iii).")

# ---- h-e on the eternal hole: kind (a) after review
i='synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge'
dst=start(i); e=open(dst+'/entity.md').read()
fm,body,nv,note,k=header(e,'restatement of the carrier unit in clause (iv) for a field of mass m_0 > 0: the restriction of right multiplication by I sigma_3, with gauge invariance meant for it (audit of op.massive-dirac-unit-audit)',
 'version 1, clause (iv), said that the flux-trace restriction of a state of the field is a state of the carrier of the continuum mode space (unit I_4), gauge-invariant and quasi-free when the state is, while (Had-K) admits the massive field; a state invariant under the charge phase is gauge-invariant for left I_4 on the classes only if its symbol commutes with the chirality Gamma')
a=r"gauge-invariant and quasi-free when $\omega$ is."
b=a+r" Here the carrier's unit is the restriction of the field's unit, right multiplication by $I\sigma_{3} = \gamma_{2}\gamma_{1}$ on the even-form field, for every $m_{0} \ge 0$: it acts on the classes modulo the kernel of the null tangent and commutes with the translations along the generators, with the boost and with every left multiplication; gauge invariance of $\omega$ and of $\omega_{N}$ is meant for it, and $I_{4}$ in the kernels of the carrier is read as it. On those classes left multiplication by $I_{4}$ is minus the right unit on one chirality half and plus it on the other, so a state is gauge-invariant for both readings exactly when its symbol commutes with the chirality $\Gamma$, that is, does not correlate the two halves (" + REF + r"(v)); at $m_{0} = 0$ either unit may be chosen as the carrier's, for $m_{0} > 0$ only the right unit. The null vacuum is the same state for both (its (iv))."
body=rep(body,a,b,None)
finish(dst,fm,body,note,k,None,full="Audit of op.massive-dirac-unit-audit (Leon's decision of 4 December 2026). Kind (a), found in review: clause (iv) fed the carrier of unit I_4 with restrictions of states of a Dirac field of any mass and called them gauge-invariant when the state is. Restated with right multiplication by I sigma_3 (not a restriction to m_0 = 0): clause (iv) now says that the carrier's unit is the restriction of the field's right unit and that gauge invariance is meant for it, in the wording of the restated synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge. The stored conclusion ((H_E), the null vacuum on the horizon, KMS at 8 pi M on the exterior half) survives unchanged: the clauses use only a unit of square -1 commuting with the translations, the boost and the operators on K, and the null vacuum of a generator is the same state for both units (" + NEW + ", clauses (iv), (v)). No number or verdict changes; check.py gains one premise() call for the new pin.")
add_premise(dst,'check_dilations_are_unitary_move_profiles_into_the_edge_and_fix_the_null_vacuum')

# ---- the six one-sentence restatements (kind (c) before review, (a) by the run's criterion)
SENT=r"\emph{The unit and gauge invariance.} A gauge-invariant state is one invariant under the charge phase $\psi \mapsto \psi e^{I\sigma_{3}\theta}$, right multiplication by the unit that commutes with the massive Dirac operator ($I\sigma_{3} = \gamma_{2}\gamma_{1}$; on bispinor values it is the right unit $x \mapsto xI_{4}$); numbers are written in $\mathrm{span}\{1, I_{4}\}$ and act on the even values of the generator field through that unit. At $m_{0} = 0$ left multiplication by $I_{4}$ may be used instead; the null vacuum is the same state for both (" + REF + r"(i), (iii), (iv))."
for i in ['synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car',
          'synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-null-hypersurfaces',
          'synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field',
          'synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole',
          'synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets',
          'synthesis.hadamard-deposit-premise']:
    dst=start(i); e=open(dst+'/entity.md').read()
    fm,body,nv,note,k=header(e,'one sentence defining gauge invariance for the Dirac field of mass m_0 > 0 by the charge phase of right multiplication by I sigma_3 (audit of op.massive-dirac-unit-audit)',
     'the statement quantifies over gauge-invariant quasi-free states of a Dirac field whose mass may be positive and writes its numbers with the field theory unit I_4, without saying for which phase the states are invariant; for m_0 > 0 the phase psi -> psi e^{I_4 theta} does not preserve the solutions',add_use=False)
    a='\n## technical\n'; assert body.count(a)==1
    body=body.replace(a,'\n'+SENT+'\n'+a)
    finish(dst,fm,body,note,k,None,full="Audit of op.massive-dirac-unit-audit (Leon's decision of 4 December 2026). I_4 stands in this entity only on numbers of kernels, logarithms and regularising shifts, or as the right unit on bispinor values; the defect was that gauge invariance was not defined for m_0 > 0. Restated with right multiplication by I sigma_3 (not a restriction to m_0 = 0) by one sentence at the end of the formal statement. The stored conclusion survives unchanged (" + NEW + ", clauses (i), (iii), (iv), cited in text, not pinned). No number, check or verdict changes; check.py is unchanged.")
print('done')
