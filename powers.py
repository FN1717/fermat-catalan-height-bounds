"""Sections 6 and 11.2. Exact signed finite searches, Python 3.9+."""
from math import gcd, isqrt

if not __debug__:
    raise SystemExit("Run without -O so that all checks are active.")

LIMIT = 1 << 99
MODULI = [16, 27, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
          43, 47, 53, 59, 61, 67, 71, 73, 79, 83]

def powers(start):
    values = set()
    for n in range(start, 99):
        u = 2
        while True:
            value = u**n
            if value >= LIMIT:
                break
            values.add(value)
            u += 1
    return values

def squares(a, b):
    for x in (a+b, a-b, b-a):
        if 0 < x < LIMIT and gcd(a,b) == 1 and isqrt(x)**2 == x:
            raise RuntimeError(f"Unexpected square: {a} {b} {x}")

def factored_case():
    # Section 11.2, n odd, either factor is allowed to have base 1.
    # At n >= 101 even the second term with base 1 is >= LIMIT.
    count = 0
    for n in range(7,101,2):
        u = 1
        while u**n < LIMIT:
            a = u**n
            v = 1
            while (b := v**n << (n-2)) < LIMIT:
                if gcd(u,v) == 1:
                    squares(a, b)
                    count += 1
                v += 1
            u += 2
    print("Section 11.2, odd exponent branch: pairs", count, "hits 0")

def mask_rows(bases, m, sign_a, sign_b):
    # Bit i denotes the term bases[i]. An eliminated bit fails a
    # necessary test for coprimality or for a square residue.
    residues = {x*x % m for x in range(m)}
    classes = [0]*m
    for i, value in enumerate(bases):
        classes[value % m] |= 1 << i
    return [sum(classes[y] for y in range(m)
                if (sign_a*x + sign_b*y) % m in residues and gcd(x,y,m) == 1)
            for x in range(m)]

def main():
    factored_case()
    a_set = powers(5)
    b_list = sorted(powers(7))
    assert len(a_set) == 1031723 and len(b_list) == 27621
    print("Section 6, ordered pairs",len(a_set)*len(b_list),flush=True)
    for sa,sb in [(1,1),(1,-1),(-1,1)]:
        tables = [(m,mask_rows(b_list, m, sa, sb)) for m in MODULI]
        count = 0
        screened = 0
        for a in a_set:
            bits = tables[0][1][a % 16]
            for j in range(1,len(tables)):
                if not bits:
                    break
                m, rows = tables[j]
                bits &= rows[a % m]
            while bits:
                low = bits & -bits
                bits ^= low
                b = b_list[low.bit_length()-1]
                x = sa*a+sb*b
                screened += 1
                if 0 < x < LIMIT:
                    count += 1
                    if gcd(a,b) == 1 and isqrt(x)**2 == x:
                        raise RuntimeError(f"Unexpected square: {sa*a} {sb*b} {x}")
        print("Signs",sa,sb,"screened",screened,"in range",count,"hits 0",flush=True)

if __name__ == "__main__":
    main()
