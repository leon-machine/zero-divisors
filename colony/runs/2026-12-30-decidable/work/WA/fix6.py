d='/home/claude/zero-divisors/store/claims/synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace/'
e=open(d+'entity.md').read()
a=r"In particular $w(f) = 0$ if $f$ is joined to a constant through continuous maps with invertible values."
b=a+r" (The proof of (b) uses, as standard calculus that the store does not hold as a result, Stokes' theorem for a smooth form on the sphere, in the form of the divergence theorem of $\R^{n+1}$ on a shell; the approximation of continuous maps by smooth ones is proved in the text.)"
assert a in e
e=e.replace(a,b)
open(d+'entity.md','w').write(e)
print('ok')
