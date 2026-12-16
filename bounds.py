"""Strict interval checks for selected numerical steps in Sections 4, 5, 7 and 9.
All decisions use exact fractions. Local contact estimates are mathematical inputs.
"""
from fractions import Fraction as Q
from functools import lru_cache

if not __debug__:
    raise SystemExit("Run without -O so that all checks are active.")

@lru_cache(None)
def small_log(x):
    assert 1 <= x <= 2
    s = (x-1)/(x+1)
    low = 2*sum(s**j/j for j in range(1,42,2))
    return low, low+2*s**43/(43*(1-s*s))

@lru_cache(None)
def log_bounds(x):
    x = Q(x)
    assert x > 0
    if x < 1:
        low,high = log_bounds(1/x)
        return -high,-low
    k = 0
    while x > 2:
        x /= 2
        k += 1
    return tuple(a+k*b for a,b in zip(small_log(x),small_log(Q(2))))

def lo(x):
    return log_bounds(x)[0]

def hi(x):
    return log_bounds(x)[1]

def atan_series(t, terms):
    return sum((-1)**i*t**(2*i+1)/(2*i+1) for i in range(terms))

# Machin's identity with alternating remainders.
pi_low = 16*atan_series(Q(1,5),12)-4*atan_series(Q(1,239),5)
# H_n - log n - 1/(2n) < gamma, by the trapezoid rule for 1/x.
gamma_low = sum(Q(1,j) for j in range(1,1025))-hi(1024)-Q(1,2048)

def phi_upper(T, sign):
    assert T in (2,3,4)
    t = Q(T)
    base = ((t*hi(t)-(t-1)*lo(t-1))/(t-1) - gamma_low-lo(2*pi_low))/2
    pos, neg = (hi, lo) if sign == 1 else (lo, hi)
    corr = 2*pos(2)-2*(1+1/t)*neg(1+1/t)+2/t*pos(2/t)
    # The only prime powers strictly below T are drawn from {2,3}.
    extra = sum(hi(p)*(Q(1,p)-1/t) for p in (2,3) if p<t)
    return base+(sign*corr/4+extra)/(1-1/t)

for t,sgn,cap in [(4,1,'-.31891'),(3,1,'-.42606'),(3,-1,'-.68768'),(2,1,'-.42944')]:
    assert phi_upper(t,sgn) < Q(cap)
print("Eq. 8: all four upper bounds verified")

def gain(T, c, d, norm4, weight):
    # norm4 = exp(4S). Lower bound for formula (6).
    t,c,d,w = map(Q,(T,c,d,weight))
    assert w > 0 and d <= c
    a = max(Q(1),min(t,d/w))
    b = max(Q(1),min(t,(2*c-d)/w))
    return (w*(lo(a*b/t)-hi(norm4)/4)+d*(1/a-1/b)+2*c*(1/b-1/t))/(2*(1-1/t))

def six(c,d,w0,w1):
    return (gain(4,c,d,'4/3',w0)+gain(4,c,d,12,w1))/2

def four(c,d,w0,w1):
    return (gain(3,c,d,1,w0)+gain(3,c,d,4,w1))/2

G6,G4,GY = map(Q,('.09275','.13194','.05004'))
assert six('2.5','1.5','1.105','.806') > Q('.46376127') > 5*G6
assert four('3.5','2.5','1.936','1.628') > Q('.92366035') > 7*G4
assert six(1,1,'.48','.36') > Q('.23251619') > 2*G6
assert four(1,1,'.57','.48') > Q('.29707290') > 2*G4
assert six('3.5','1.5','1.385','.806') > Q('.48391857') > 7*G6-Q(1,6)
assert gain(3,'2.5','.5',4,'.35') > Q('.14015160')
assert (Q(-1,4)+Q('.14015160')+Q(3,2))/2 == Q('.6950758') > 7*G4-Q(1,4)
assert gain(4,2,1,12,'.537') > Q('.19152326')
assert (Q('.5')+Q('.19152326'))/2 > 5*G6-Q(5,36)
assert gain(4,3,2,'4/3','1.364') > Q('.81901543')
assert gain(4,3,2,12,'1.036') > Q('.38215262')
assert (Q('.81901543')+Q('.38215262'))/8 > 3*GY
assert gain(4,1,1,'4/3','.48') > Q('.30977817')
assert gain(4,1,1,12,'.36') > Q('.15525421')
assert (Q('.30977817')+Q('.15525421'))/8 > GY
assert gain(4,'1.5','.5','4/3','.45') > Q('.22669866')
assert gain(4,'2.5','1.5',12,'.806') > Q('.28728496')
assert (Q('.22669866')+Q('.28728496')+Q('.5'))/8 > 3*GY-Q('.024')
for c,d,e,bound in [('8.5','7.5','0','3.006147'),('9.5','7.5','0','3.165941'),
                    ('7','6','.5','2.945248'),('1','1','0','.362723')]:
    assert gain(2,c,d,'4/3',Q('.65')*Q(c)) + Q(e) > Q(bound)
print("Eq. 6: selected gains and corrected lower bounds verified")

def height(name, cost, slope, cap):
    assert slope>0 and cost < Q(cap)*slope*lo(2)
    print(name, "log2 M <",cap)

# Upper bound for sqrt(0.45) checked by squaring.
root = Q('.670821')
assert root*root > Q('.45') and hi(2+2*root)/4 < Q('.30162')
l2, l3 = hi(2),hi(3)
cost6 = l3/4+l2/2-Q('.31891')+l2/6+5*l3/36-G6*lo('.45')
height("Eq. 15, k=6",cost6,G6-Q(1,12),'98.740')
for r,phi,b,cap in [(Q('.30162'),'-.42606','.55','98.598'),
                   (l2/2,'-.42606','1','91.546'),(l2/2,'-.68768','.55','53.557')]:
    cost = l2/2+r+Q(phi)+l2/4-G4*lo(b)
    height("Eq. 15, k=4",cost,G4-Q(1,8),cap)
height("Eq. 17",l3/2+l2/2-Q('.42944')+Q('.173')*l2,Q('.173')-Q(1,6),'133.568')
cost = l3/4+l2/2+hi(2180)/24-Q('.31891')+Q('.301')*l2+37*l3/72+GY*l2
assert cost < Q('1.430499')
height("Eq. 23, q=17",cost,GY-Q(1,24)-Q(1,816),'288.727')
height("Eq. 23, q>=19",cost,GY-Q(1,24),'246.470')
assert 5**107 > 2**247
# Round BOTH exponents upward. This assumes the chart inequality (25).
assert 4*(Q(2**165,20**40)+Q(2**99,20**24)) < 1
print("Section 9: parameter cut N <= 19 follows from Eq. 25 and the height bound")
