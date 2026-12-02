"""Positive and negative cut measures of the fractional Robin transfer for t >= 0.0231."""
from fractions import Fraction

from flint import arb, ctx, fmpq

ctx.prec = 100

def num(s):
    f = Fraction(s)
    return arb(fmpq(f.numerator, f.denominator))

def interval(a, b):
    return num(a).union(num(b))

T = num(".0231")
C = interval("15.80112306464483282", "15.80112306464483284")
LEFT = interval("14.2330872273", "14.2330872276")
RIGHT = interval("4.57785945620680872", "4.57785945620680874")**2
PI = arb.pi()
W = arb(160)
BRACKETS = {2: ("10.1739", "10.1740"), 3: ("16.1923", "16.1924"),
            4: ("22.3454", "22.3455"), 5: ("28.5527", "28.5528")}

def right_phase(k):
    return k/2-(4/k).atan()

def left_count(k):
    a = 5*k/66-(4/(5*k)).atan()
    sn, cs = a.sin(), a.cos()
    shift = (9*sn*cs/(cs**2+10*sn**2)).atan()
    return ((a+shift+8*k/33)/PI+num(".5")).floor().unique_fmpz()

def pole(j):
    a,b = (num(x) for x in BRACKETS[j])
    target = (j-num(".5"))*PI
    assert right_phase(a)<target<right_phase(b)
    return a.union(b)

K = {j: pole(j) for j in BRACKETS}
RHO = {j: k*k-C for j,k in K.items()}

def lower_residue(j):
    """Bound x |G(rho_j+x)| over 0 <= x <= 10 using sin(dphi) <= dphi."""
    k0 = K[j]
    floor = arb(1000)
    for i in range(10):
        k = (k0*k0+interval(i,i+1)).sqrt()
        a,b = 5*k/66,8*k/33
        yl = a.cos()*b.cos()-10*a.sin()*b.sin()+4/k*(a.sin()*b.cos()/5+2*b.sin()*a.cos())
        slope = num(".5")+4/(k*k0+16)
        bound = (k*k-RIGHT)/(k*k-LEFT)*abs(yl)*(k+k0)/((1+16/k**2).sqrt()*slope)
        floor = floor.min(bound.lower())
    assert left_count(k0)==left_count((k0*k0+10).sqrt())==j-1
    return floor

def negative_cells():
    # |sin(m pi theta)/sin(pi theta)| <= m. Negative mass begins at rho_4.
    cells = []
    for j,side,span in ((4,1,134), (5,-1,186), (5,1,180)):
        if side==1:
            assert (2*PI*j)**2-K[j]**2 < span
        else:
            assert K[j]**2-(2*PI*(j-1))**2 < span
        for a in range(0,span,2):
            b=min(span,a+2)
            v=RHO[j]+side*interval(a,b)
            # The n=4 right subinterval has m<=2 until k=8*pi.
            multiplicity=2 if j==4 else j
            gmax=arb(1800 if j==4 else 610*j)
            weight=multiplicity*(-T*v.lower()).exp()*(1+((v-RHO[2])/W)**2).upper()
            cells.append((a,b,gmax,weight))
    return cells

def far_tail():
    # Cell 2*pi*(j-1) <= k <= 2*pi*j. Each pole has two sides.
    def bound(j):
        return 1220*j*j*(1+arb(j)**4/16)*(-T*((2*PI*(j-1))**2-C)).exp()
    ratio=(arb(7)/6)**6*(-T*4*PI**2*11).exp()
    assert ratio<1
    return bound(6)/(1-ratio)

def certify():
    g2,g3=lower_residue(2),lower_residue(3)
    assert g2>140 and g3>360
    neg=negative_cells()
    far=far_tail()
    assert far<num(".001")
    w1=(arb(10)/W).upper()
    w2=((RHO[3]+10-RHO[2])/W).upper()
    sep=((RHO[3]-RHO[2]-10)/W).lower()
    least=arb(10)
    for i in range(256):
        th=interval(Fraction(i,256),Fraction(i+1,256))
        v=1-th
        mass1=10*(g2/10)**th*(-T*(RHO[2]+10)).exp()
        mass2=10*(g3/10)**th*(-T*(RHO[3]+10)).exp()
        pos=mass1*mass2*sep**2/(mass1*(1+w1*w1)+mass2*(1+w2*w2))
        upper=far
        for a,b,g,weight in neg:
            # On the first cell use the exact integrable pole mass even at theta=1.
            if a==0:
                upper+=weight*(g/b)**th*b
            else:
                upper+=weight*(b-a)*v*(g/a)**th
        margin=pos.lower()-upper.upper()
        assert margin>num(".00863"),(i,pos,upper,far)
        least=least.min(margin.lower())
    print("PASS t>=0.0231, 256 theta intervals; lower residue factors",g2,g3)
    print("High-mode trace bound",far,"uniform positive matrix margin",least)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    certify()
