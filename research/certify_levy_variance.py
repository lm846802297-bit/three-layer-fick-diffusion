"""Integrate upper/lower Robin phase counts on energy cells; no spectral root search."""
from fractions import Fraction

from flint import arb,ctx,fmpq

ctx.prec=96
def num(x):
    return arb(fmpq(x.numerator,x.denominator))

PI=arb.pi()
C=arb("15.80112306464483283", "0.00000000000000001")
A=2/(11*PI)
R0,R1=Fraction(1,1000000),Fraction(14,1000)
STEP=32
LIMIT=24

def small():
    # |m(u)-A sqrt(u)| <= 5 by D/N bracketing at the left interface.
    eps=5*num(R0).sqrt()/(A*PI.sqrt()/2)
    lower_mean=(arb(3)/2-eps)/(1+eps)
    lower_var=(arb(3)/2-eps-eps/(4*(1-eps)))/(1+eps)
    assert lower_mean>num(Fraction("1.2779")) and lower_var>num(Fraction("1.2533"))
    print("Weyl range 0<r<=1e-6: lower mean and variance",lower_mean,lower_var)

def endpoints(r):
    result=[]
    for i in range(LIMIT*STEP+1):
        k=(C+arb(i)/(STEP*r)).sqrt()
        phase=k*5/66-(arb(4)/(5*k)).atan()
        sn,cs=phase.sin(),phase.cos()
        jump=(9*sn*cs/(cs**2+10*sn**2)).atan()
        left=(phase+jump+k*8/33)/PI+arb(1)/2
        right=(k/2-(4/k).atan())/PI+arb(1)/2
        def counts(q):
            return [max(0,int(end.floor().unique_fmpz())-1) for end in (q.lower(),q.upper())]
        result.append((*counts(right),*counts(left)))
    return result

def finite():
    # M0,M1,M2 of a constant unit density times exp(-v) in each scaled cell.
    primitives=[]
    for i in range(LIMIT*STEP+1):
        v=arb(i)/STEP
        w=(-v).exp()
        primitives.append((w,(1+v)*w,(2+2*v+v*v)*w))
    moments=[tuple(a-b for a,b in zip(x,y)) for x,y in zip(primitives,primitives[1:])]
    count=0
    worst_mean,worst_var=arb(10),arb(10)
    r=R0
    bottom=endpoints(num(r))
    # Powers of two and a 64-way rational subdivision avoid growing denominators.
    block=R0
    while r<R1:
        for i in range(1,65):
            s=min(R1,block*(64+i)/64)
            top=endpoints(num(s))
            m0=m1=m2=upper=arb(0)
            for j,(v0,v1,v2) in enumerate(moments):
                lo=max(0,top[j][0]-bottom[j+1][3])
                hi=max(0,bottom[j+1][1]-top[j][2])
                m0+=lo*v0
                m1+=lo*v1
                m2+=lo*v2
                upper+=hi*v0
            upper+=(-arb(LIMIT)).exp()*(A*(LIMIT+1)/num(r).sqrt()+5)
            assert m0>0
            mean=m1/upper
            variance=(m2-m1*m1/m0)/upper
            assert mean>arb(6)/5 and variance>1,(r,s,mean,variance)
            worst_mean=worst_mean.min(mean.lower())
            worst_var=worst_var.min(variance.lower())
            count+=1
            r,bottom=s,top
            if r==R1:
                break
        block*=2
    print("Phase cells, positive r slabs:",LIMIT*STEP,count)
    assert worst_mean>num(Fraction("1.3135")) and worst_var>num(Fraction("1.1878"))
    print("min lower bounds for r M and r^2 Var:",worst_mean,worst_var)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    small()
    finite()
