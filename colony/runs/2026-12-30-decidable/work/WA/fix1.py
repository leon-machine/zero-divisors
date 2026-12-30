p='proof-main.tex'
s=open(p).read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b,1)
rep(r"In the residues $2$ and $3$ with $m \geq 10$ the invariant of (8) is of no use: for $m$ even the equator has odd dimension $m - 2$ even, where the trace of the top power vanishes identically (cyclic invariance, the first sign rule with $p = q$ odd), and for $m \equiv 3 \pmod 4$ it is a multiple of the trace of $I$, which is zero. The lifting of clause (L) of the cited Theorem on codimension three is of no use either, since for $m \geq 4$ the equator is simply connected and every map of it into the rotations lifts to the rotors.",
    r"In the residues $2$ and $3$ the invariant of (8) decides nothing: for $m$ even the top power $\omega^{m-2}$ has even degree and its trace vanishes identically, $\tr(\omega\,\omega^{2j-1}) = (-1)^{2j-1}\tr(\omega^{2j-1}\omega)$ by the sign rule of (8); and for $m \equiv 3 \pmod 4$ it is a multiple of the trace of $I$, which is zero by (7). That the lifting of clause (L) of the cited Theorem on codimension three, an argument about loops, cannot serve on an equator of dimension two or more is a remark, not a statement proved here.")
rep(r"the product $u\,b_{1}\cdots b_{n}$ is the pseudoscalar $e_{1}\cdots e_{m-1}$ of that space.",
    r"the product $u\,b_{1}\cdots b_{n}$ is the pseudoscalar $e_{1}\cdots e_{m-1}$ of that space (the product of orthonormal vectors is their outer product, the determinant of the frame times $e_{1}\cdots e_{m-1}$).")
rep(r"The exterior derivative of $\omega$ is $d\omega = -\omega\omega$: $(d\omega)(a,b) = \partial_{a}(f^{-1})\,\partial_{b}f - \partial_{b}(f^{-1})\,\partial_{a}f = -\omega(a)\omega(b) + \omega(b)\omega(a)$, the second derivatives cancelling.",
    r"The exterior derivative of $\omega$ is $d\omega = -\omega\omega$: for coordinate directions $a, b$ of a chart, $(d\omega)(a,b) = \partial_{a}(f^{-1})\,\partial_{b}f - \partial_{b}(f^{-1})\,\partial_{a}f = -\omega(a)\omega(b) + \omega(b)\omega(a)$, the second derivatives of $f$ cancelling and $\partial_{a}(f^{-1}) = -f^{-1}(\partial_{a}f)f^{-1}$.")
rep(r"choose $\delta < \tfrac12$ with", r"choose $\delta < \tfrac14$ with")
rep(r"is smooth for $\tfrac34 < |y| < \tfrac32$ (differentiate $\chi$ under the integral)", r"is defined and smooth for $\tfrac34 < |y| < \tfrac32$ (there $\chi(y - y')$ vanishes unless $y'$ is in the shell; differentiate $\chi$ under the integral)")
open(p,'w').write(s)
print("ok")
