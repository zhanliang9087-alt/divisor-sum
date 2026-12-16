import os
from math import gcd, isqrt

T = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
     61, 67, 71, 73, 79, 83, 89, 97)


def P(n):
    for p in T[:12]:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in T[:12]:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def R(n):
    if n % 2 == 0:
        return 2
    for c in range(1, 999):
        y = 2
        r = q = g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                z = y
                for _ in range(min(64,r-k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k+=64
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                z = (z * z + c) % n
                g = gcd(x - z, n)
        if g < n:
            return g


def F(n, out, m=1):
    if n == 1:
        return
    r = isqrt(n)
    if r * r == n:
        F(r, out, 2 * m)
        return
    if P(n):
        out[n] = out.get(n, 0) + m
        return
    p = R(n)
    F(p, out, m)
    F(n // p, out, m)


def S(x):
    out = {}
    for p in T:
        if p * p > x:
            break
        while x % p == 0:
            out[p] = out.get(p, 0) + 1
            x //= p
    F(x, out)
    s = 1
    for p, e in out.items():
        s *= (p ** (e + 1) - 1) // (p - 1)
    return s


inp = os.getenv("MAKEFUN_INPUT_DIR", "/input")
name = os.listdir(inp)[0]
nums = open(inp + "/" + name).read().split()
cache = {}
lines = []
for t in nums[1:]:
    x = int(t)
    lines.append(str(cache.get(x) or cache.setdefault(x, S(x))))
outp = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
open(outp + "/" + name[:-3] + ".out", "w").write("\n".join(lines) + "\n")
