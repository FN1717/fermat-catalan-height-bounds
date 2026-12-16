"""Verify the ten triples of values. Completeness does not follow from this test."""
from math import gcd
from fractions import Fraction

if not __debug__:
    raise SystemExit("Run without -O so that all checks are active.")

rows = [
    (1,7,2,3,3,2),
    (2,5,7,2,3,4),
    (7,3,13,2,2,9),
    (2,7,17,3,71,2),
    (3,5,11,4,122,2),
    (33,8,1549034,2,15613,3),
    (1414,3,2213459,2,65,7),
    (9262,3,15312283,2,113,7),
    (17,7,76271,3,21063928,2),
    (43,8,96222,3,30042907,2),
]
triples = set()
for x,i,y,j,z,k in rows:
    assert min(i,j,k)>=2 and min(x,y,z)>0
    assert sum(Fraction(1,e) for e in (i,j,k)) < 1
    a,b,c = x**i,y**j,z**k
    assert a+b == c
    assert gcd(a,b) == gcd(a,c) == gcd(b,c) == 1
    triples.add((min(a,b),max(a,b),c))
assert len(triples)==10
assert max(c for a,b,c in triples)==902576261010649
print("Ten distinct primitive hyperbolic triples verified. Maximum: 902576261010649")
