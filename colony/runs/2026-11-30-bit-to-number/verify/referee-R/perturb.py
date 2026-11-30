"""Run perturbed copies of the entity's check (the entity is not edited)."""
import sys, re, importlib.util, io, contextlib
sys.path.insert(0, "/home/claude/zero-divisors/lib")
import tp_premise; tp_premise.configure("/home/claude/zero-divisors/store")
src = open("check_copy.py").read()
def run(name, old, new, fn, count=1):
    assert src.count(old) >= 1, (name, old)
    s = src.replace(old, new, count)
    spec = importlib.util.spec_from_loader("pert", loader=None); mod = importlib.util.module_from_spec(spec)
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(s, "pert", "exec"), mod.__dict__)
            res = mod.__dict__[fn]()
    except Exception as ex:
        res = "EXC %s" % type(ex).__name__
    print("%-58s -> %s" % (name, res))
run("baseline atoms", "x", "x", "check_atoms_with_dyadic_coefficients_are_four_twenty_four_and_unbounded_from_five_coordinates", 0)
# P1: wrong adjoint (reverse only, ignore squares): should break the matrix-model check
run("P1 adjoint = reverse (drop the square signs)", "            for i in b:\n                s *= self.sq[i]\n", "", "check_blades_have_integer_matrices_and_matrix_units_have_dyadic_coefficients")
# P2: claim the family is a mixture up to |r|<=5/16: replace 1/4 identity endpoint by 5/16
run("P2 rho_{5/16} claimed a mixture of the two sector atoms", "ok = ok and rho(F(1, 4)) == m2.lin", "ok = ok and rho(F(5, 16)) == m2.lin", "check_stored_family_separates_mixtures_states_and_non_negative_weights")
# P3: swap the sign of B2 in the CHSH combination (A2 B2 with + sign)
run("P3 C built with +A2B2", "(-1, self.prod(a2, b2))", "(1, self.prod(a2, b2))", "check_dyadic_pure_states_have_chsh_value_at_most_two_at_every_dyadic_configuration")
# P4: modes with signature (2,0) per mode (f squares +1): dyadic structure should fail
run("P4 f_k of square +1", "self.sq = tuple([1, -1] * l)", "self.sq = tuple([1, 1] * l)", "check_blades_have_integer_matrices_and_matrix_units_have_dyadic_coefficients")
# P5: three-mode example ray changed in one entry
run("P5 three-mode ray (0,2,-1,-1,0,1,-1,0)->(0,2,-1,-1,0,1,1,0)", "r = (0, 2, -1, -1, 0, 1, -1, 0)", "r = (0, 2, -1, -1, 0, 1, 1, 0)", "check_spectator_mode_gives_dyadic_atoms_with_values_above_two")
# P6: claim the dyadic CHSH maximum is 9/4
run("P6 best == 9/4 at all configurations", "configurations == 2364736 and best == 2", "configurations == 2364736 and best == F(9, 4)", "check_dyadic_pure_states_have_chsh_value_at_most_two_at_every_dyadic_configuration")
for fn in ("check_blades_have_integer_matrices_and_matrix_units_have_dyadic_coefficients", "check_dyadic_pure_states_have_chsh_value_at_most_two_at_every_dyadic_configuration", "check_stored_family_separates_mixtures_states_and_non_negative_weights", "check_spectator_mode_gives_dyadic_atoms_with_values_above_two"):
    run("baseline " + fn[6:40], "x", "x", fn, 0)
