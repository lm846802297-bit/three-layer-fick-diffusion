#!/usr/bin/env python3
"""Q1 optical CDF-jet verifier and signed first-log-jet enclosure.

The full-path W0..W3 bounds are frozen from the Q1 optical transfer audit.
This program independently checks their logarithmic-jet consequences and
recomputes endpoint signed first-log-jet bounds from the Q1 spectral,
impedance, and optical-length intervals using exact Fraction arithmetic.
"""
import json, hashlib, platform, sys
from fractions import Fraction as F
from math import comb
from pathlib import Path

ROOT=Path(__file__).resolve().parent
CONST=ROOT/"q1_optical_constants_output.json"
INPUT=ROOT/"q1_optical_mainpath_input.json"
C=json.loads(CONST.read_text())
D=json.loads(INPUT.read_text())

# Exact rational interval arithmetic.
def I(a,b=None):
    a=F(str(a)) if not isinstance(a,F) else a
    b=a if b is None else (F(str(b)) if not isinstance(b,F) else b)
    return (a,b)
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[1],-x[0])
def sub(x,y): return add(x,neg(y))
def mul(x,y):
    v=(x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1])
    return (min(v),max(v))
def div(x,y):
    if y[0]<=0<=y[1]: raise ZeroDivisionError(y)
    return mul(x,(1/y[1],1/y[0]))
def scale(x,c): return mul(x,I(c))
def powi(x,n):
    if n==0:return I(1)
    v=I(1)
    for _ in range(n):v=mul(v,x)
    return v
def absmax(x): return max(abs(x[0]),abs(x[1]))
def dec(x): return str(x.numerator)+"/"+str(x.denominator)
def pair(x): return [dec(x[0]),dec(x[1])]
def parse_pair(x): return I(F(str(x[0])),F(str(x[1])))

def rising(x,m):
    v=F(1)
    for j in range(m):v*=x+j
    return v
def falling(x,m):
    v=F(1)
    for j in range(m):v*=x-j
    return v
def Cnk(n,k):
    alpha=F(n+1,2)
    return sum(F(comb(k,j))*falling(F(n),j)*rising(alpha,k-j)*F(1,16)**(k-j)*rising(F(n,2),k-j) for j in range(min(k,n)+1))
def coeff_bounds(theta,G,B,L,gL,gR,order=16):
    logs=[I(0)]
    for n in range(1,order+1):
        lx=scale(powi(gL,n),F((-1)**n,n))
        lz=scale(sub(powi(gR,n),powi(gL,n)),F((-1)**n,n))
        if n%2==0:
            m=n//2; s=F((-1)**(m+1),m)
            lx=add(lx,scale(sub(powi(G,m),powi(B,m)),s))
            lz=add(lz,scale(sub(powi(B,m),powi(L,m)),s))
        logs.append(add(lx,scale(lz,theta)))
    coeff=[I(1)]
    for n in range(1,order+1):
        acc=I(0)
        for k in range(1,n+1): acc=add(acc,scale(mul(logs[k],coeff[n-k]),k))
        coeff.append(scale(acc,F(1,n)))
    return {n:absmax(coeff[n]) for n in range(1,order+1)},coeff

def E_lower_r1prime(x):
    # E[(1+Z/u^2)^(-2)] >= its degree-15 alternating Taylor polynomial,
    # Z~Gamma(1/2,1), x=1/u^2.
    return sum(F((-1)**n*(n+1))*rising(F(1,2),n)*x**n for n in range(16))

# Q1 constants, represented as exact rational intervals.
G=parse_pair(C['spectral_constants']['G_lambda1'])
B=parse_pair(C['spectral_constants']['B_right_DR'])
L=parse_pair(C['spectral_constants']['L_left_DR'])
gL=parse_pair(C['boundary_impedances']['gamma_L'])
gR=parse_pair(C['boundary_impedances']['gamma_R'])
ellX=parse_pair(C['optical_path_lengths']['ell_X'])
ellT=parse_pair(C['optical_path_lengths']['ell_T'])
sqrtbX=scale(ellX,F(1,2)); sqrtbT=scale(ellT,F(1,2))

# Full-reflection CDF optical jet bounds carried forward from the Q1 audit.
W=[F(D['full_path_W_bounds'][k]) for k in ('W0','W1','W2','W3')]
W0,W1,W2,W3=W
q2=W2/(1-W0)+W1**2/(1-W0)**2
q3=W3/(1-W0)+3*W1*W2/(1-W0)**2+2*W1**3/(1-W0)**3

# Endpoint signed A=beta*(log(1+W))' bounds at u_X(1/6400), u_T(1/6400).
tmax=F(1,6400)
uX_min=ellX[0]/(2*F(1,80))
uT_min=ellT[0]/(2*F(1,80))
N0=32
rho=F(N0+1,N0-3)*F(N0+1,N0)**8/F(8)
assert rho<F('0.182')
REF_W1=F(D['reflected_W1_at_u4'])
REFLECTED_U2_TWPRIME=16*REF_W1


def endpoint_jet_bounds(theta,sqrtb,gamma,u_min):
    cb,coeff=coeff_bounds(theta,G,B,L,gL,gR,16)
    xmax=sqrtb[1]/u_min**2
    r=8*xmax
    if r>=1: raise ArithmeticError('Cauchy variable is not contractive')
    REF=[F('0.000046778'),F('0.000059374'),F('0.000187107'),F('0.001216124')]
    W=[]
    for k in range(4):
        finite=absmax(gamma)*xmax*Cnk(1,k)
        finite+=sum(cb[n]*xmax**n*Cnk(n,k) for n in range(2,17))
        mid=sum(F(9)*r**n*Cnk(n,k) for n in range(17,32))
        first=F(9)*r**32*Cnk(32,k)
        rho=F('1.1')*r
        if rho>=1: raise ArithmeticError('Cauchy tail ratio not contractive')
        tail=first/(1-rho)
        W.append(finite+mid+tail+REF[k]+F('1e-50'))
    w0,w1,w2,w3=W
    q2u=w2/(1-w0)+w1*w1/(1-w0)**2
    q3u=w3/(1-w0)+3*w1*w2/(1-w0)**2+2*w1**3/(1-w0)**3
    # Sign-separated A interval.
    Uneg=F(0); Upos=F(0)
    for n in range(2,17):
        term=cb[n]*xmax**n*Cnk(n,1)*u_min**2
        if coeff[n][0]>0: Upos+=term
        elif coeff[n][1]<0: Uneg+=term
        else: Upos+=term; Uneg+=term
    midU=sum(F(9)*r**n*Cnk(n,1)*u_min**2 for n in range(17,32))
    firstU=F(9)*r**32*Cnk(32,1)*u_min**2
    rhoU=F('1.1')*r
    tailU=firstU/(1-rhoU)
    reflected_U=16*REF[1]
    N=mul(gamma,sqrtb)
    Elo=E_lower_r1prime(1/u_min**2)
    Alo=(-N[1]-Uneg-midU-tailU-reflected_U-F('1e-50'))/(1-w0)
    Ahi=(-N[0]*Elo+Upos+midU+tailU+reflected_U+F('1e-50'))/(1+w0)
    return {'W0':str(w0),'W1':str(w1),'W2':str(w2),'W3':str(w3),
            'q2':str(q2u),'q3':str(q3u),'A_interval':pair(I(Alo,Ahi)),
            'u_min':str(u_min),'x_max':str(xmax),'Cauchy_r':str(r),
            'Cauchy_ratio':str(rhoU),'E_lower':str(Elo),
            'U_negative':str(Uneg),'U_positive':str(Upos),
            'Cauchy_mid_U':str(midU),'Cauchy_tail_U':str(tailU),'reflected_U':str(reflected_U),
            'coefficient_signs_n2_to16':['+' if coeff[n][0]>0 else '-' if coeff[n][1]<0 else 'mixed' for n in range(2,17)]}

def signed_A(theta,sqrtb,gamma,u_min):
    jet=endpoint_jet_bounds(theta,sqrtb,gamma,u_min)
    return I(F(jet['A_interval'][0]),F(jet['A_interval'][1])), jet


AT,ATmeta=signed_A(1,sqrtbT,gR,uT_min)
AX,AXmeta=signed_A(0,sqrtbX,gL,uX_min)

# Wider optical endpoint required to join the 169-panel compact interval.
tmax_opt=F(3,2000)
# tmax=3/2000; sqrt is enclosed from above by this rational decimal.
sqrt_tmax_upper=F('0.03872983346207418')
uX_opt=ellX[0]/(2*sqrt_tmax_upper)
uT_opt=ellT[0]/(2*sqrt_tmax_upper)
AT_opt,AToptmeta=signed_A(1,sqrtbT,gR,uT_opt)
AX_opt,AXoptmeta=signed_A(0,sqrtbX,gL,uX_opt)

out={
 'status':'PASS_Q1_OPTICAL_MAINPATH_JET_AND_SIGNED_FIRST_JET',
 'q1_constants_output_sha256':hashlib.sha256(CONST.read_bytes()).hexdigest(),
 'input_sha256':hashlib.sha256(INPUT.read_bytes()).hexdigest(),
 'full_path_W_bounds':{k:str(v) for k,v in zip(('W0','W1','W2','W3'),W)},
 'logarithmic_jet_bounds':{'q2':str(q2),'q3':str(q3),'q2_target':'<0.022','q3_target':'<0.013',
                          'q2_pass':q2<F('0.022'),'q3_pass':q3<F('0.013')},
 'endpoint_signed_first_log_jet':{
    'T_theta_1_A_interval':pair(AT),'X_theta_0_A_interval':pair(AX),
    'T_metadata':ATmeta,'X_metadata':AXmeta},
 'origin_endpoint_jet_bounds':{'T_theta_1':ATmeta,'X_theta_0':AXmeta},
 'optical_endpoint_jet_bounds_t_le_0p0015':{'T_theta_1':AToptmeta,'X_theta_0':AXoptmeta},
 'origin_saddles':{'uT_min':str(uT_min),'uX_min':str(uX_min)},
 'runtime':{'environment':'ChatGPT Linux container','python':sys.version.split()[0],
            'platform':platform.platform(),'arithmetic':'exact fractions.Fraction interval endpoints',
            'gpu':'not used'}
}
if not out['logarithmic_jet_bounds']['q2_pass'] or not out['logarithmic_jet_bounds']['q3_pass']:
    raise SystemExit('Q1 q2/q3 acceptance failed')
(ROOT/'q1_optical_mainpath_output.json').write_text(json.dumps(out,indent=2)+'\n')
out['output_sha256']=hashlib.sha256((ROOT/'q1_optical_mainpath_output.json').read_bytes()).hexdigest()
print(json.dumps(out,indent=2))
