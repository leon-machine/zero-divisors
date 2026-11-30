"""Referee G: run perturbed copies of the entity's check (the entity is not edited)."""
import sys, os, importlib.util, traceback
LAB = '/home/claude/zero-divisors'; S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(LAB, 'lib')); os.chdir(LAB)
import tp_premise; tp_premise.configure(os.path.join(LAB, 'store'))
src = open(os.path.join(S, 'check_copy.py')).read()
P = [
 ("P1 coefficient 1/3 -> 1/4 in the GA bracket", "    third = F(1, 3)\n", "    third = F(1, 4)\n",
  "check_the_sixteen_bracket_is_the_scalar_part_plus_a_third_of_the_bivector_part"),
 ("P2 so(3) family without the number generator", '"so(3) + 1 on three channels": (3, [_so3(), [_one(3)]]),',
  '"so(3) + 1 on three channels": (3, [_so3()]),',
  "check_bracket_is_a_lie_bracket_exactly_when_the_antisymmetrised_tensor_vanishes"),
 ("P3 Killing/Dynkin built with kappa (1/6, 1/3)", "    D = _D(_combo((F(1, 6), Cso), (F(1, 2), CN)), 16)",
  "    D = _D(_combo((F(1, 6), Cso), (F(1, 3), CN)), 16)",
  "check_killing_form_and_dynkin_diagram_of_the_algebra_of_dimension_seventy_eight"),
 ("P5 so(10) replaced by the number-conserving su(5) with one projector", "sols, kinds = _family_solutions([_allbil(range(NM))], [list(range(16))])",
  "sols, kinds = _family_solutions([_slm((0, 1, 2, 3, 4))], [list(range(16))])",
  "check_stored_subalgebras_of_the_chain_only_so10_with_the_number_generator_removes_the_remainder"),
 ("P4 Pati-Salam su(2)_R dropped (su(4)+su(2)_L only)", "_family_solutions([su4, suL, suR], ps_classes)",
  "_family_solutions([su4, suL], ps_classes)",
  "check_stored_subalgebras_of_the_chain_only_so10_with_the_number_generator_removes_the_remainder"),
]
for name, old, new, fn in P:
    assert src.count(old) == 1, (name, src.count(old))
    path = os.path.join(S, '_pert.py'); open(path, 'w').write(src.replace(old, new))
    spec = importlib.util.spec_from_file_location('_pert', path); m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(os.path.join(LAB, 'store/claims/x')))
    try:
        spec.loader.exec_module(m); r = getattr(m, fn)()
        print(f"{name}: PASSED (not caught) -> {r}")
    except AssertionError as e:
        tb = traceback.extract_tb(e.__traceback__)[-1]
        print(f"{name}: caught (AssertionError at line {tb.lineno}: {tb.line})")
    except Exception as e:
        print(f"{name}: error {type(e).__name__}: {e}")
