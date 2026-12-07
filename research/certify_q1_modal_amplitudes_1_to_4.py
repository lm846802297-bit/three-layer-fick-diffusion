#!/usr/bin/env python3
"""Continuous Q1 interval enclosures of first-four modal capture amplitudes."""
import json, platform, sys
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
import mpmath as mp
iv=mp.iv; iv.dps=60; mp.mp.dps=80; I=iv.mpf
rel=I(['-1e-10','1e-10'])
D=[I(25)*(1+rel),I('.25')*(1+rel),I(1)*(1+rel)]
z=I(25)/66*(1+rel); h=[z,I('.5')-z,I('.5')]
kL=I(4)*(1+rel); kR=I(['3.9999999931','4.0000000069'])
roots={
 1:I(['2.41899445129658275229454493034450905198','2.41899445478397044051130109602799331340']),
 2:I(['3.97506264659470996819209495593409696','3.97506265169960882361955632754187336']),
 3:I(['7.29579145633682257998746471172665032','7.29579146214002790025091450991362064']),
 4:I(['11.57613302852664988538834861193539614','11.57613303518600921447543209395212577'])}
def state(k,h,D,y,p):
 sd=iv.sqrt(D); q=k*h/sd; ss=iv.sin(q); cc=iv.cos(q)
 return y*cc+p/(sd*k)*ss,-sd*k*y*ss+p*cc
def norm_layer(k,h,D,y,p):
 sd=iv.sqrt(D); alpha=k/sd; q=alpha*h; b=p/(sd*k)
 return y*y*(h/2+iv.sin(2*q)/(4*alpha))+b*b*(h/2-iv.sin(2*q)/(4*alpha))+y*b*iv.sin(q)**2/alpha
def dec(x,r,places=35):
 with localcontext() as ctx:
  ctx.prec=100; q=Decimal(1).scaleb(-places)
  return format(Decimal(str(mp.mpf(x))).quantize(q,rounding=r),'f')
results={}
for n,k in roots.items():
 y0=I(1); p0=kL; Nparts=[]; y,p=y0,p0
 for j in range(3):
  Nparts.append(norm_layer(k,h[j],D[j],y,p))
  y,p=state(k,h[j],D[j],y,p)
 yhalf,phalf=state(k,h[1],D[1],*state(k,h[0],D[0],y0,p0))
 uhalf=yhalf; uright=y; N=sum(Nparts); lam=k*k
 cL=kL*uhalf/(N*lam); cR=kR*uright*uhalf/(N*lam)
 assert N.a>0 and lam.a>0
 results[str(n)]={
  'lambda_interval':[dec(lam.a,ROUND_FLOOR),dec(lam.b,ROUND_CEILING)],
  'u_at_release_interval':[dec(uhalf.a,ROUND_FLOOR),dec(uhalf.b,ROUND_CEILING)],
  'u_at_right_wall_interval':[dec(uright.a,ROUND_FLOOR),dec(uright.b,ROUND_CEILING)],
  'norm_squared_interval':[dec(N.a,ROUND_FLOOR),dec(N.b,ROUND_CEILING)],
  'norm_layer_intervals':[[dec(v.a,ROUND_FLOOR),dec(v.b,ROUND_CEILING)] for v in Nparts],
  'c_L_interval':[dec(cL.a,ROUND_FLOOR),dec(cL.b,ROUND_CEILING)],
  'c_R_interval':[dec(cR.a,ROUND_FLOOR),dec(cR.b,ROUND_CEILING)]}
out={'artifact':'Q1 continuous-box first-four modal capture amplitude intervals',
 'arithmetic':'mpmath.iv outward interval arithmetic','precision_decimal_digits':60,
 'parameter_box':'Q1 physical superset with kappa_R in [3.9999999931,4.0000000069].',
 'modal_definition':'For left-normalized eigenfunction u_n(0)=1, D u_n\\'(0)=kappa_L, N_n=integral u_n^2; c_Ln=kappa_L*u_n(1/2)/(N_n*lambda_n), c_Rn=kappa_R*u_n(1)*u_n(1/2)/(N_n*lambda_n).',
 'modes':results,
 'scope':'Continuous Q1 interval enclosures of modal amplitudes for modes 1-4 only. No modal-amplitude parameter derivatives, infinite spectral tail, full response jet, filtered curvature, or crossing-count certificate.',
 'runtime':{'python':sys.version.split()[0],'mpmath':mp.__version__,'platform':platform.platform(),'execution':'ChatGPT Linux container'}}
print(json.dumps(out,indent=2))
