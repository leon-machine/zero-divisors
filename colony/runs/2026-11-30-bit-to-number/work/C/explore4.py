# Lounesto's count k = q - r_{q-p} (Radon-Hurwitz, r_{i+8} = r_i + 4) against m from the Gauss sum; exact integers
def r(i):
    base = [0, 1, 2, 2, 3, 3, 3, 3]
    return base[i % 8] + 4 * (i // 8)      # floor division handles negative i
def m_pred(p, q):
    n = p + q; d = (p - q) % 8
    return {0: n // 2, 2: n // 2, 4: n // 2 - 1, 6: n // 2 - 1, 1: (n + 1) // 2, 5: (n - 1) // 2, 3: (n - 1) // 2, 7: (n - 1) // 2}[d]
bad = [(p, q) for p in range(0, 17) for q in range(0, 17) if p + q >= 1 and q - r(q - p) != m_pred(p, q)]
print("mismatches with Lounesto's k:", bad)
# E8 theta series from the Hamming code by Construction A: W(theta3(2tau), theta2(2tau)), exact integer series in q
N = 6
def mul(a, b):
    c = [0] * N
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if i + j < N: c[i + j] += x * y
    return c
def pw(a, k):
    out = [1] + [0] * (N - 1)
    for _ in range(k): out = mul(out, a)
    return out
A = [0] * N          # theta3(2tau) = sum q^{k^2}
for k in range(-10, 11):
    if k * k < N: A[k * k] += 1
B = [0] * N          # theta2(2tau) = q^{1/4} sum q^{k^2+k}; B holds the series without q^{1/4}
for k in range(-10, 11):
    if k * k + k < N: B[k * k + k] += 1
x8 = pw(A, 8); x4y4 = mul(pw(A, 4), pw(B, 4)); y8 = pw(B, 8)   # y^4 carries q^1, y^8 carries q^2
theta = [x8[i] + 14 * (x4y4[i - 1] if i >= 1 else 0) + (y8[i - 2] if i >= 2 else 0) for i in range(N)]
sig3 = lambda n: sum(d ** 3 for d in range(1, n + 1) if n % d == 0)
print("theta of Construction A of the length-eight code:", theta, " E_4:", [1] + [240 * sig3(n) for n in range(1, N)])
