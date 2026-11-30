"""Referee E: targeted perturbations of the check of
synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order."""
import importlib.util, os, sys
LAB = "/home/claude/leon-machine/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise, GA
tp_premise.configure(os.path.join(LAB, "store"))
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "check_E2_orig.py")).read()
MUTANTS = [
 ("(DS) stress term of {E,P} doubled",
  "        lf[kk] = lf.get(kk, ZERO) + Q[i]\n    return lf",
  "        lf[kk] = lf.get(kk, ZERO) + 2 * Q[i]\n    return lf",
  ["check_closure_at_the_first_nontrivial_order_has_a_nine_dimensional_solution_space",
   "check_normal_form_one_constant_and_the_response_to_the_whole_stress"]),
 ("(DS) {E,E} = P with the opposite sign",
  'return {("P", k): Q[k] - P[k] for k in SP}', 'return {("P", k): P[k] - Q[k] for k in SP}',
  ["check_closure_at_the_first_nontrivial_order_has_a_nine_dimensional_solution_space",
   "check_two_kinds_of_matter_close_only_with_one_coupling"]),
 ("dictionary h2 = 2 H1H1 instead of 3 H1H1",
  "part(hc[(i, j)], 2).v == 3 * sum(", "part(hc[(i, j)], 2).v == 2 * sum(",
  ["check_forced_potential_is_the_time_time_component_of_the_stored_einstein_map_on_static_fields"]),
 ("W pattern u2 replaced by the distinct contraction h_ij d_k d_k h_ij written with both derivatives split (d_k h_ij d_k h_ji is u1; use d_i h_ij d_j tr h, a duplicate of u4)",
  '("u2", ((H, "ij", "k"), (H, "kj", "i"), None)),', '("u2", ((H, "ij", "i"), (H, None, "j"), None)),',
  ["check_closure_at_the_first_nontrivial_order_has_a_nine_dimensional_solution_space"]),
 ("second kind: response enters with the opposite sign",
  "lf_scal(-r, lf_response(a))", "lf_scal(r, lf_response(a))",
  ["check_two_kinds_of_matter_close_only_with_one_coupling"]),
 ("Maxwell: E-B bracket sign flipped",
  "return tuple(curl(b)) + tuple(-c for c in curl(e))", "return tuple(curl(b)) + tuple(c for c in curl(e))",
  ["check_maxwell_densities_obey_the_equal_time_relations_on_source_free_fields"]),
]
only = sys.argv[1:]
for i, (label, old, new, fns) in enumerate(MUTANTS):
    if only and str(i) not in only:
        continue
    assert src.count(old) == 1, (label, src.count(old))
    path = os.path.join(HERE, f"_m2_{i}.py")
    open(path, "w").write(src.replace(old, new))
    spec = importlib.util.spec_from_file_location(f"m2_{i}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    res = []
    for fn in fns:
        n = len(GA.FAILURES)
        try:
            r = getattr(mod, fn)()
            res.append((r is False) or len(GA.FAILURES) > n)
        except Exception as e:
            res.append(True)
    print(f"[{i}] {label}: {'KILLED' if any(res) else 'SURVIVED'} {res}")
    os.remove(path)
