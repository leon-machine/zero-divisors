d='/home/claude/zero-divisors/store/claims/synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace/'
s=open(d+'proof-main.tex').read()
a=r"A minimal left ideal of the algebra of $k \times k$ matrices over a division algebra $K$ is the set of matrices with one nonzero column, of real dimension $k\dim_{\R}K$;"
b=r"In the algebra of $k \times k$ matrices over a division algebra $K$ the matrices that vanish outside the first column form a left ideal, minimal because a nonzero column is carried to any other column by a matrix, of real dimension $k\dim_{\R}K$; by the uniqueness just shown every irreducible module has that dimension;"
assert a in s
s=s.replace(a,b)
open(d+'proof-main.tex','w').write(s)
print('ok')
