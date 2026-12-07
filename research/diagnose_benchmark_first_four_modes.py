#!/usr/bin/env python3
"""Benchmark multi-mode capture coefficients from the layered transfer matrix."""
import mpmath as mp
import platform, sys
mp.mp.dps=60
D1=mp.mpf(25); D2=mp.mpf(1)/4; D3=mp.mpf(1); z=mp.mpf(25)/66
kL=kR=mp.mpf(4)
def T(k,h,D):
 q=k*h/mp.sqrt(D); c=mp.cos(q); s=mp.sin(q)
 return ((c,s/(mp.sqrt(D)*k)),(-mp.sqrt(D)*k*s,c))
def mm(A,B):
 return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def mv(A,v):
 return tuple(sum(A[i][r]*v[r] for r in range(2)) for i in range(2))
def state(k):
 T1=T(k,z,D1); T2=T(k,mp.mpf('.5')-z,D2); T3=T(k,mp.mpf('.5'),D3)
 v0=(mp.mpf(1),kL); v1=mv(T1,v0); v2=mv(T2,v1); v3=mv(T3,v2)
 return T1,T2,T3,v0,v1,v2,v3
def F(k):
 v3=state(k)[-1]
 return v3[1]+kR*v3[0]
def norm_layer(k,h,D,y,p):
 a=k/mp.sqrt(D); q=a*h; b=p/(mp.sqrt(D)*k)
 return y*y*(h/2+mp.sin(2*q)/(4*a))+b*b*(h/2-mp.sin(2*q)/(4*a))+y*b*mp.sin(q)**2/a
def mode(k):
 T1,T2,T3,v0,v1,v2,v3=state(k)
 N=(norm_layer(k,z,D1,*v0)+norm_layer(k,mp.mpf('.5')-z,D2,*v1)
    +norm_layer(k,mp.mpf('.5'),D3,*v2))
 lam=k*k; u0=v2[0]; u1=v3[0]
 cL=kL*u0/(N*lam); cR=kR*u1*u0/(N*lam)
 return {'k':mp.nstr(k,45),'lambda':mp.nstr(lam,45),'norm_squared':mp.nstr(N,40),
         'u_at_release':mp.nstr(u0,40),'u_at_right_wall':mp.nstr(u1,40),
         'c_L':mp.nstr(cL,40),'c_R':mp.nstr(cR,40)}
roots=[]
lastk=mp.mpf('0.01'); last=F(lastk); step=mp.mpf('0.001')
for i in range(1,50000):
    kk=mp.mpf(i)*step
    val=F(kk)
    if val*last < 0:
        rr=mp.findroot(F,(lastk,kk))
        if not roots or abs(rr-roots[-1]) > mp.mpf('1e-30'):
            roots.append(rr)
    lastk,last=kk,val
roots=sorted(roots)
out={'artifact':'Benchmark first four capture modes','precision_decimal_digits':60,
     'parameters':{'D1':'25','D2':'1/4','D3':'1','z':'25/66','kappa_L':'4','kappa_R':'4'},
     'modes':[mode(k) for k in roots[:4]],
     'scope':'Pointwise benchmark spectral diagnostic. No continuous-Q1 interval enclosure, parameter derivative certificate, or infinite spectral-tail bound is claimed.',
     'runtime':{'python':sys.version.split()[0],'mpmath':mp.__version__,'platform':platform.platform()}}
import json
print(json.dumps(out,indent=2))
