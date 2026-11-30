"""Referee E: targeted perturbations of the check of
synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models.
Each mutant is a copy of check.py with one textual change; we run only the function it targets."""
import importlib.util, os, sys
LAB = "/home/claude/leon-machine/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise, GA
tp_premise.configure(os.path.join(LAB, "store"))
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "check_E1_orig.py")).read()

MUTANTS = [
 ("rotor 1 + kv/3 instead of 1 + kv/2",
  'return add(GA.sc(1), scal(F(1, 2), mul(vec(k), vec(v), S)))',
  'return add(GA.sc(1), scal(F(1, 3), mul(vec(k), vec(v), S)))',
  "check_null_rotors_move_the_two_free_directions_by_displacements"),
 ("displacement vector without the k term",
  'return [ev[i] + F(1, 2) * mdot(v, ev) * k[i] for i in range(D)]',
  'return [ev[i] for i in range(D)]',
  "check_null_rotors_move_the_two_free_directions_by_displacements"),
 ("conserved-up-to-identity source made non-conserved (k-part w gets an m1 component off k-perp)",
  'Jc = madd(madd(madd(outer(m1, m2), dyad(m1), 2), outer(k, w)), idmat(), 7)',
  'Jc = madd(madd(madd(outer(m1, m2), dyad(m1), 2), outer(k, w)), dyad([m1[i] + k[i] for i in range(D)]), 7)',
  "check_coupling_of_the_mode_is_covariant_only_for_a_source_conserved_up_to_the_identity"),
 ("reaction with momentum not conserved (sign of last body flipped)",
  'SIGNS = [1, 1, -1, -1]', 'SIGNS = [1, 1, -1, 1]',
  "check_soft_factor_is_covariant_for_one_coupling_or_none"),
 ("model A: admixture 1/4 tr T instead of 1/3 tr T",
  'return mscal(trace(T) / 3, madd(idmat(), dyad(p), -1 / Q(p)))',
  'return mscal(trace(T) / 4, madd(idmat(), dyad(p), -1 / Q(p)))',
  "check_scalar_admixture_keeps_the_cone_and_changes_the_static_coupling"),
 ("model C: mu (Q id - p p) replaced by mu (Q id - 2 p p)",
  'return G, madd(G, madd(mscal(Q(p), idmat()), dyad(p), -1), MU * sc), sc',
  'return G, madd(G, madd(mscal(Q(p), idmat()), dyad(p), -2), MU * sc), sc',
  "check_fourth_order_term_adds_a_massive_mode_and_leaves_the_null_kernel"),
 ("model D: commutator R1R2 - R2R1 in place of the anticommutator",
  'return theta_from(lambda B: add(riem(e1, k1, riem(e2, k2, B)), riem(e2, k2, riem(e1, k1, B))), p), p',
  'return theta_from(lambda B: sub(riem(e1, k1, riem(e2, k2, B)), riem(e2, k2, riem(e1, k1, B))), p), p',
  "check_self_source_quadratic_in_the_curvature_is_conserved_and_not_a_reparametrisation"),
 ("model D: one field (s Delta_{u1}[u2]) dropped from the list of 21",
  '    out += [mscal(s, outer(u1, u2))]\n    return out',
  '    return out',
  "check_self_source_quadratic_in_the_curvature_is_conserved_and_not_a_reparametrisation"),
 ("model B: second dust falls in 2x field instead of c x field",
  'TB2c = falling_dust(rhoB, phi, c, wB, t, y * F(1, 2))',
  'TB2c = falling_dust(rhoB, phi, F(2), wB, t, y * F(1, 2))',
  "check_two_dusts_with_unequal_couplings_close_in_the_field_and_fail_under_one_generator"),
]
only = sys.argv[1:] 
for i, (label, old, new, fn) in enumerate(MUTANTS):
    if only and str(i) not in only:
        continue
    assert src.count(old) == 1, label
    path = os.path.join(HERE, f"_mut{i}.py")
    open(path, "w").write(src.replace(old, new))
    spec = importlib.util.spec_from_file_location(f"mut{i}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    n = len(GA.FAILURES)
    try:
        r = getattr(mod, fn)()
        killed = (r is False) or len(GA.FAILURES) > n
        note = ""
    except Exception as e:
        killed, note = True, f" (raised {type(e).__name__})"
    print(f"[{i}] {label}: {'KILLED' if killed else 'SURVIVED'}{note}")
    os.remove(path)
