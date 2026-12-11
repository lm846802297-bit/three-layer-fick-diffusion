#!/usr/bin/env python3
import json
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
import mpmath as mp
import platform, sys
iv=mp.iv; iv.dps=60; mp.mp.dps=80; I=iv.mpf
rel=I(['-1e-10','1e-10'])
D1=I(25)*(1+rel); D2=I('0.25')*(1+rel); D3=I(1)*(1+rel)
z=I(25)/66*(1+rel); h1,h2,h3=z,I('0.5')-z,I('0.5')
kL=I(4)*(1+rel); kR=I(['3.9999999931','4.0000000069'])
k=I(['2.41899445129658275229454493034450905198','2.41899445478397044051130109602799331340'])
def outdec(x,r,places=38):
 with localcontext() as ctx:
  ctx.prec=90; q=Decimal(1).scaleb(-places)
  return format(Decimal(str(mp.mpf(x))).quantize(q,rounding=r),'f')
def mm(A,B): return [[sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)] for i in range(2)]
def madd(A,B): return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]
def mneg(A): return [[-A[i][j] for j in range(2)] for i in range(2)]
def mat_and_derivatives(k,h,D):
 sd=iv.sqrt(D); q=k*h/sd; s,c=iv.sin(q),iv.cos(q)
 T=[[c,s/(sd*k)],[-sd*k*s,c]]
 Tk=[[-s*h/sd,(c*h/sd*k-s)/(sd*k*k)],[-sd*(s+k*c*h/sd),-s*h/sd]]
 Th=[[-s*k/sd,c/D],[-k*k*c,-s*k/sd]]
 # d(cosh-like cos(q))/dD is +q*sin(q)/(2D), since q_D=-q/(2D).
 TD=[[s*q/(2*D),-(s+q*c)/(2*D*sd*k)],[-k*(s-q*c)/(2*sd),s*q/(2*D)]]
 return T,Tk,Th,TD
T1,K1,H1,E1=mat_and_derivatives(k,h1,D1); T2,K2,H2,E2=mat_and_derivatives(k,h2,D2); T3,K3,H3,E3=mat_and_derivatives(k,h3,D3)
A=mm(T2,T1); Ak=madd(mm(K2,T1),mm(T2,K1)); M=mm(T3,A); Mk=madd(mm(K3,A),mm(T3,Ak))
vL=[I(1),kL]; rowR=[kR,I(1)]
def matvec(X,v): return [sum(X[i][q]*v[q] for q in range(2)) for i in range(2)]
def rowmat(r,X): return [sum(r[q]*X[q][j] for q in range(2)) for j in range(2)]
Mv=matvec(M,vL); Mkv=matvec(Mk,vL); F=rowR[0]*Mv[0]+Mv[1]; Fk=rowR[0]*Mkv[0]+Mkv[1]
Md1=mm(T3,mm(T2,E1)); Md2=mm(T3,mm(E2,T1)); Md3=mm(E3,A); Mz=mm(T3,madd(mneg(mm(H2,T1)),mm(T2,H1)))
Ftheta={}
for name,Mp in [('D1',Md1),('D2',Md2),('D3',Md3),('z',Mz)]:
 v=matvec(Mp,vL); Ftheta[name]=rowR[0]*v[0]+v[1]
Ftheta['kappa_L']=rowmat(rowR,M)[1]; Ftheta['kappa_R']=Mv[0]
dl={name:-2*k*fp/Fk for name,fp in Ftheta.items()}
assert Fk.b<0 and all(v.a>0 for v in dl.values())
def state(k,h,D,y,p):
 sd=iv.sqrt(D); q=k*h/sd; ss,cc=iv.sin(q),iv.cos(q)
 return y*cc+p/(sd*k)*ss,-sd*k*y*ss+p*cc
def norm_layer(k,h,D,y,p):
 sd=iv.sqrt(D); alpha=k/sd; q=alpha*h; b=p/(sd*k)
 return y*y*(h/2+iv.sin(2*q)/(4*alpha))+b*b*(h/2-iv.sin(2*q)/(4*alpha))+y*b*iv.sin(q)**2/alpha
y1,p1=state(k,h1,D1,I(1),kL); y2,p2=state(k,h2,D2,y1,p1)
N=norm_layer(k,h1,D1,I(1),kL)+norm_layer(k,h2,D2,y1,p1)+norm_layer(k,h3,D3,y2,p2)
J=p1/iv.sqrt(N); dzshape=(1/D2-1/D1)*J**2
inter=[max(dl['z'].a,dzshape.a),min(dl['z'].b,dzshape.b)]
assert inter[0]<=inter[1]
out={'artifact':'Q1 continuous-box first-eigenvalue six-coordinate gradient enclosure','arithmetic':'mpmath.iv outward interval arithmetic','precision_decimal_digits':iv.dps,'F_k_interval':[outdec(Fk.a,ROUND_FLOOR),outdec(Fk.b,ROUND_CEILING)],'F_parameter_intervals':{n:[outdec(v.a,ROUND_FLOOR),outdec(v.b,ROUND_CEILING)] for n,v in Ftheta.items()},'lambda1_gradient_intervals':{n:[outdec(v.a,ROUND_FLOOR),outdec(v.b,ROUND_CEILING)] for n,v in dl.items()},'all_six_derivatives_strictly_positive':all(v.a>0 for v in dl.values()),'interface_shape_independent_check':{'normalized_flux_interval':[outdec(J.a,ROUND_FLOOR),outdec(J.b,ROUND_CEILING)],'shape_formula_interval':[outdec(dzshape.a,ROUND_FLOOR),outdec(dzshape.b,ROUND_CEILING)],'implicit_transfer_derivative_interval':[outdec(dl['z'].a,ROUND_FLOOR),outdec(dl['z'].b,ROUND_CEILING)],'intersection':[outdec(inter[0],ROUND_FLOOR),outdec(inter[1],ROUND_CEILING)]},'scope':'First-eigenvalue gradient only; no modal-amplitude derivatives or full response jets.','runtime':{'python':sys.version.split()[0],'mpmath':mp.__version__,'platform':platform.platform(),'execution':'ChatGPT Linux container'}}
print(json.dumps(out,indent=2))
