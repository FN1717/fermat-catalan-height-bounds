"""Section 8. Test all signed candidates subject to the stated height and modular inputs."""
import csv
from pathlib import Path
from math import isqrt
from functools import cache


if not __debug__:
    raise SystemExit("Run without -O so that all checks are active.")

labels = ["27a1","54a1","96a1","288a1","864a1","864b1","864c1"]
F = [
    (0, 0, 1,   0,  -7),
    (1,-1, 0,  12,   8),
    (0, 1, 0,  -2,   0),
    (0, 0, 0,   3,   0),
    (0, 0, 0,  -3,   6),
    (0, 0, 0, -24,  48),
    (0, 0, 0,  24, -16)
]

def prime_divisors(n):
    d = 2
    while d*d <= n:
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        yield n

@cache
def primes(n):
    return [p for p in range(5, n+1)
            if all(p % a for a in range(2, isqrt(p)+1))]

@cache
def R(l):
    v = [-1]*l
    for x in range(l):
        v[x*x % l] += 1
    return v

@cache
def trace(f, l):
    a,b,c,d,e = F[f]
    return -sum(R(l)[((a*x+c)**2 +
                 4*(x**3+b*x*x+d*x+e)) % l]
                for x in range(l))

@cache
def alltrace(l):
    T = [set() for _ in range(l)]
    seen = set()
    for a in range(l):
        for b in range(l):
            if (a,b) in seen:
                continue
            D = (a*a+b**3) % l
            if not D:
                continue
            t = -sum(R(l)[(u**3+3*b*u-2*a) % l]
                     for u in range(l))
            for d in range(1,l):
                seen.add((d**3*a % l, d*d*b % l))
                T[d**6*D % l].add(R(l)[d]*t)
    assert len(seen) == l*(l-1)
    return T


# The range is rounded outward. Divisors of 6**64 in this range
# are exactly the positive integers supported on the primes 2 and 3.
survivors = []
for q in primes(107):
    if q < 17:
        continue
    B = 289 if q == 17 else 247
    N = 2**((B+q-1)//q)
    for f in range(7):
        for d in (1,2,3,6):
            candidates = [
                z for z in range(-N,N+1)
                if abs(z) > 1 and pow(6,64,abs(z)) != 0
            ]
            for l in primes(199):
                if l == q:
                    continue
                t = R(l)[d % l]*trace(f,l)
                ok = [(t*t-(l+1)**2) % q == 0]
                ok += [
                    any((v-t) % q == 0
                        for v in alltrace(l)[pow(s,q,l)])
                    for s in range(1,l)
                ]
                candidates = [
                    z for z in candidates if ok[z % l]
                ]
                if not candidates:
                    break

            for z in candidates:
                for ell in prime_divisors(abs(z)):
                    if ell >= 5 and ell != q:
                        t = trace(f, ell)
                        if (t*t-(ell+1)**2) % q:
                            survivors.append((q,z,labels[f],d,ell,t))
                            break
                else:
                    raise RuntimeError(f"Not eliminated: {q}, {z}, {f}, {d}")

with Path(__file__).with_name("survivors.csv").open(encoding="utf8") as fp:
    expected = list(csv.reader(fp))[1:]
assert sorted([list(map(str, row)) for row in survivors]) == sorted(expected)
print("Trace sieve survivors before final test", len(survivors))
print("All listed local trace obstructions verified. Remaining: 0")
