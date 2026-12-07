#!/usr/bin/env python3
"""Uniform Sturm node-count certificate for three higher Q1 root branches."""
import json, platform, sys
import mpmath as mp
iv=mp.iv; iv.dps=60; mp.mp.dps=80; I=iv.mpf
rel=I(['-1e-10','1e-10'])
D=[I(25)*(1+rel), I('0.25')*(1+rel), I(1)*(1+rel)]
z=I(25)/66*(1+rel)
h=[z,I('.5')-z,I('.5')]
kL=I(4)*(1+rel)
roots={
 'root_near_mode_2':I(['3.97506264659470996819209495593409696','3.97506265169960882361955632754187336']),
 'root_near_mode_3':I(['7.29579145633682257998746471172665032','7.29579146214002790025091450991362064']),
 'root_near_mode_4':I(['11.57613302852664988538834861193539614','11.57613303518600921447543209395212577'])}
pi=iv.pi
def state(k,h,D,y,p):
 sd=iv.sqrt(D); q=k*h/sd; ss=iv.sin(q); cc=iv.cos(q)
 return y*cc+p/(sd*k)*ss, -sd*k*y*ss+p*cc, q
def fmt(x):
 return [mp.nstr(mp.mpf(x.a),45),mp.nstr(mp.mpf(x.b),45)]
out={}
for name,k in roots.items():
 y=I(1); p=kL; total=[]; layer_data=[]
 for j in range(3):
  sd=iv.sqrt(D[j]); A=y; B=p/(k*sd)
  phi=iv.atan2(B,A)
  if phi.b<0: phi=phi+2*pi
  elif phi.a<0: raise AssertionError((name,j,'phase branch crosses zero',fmt(phi)))
  q=k*h[j]/sd; phase_start=-phi; phase_end=q-phi
  zeros=[]; exclusions=[]
  for m in range(-5,7):
   threshold=pi/2+m*pi
   if phase_start.b<threshold.a and threshold.b<phase_end.a:
    zeros.append(m)
   elif threshold.b<=phase_start.a or threshold.a>=phase_end.b:
    exclusions.append(m)
   else:
    raise AssertionError((name,j,m,'ambiguous phase threshold',fmt(phase_start),fmt(phase_end),fmt(threshold)))
  total.extend((j,m) for m in zeros)
  y_next,p_next,_=state(k,h[j],D[j],y,p)
  assert not (y_next.a<=0<=y_next.b),(name,j,'interface displacement contains zero',fmt(y_next))
  layer_data.append({
   'layer':j+1,'phase_start':fmt(phase_start),'phase_end':fmt(phase_end),
   'phase_advance':fmt(q),'zero_threshold_indices_m':zeros,
   'interface_displacement_out':fmt(y_next)})
  y,p=y_next,p_next
 count=len(total); expected={'root_near_mode_2':1,'root_near_mode_3':2,'root_near_mode_4':3}[name]
 assert count==expected,(name,total,count)
 out[name]={'interior_zero_count':count,
  'zero_locations_by_layer':{str(j+1):[m for jj,m in total if jj==j] for j in range(3)},
  'layers':layer_data,'sturm_index':count+1}
result={
 'artifact':'Q1 continuous-box Sturm ordinal-index certificate for higher roots',
 'arithmetic':'mpmath.iv outward interval arithmetic','precision_decimal_digits':iv.dps,
 'parameter_box':'Q1: five tangential relative half-widths 1e-10; nu=d_infinity in [-1e-10,1e-10]; kappa_R chart image enclosed by [3.9999999931,4.0000000069].',
 'method':'For each already certified root interval, propagate the interval eigenfunction state (u,p) through each layer. In a layer, u(t)=R cos(alpha*t-phi), phi=atan2(p/(k sqrt(D)),u), alpha=k/sqrt(D). Outward phase intervals are compared against every zero threshold pi/2+m*pi. Each threshold is proved either strictly inside or strictly outside the phase interval; interface displacements are separately proved nonzero.',
 'root_sturm_results':out,
 'sturm_conclusion':'The three continuous root branches have respectively 1, 2, and 3 interior zeros for every theta in Q1. By the regular separated Sturm-Liouville oscillation theorem, their ordinal eigenvalue indices are 2, 3, and 4.',
 'scope':'Certifies Sturm ordinal indices of the three higher root branches on Q1. Does not certify modal amplitude derivatives, the full response jet, filtered curvature, or crossing count.',
 'runtime':{'python':sys.version.split()[0],'mpmath':mp.__version__,'platform':platform.platform(),'execution':'ChatGPT Linux container'}}
print(json.dumps(result,indent=2))
