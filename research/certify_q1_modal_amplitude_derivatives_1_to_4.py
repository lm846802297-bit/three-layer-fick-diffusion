#!/usr/bin/env python3
"""Outward interval enclosures for the 48 first-four modal-amplitude derivatives on Q1."""
import json, platform, sys
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
import mpmath as mp
iv=mp.iv; iv.dps=60; mp.mp.dps=80; I=iv.mpf
class Dual:
    """Seven-slot interval dual: six physical coordinates plus independent k slot."""
    def __init__(self,v,g=None): self.v=v; self.g=list(g if g is not None else [I(0) for _ in range(7)])
    def __add__(a,b):
        b=coerce(b); return Dual(a.v+b.v,[x+y for x,y in zip(a.g,b.g)])
    __radd__=__add__
    def __neg__(a): return Dual(-a.v,[-x for x in a.g])
    def __sub__(a,b): return a+-coerce(b)
    def __rsub__(a,b): return coerce(b)+-a
    def __mul__(a,b):
        b=coerce(b); return Dual(a.v*b.v,[x*b.v+a.v*y for x,y in zip(a.g,b.g)])
    __rmul__=__mul__
    def __truediv__(a,b):
        b=coerce(b); return Dual(a.v/b.v,[(x*b.v-a.v*y)/(b.v*b.v) for x,y in zip(a.g,b.g)])
    def __rtruediv__(a,b): return coerce(b)/a
    def __pow__(a,n):
        if n==2: return a*a
        return Dual(a.v**n,[n*a.v**(n-1)*x for x in a.g])
def coerce(x): return x if isinstance(x,Dual) else Dual(I(x))
def dsin(x): return Dual(iv.sin(x.v),[iv.cos(x.v)*q for q in x.g])
def dcos(x): return Dual(iv.cos(x.v),[-iv.sin(x.v)*q for q in x.g])
def dsqrt(x): return Dual(iv.sqrt(x.v),[q/(2*iv.sqrt(x.v)) for q in x.g])
def matvec(A,v): return [sum((A[i][q]*v[q] for q in range(2)),Dual(I(0))) for i in range(2)]
def layer(k,h,d):
    sd=dsqrt(d); q=k*h/sd; s=dsin(q); c=dcos(q)
    return [[c,s/(sd*k)],[-sd*k*s,c]]
def normlayer(k,h,d,y,p):
    sd=dsqrt(d); alpha=k/sd; q=alpha*h; b=p/(sd*k)
    return (y*y*(h/2+dsin(2*q)/(4*alpha))
            +b*b*(h/2-dsin(2*q)/(4*alpha))
            +y*b*dsin(q)**2/alpha)
def outward(x,rounding,places=34):
    with localcontext() as ctx:
        ctx.prec=100; quantum=Decimal(1).scaleb(-places)
        return format(Decimal(str(mp.mpf(x))).quantize(quantum,rounding=rounding),'f')
def interval_pair(x): return [outward(x.a,ROUND_FLOOR),outward(x.b,ROUND_CEILING)]
EPS=I(['-1e-10','1e-10'])
physical=[I(25)*(1+EPS),I('.25')*(1+EPS),I(1)*(1+EPS),I(25)/66*(1+EPS),I(4)*(1+EPS),I(['3.9999999931','4.0000000069'])]
# Parameter dual slots are d/d(D1,D2,D3,z,kappa_L,kappa_R), not logarithmic derivatives.
par=[Dual(v,[I(1) if j==i else I(0) for j in range(6)]+[I(0)]) for i,v in enumerate(physical)]
D1,D2,D3,z,kL,kR=par
h=[z,Dual(I('.5'))-z,Dual(I('.5'))]
root_boxes={
 1:I(['2.41899445129658275229454493034450905198','2.41899445478397044051130109602799331340']),
 2:I(['3.975062646594709968192094955934096961413360814840779616','3.975062651699608823619556327541873357777646693867526009']),
 3:I(['7.295791456336822579987464711726650325898267764463440999','7.295791462140027900250914509913620630380672357261635489']),
 4:I(['11.57613302852664988538834861193539614072950861812306993','11.57613303518600921447543209395212576008827952897555807'])}
def evaluate(kdual):
    mats=[layer(kdual,h[j],[D1,D2,D3][j]) for j in range(3)]
    state=[Dual(I(1)),kL]; states=[state]
    for T in mats:
        state=matvec(T,state); states.append(state)
    F=kR*state[0]+state[1]
    norms=[normlayer(kdual,h[j],[D1,D2,D3][j],states[j][0],states[j][1]) for j in range(3)]
    N=sum(norms,Dual(I(0)))
    uhalf=states[2][0]; uright=states[3][0]; lam=kdual*kdual
    cL=kL*uhalf/(N*lam); cR=kR*uright*uhalf/(N*lam)
    return F,N,uhalf,uright,cL,cR,norms
results={}
for n,krange in root_boxes.items():
    Fpartial,*_=evaluate(Dual(krange))
    Fk=evaluate(Dual(krange,[I(0)]*6+[I(1)]))[0].g[6]
    assert not (Fk.a<=0<=Fk.b), (n,'F_k contains zero',Fk)
    dk=[-q/Fk for q in Fpartial.g[:6]]
    F,N,uh,ur,cL,cR,norms=evaluate(Dual(krange,dk+[I(0)]))
    assert N.v.a>0 and N.v.b>0 and (krange**2).a>0
    assert not (uh.v.a<=0<=uh.v.b) and not (ur.v.a<=0<=ur.v.b)
    results[str(n)]={
      'dc_L':{name:interval_pair(v) for name,v in zip(['D1','D2','D3','z','kappa_L','kappa_R'],cL.g[:6])},
      'dc_R':{name:interval_pair(v) for name,v in zip(['D1','D2','D3','z','kappa_L','kappa_R'],cR.g[:6])}}
out={'artifact':'Q1 continuous-box first-four modal amplitude six-coordinate derivative intervals',
 'arithmetic':'mpmath.iv outward interval arithmetic with seven-slot forward-mode interval dual numbers',
 'precision_decimal_digits':iv.dps,
 'parameter_box':{'D1':'25*(1+/-1e-10)','D2':'0.25*(1+/-1e-10)','D3':'1+/-1e-10','z':'(25/66)*(1+/-1e-10)','kappa_L':'4*(1+/-1e-10)','kappa_R':'[3.9999999931,4.0000000069]'},
 'root_intervals':{str(n):interval_pair(r) for n,r in root_boxes.items()},
 'modal_amplitude_derivatives':results,
 'method':['Use six physical-parameter dual slots and a separate seventh k slot.','Compute F_alpha at fixed k and F_k independently, then k_alpha=-F_alpha/F_k.','Re-evaluate the full transfer state and exact layerwise norm primitives with k carrying all six implicit derivatives.','Form c_L,c_R and their six derivatives by direct quotient differentiation.','The z derivative of the norm includes moving-interface endpoint terms; these cancel because u(z-)=u(z+).'],
 'scope':'Continuous-Q1 interval enclosures for all 48 derivatives of the first-four left/right modal capture coefficients. No higher-mode tail, full response jet, M_(1/3), or crossing-count certificate.',
 'runtime':{'python':sys.version.split()[0],'mpmath':mp.__version__,'platform':platform.platform(),'execution':'ChatGPT Linux container'}}
print(json.dumps(out,indent=2))
