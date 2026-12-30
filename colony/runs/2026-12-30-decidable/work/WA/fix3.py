d='/home/claude/zero-divisors/store/claims/synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace/'
s=open(d+'proof-main.tex').read()
a=r"(Standard calculus is used here and only here: differentiation under the integral sign and Stokes' theorem for a smooth form on the sphere. The three sign rules are checked on rational matrices.)"
b=r"(Standard calculus is used here and in the smoothing below, and nowhere else: differentiation under the integral sign, and Stokes' theorem for a smooth form on the sphere. In the form needed it says that the integral over the sphere of the surface divergence of a smooth tangent field $b$ vanishes, an $(n-1)$-form being the contraction of the area form with such a field and its exterior derivative the divergence times the area form; and that is the divergence theorem of $\R^{n+1}$ on the shell $1 \leq |y| \leq 2$ for the field $b(y/|y|)$, which is tangent to both boundary spheres and has divergence $|y|^{-1}$ times the surface divergence at $y/|y|$. The three sign rules are checked on rational matrices.)"
assert a in s
s=s.replace(a,b)
open(d+'proof-main.tex','w').write(s)
e=open(d+'entity.md').read()
a=r"The integer $\tr_{M}I/d_{m} = a - b$ of (9) is the integer invariant of a three-sphere of rotations that the result on codimension three asked for at $m = 5$, obtained from a real-valued integral with no integrality argument."
b=a+r" The integral of (8) is the winding number of a map of an odd sphere into a matrix group, which clause (c) of the imported result \claimref{synthesis.imported-chern-weil-and-chern-simons-forms} mentions for gauge transformations without proof; that result is not used, the invariance being proved in (8)."
assert a in e
e=e.replace(a,b)
open(d+'entity.md','w').write(e)
print('ok')
