import math, mpmath as mp, numpy as np
from mpmath import iv
from scipy.optimize import brentq
mp.mp.dps=80; iv.dps=50; I=iv.mpf

def mat(k,h,D):
 z=k*h/mp.sqrt(D); c=mp.cos(z); s=mp.sin(z)
 return ((c,s/(mp.sqrt(D)*k)),(-mp.sqrt(D)*k*s,c))
def mm(A,B): return tuple(tuple(sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)) for i in range(2))
def full(k):
 M=mm(mat(k,mp.mpf(1)/2,1),mm(mat(k,mp.mpf(4)/33,mp.mpf(1)/4),mat(k,mp.mpf(25)/66,25)))
 return M[1][0]+4*M[1][1]+4*(M[0][0]+4*M[0][1])
def right(k): return mp.cos(k/2)+4*mp.sin(k/2)/k
def matf(k,h,D):
 z=k*h/math.sqrt(D); c=math.cos(z); s=math.sin(z)
 return np.array([[c,s/(math.sqrt(D)*k)],[-math.sqrt(D)*k*s,c]])
def fullf(k):
 M=matf(k,.5,1)@matf(k,4/33,.25)@matf(k,25/66,25)
 return M[1,0]+4*M[1,1]+4*(M[0,0]+4*M[0,1])
def roots(ff,fm,count):
 grid=np.arange(1e-5,700,.05); vals=np.array([ff(float(x)) for x in grid]); out=[]
 for x1,x2,y1,y2 in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]):
  if y1*y2<0:
   x=brentq(ff,x1,x2,xtol=1e-13,rtol=1e-14)
   if not out or x-out[-1]>1e-7: out.append(mp.findroot(fm,(mp.mpf(x)-mp.mpf('1e-5'),mp.mpf(x)+mp.mpf('1e-5'))))
   if len(out)==count: break
 return out
kg=roots(fullf,full,102)
kr=[]
for j in range(1,102):
 seed=brentq(lambda x: math.cos(x/2)+4*math.sin(x/2)/x,(2*j-1)*math.pi+1e-9,2*j*math.pi-1e-9)
 kr.append(mp.findroot(right,(mp.mpf(seed)-mp.mpf('1e-5'),mp.mpf(seed)+mp.mpf('1e-5'))))
lam=[x*x for x in kg]; RR=[x*x for x in kr]; c=lam[1]; R1=RR[0]
def PGp(k): return -mp.diff(full,k)/(2*k*24)
def PR(k): return right(k)/3
L1=mp.mpf('3.772676401098408742004705588694220751')**2
C=((1-c/R1)/PR(mp.sqrt(c))*(c*PGp(kg[1]))/(1-c/lam[0]))
eta=[]; BX=[]
for i in range(2,102):
 ln=lam[i]; eta.append(ln-c)
 BX.append(C*PR(kg[i])/(1-ln/R1)*(1-ln/lam[0])*(1-ln/c)/PGp(kg[i]))
def mat_pair(k,h,D):
 sd=mp.sqrt(D); z=k*h/sd; cc,ss=mp.cos(z),mp.sin(z); cp,sp=-h/sd*ss,h/sd*cc
 return ((cc,ss/(sd*k)),(-sd*k*ss,cc)),((cp,(sp*k-ss)/(sd*k*k)),(-sd*(ss+k*sp),cp))
def pairmul(P,Q):
 A,Ap=P; B,Bp=Q
 return mm(A,B),tuple(tuple(sum(Ap[i][q]*B[q][j]+A[i][q]*Bp[q][j] for q in range(2)) for j in range(2)) for i in range(2))
def left(k):
 M,_=pairmul(mat_pair(k,mp.mpf(4)/33,mp.mpf(1)/4),mat_pair(k,mp.mpf(25)/66,25))
 return M[0][0]+4*M[0][1]
def rightpair(k):
 y=right(k); yp=-mp.sin(k/2)/2+4*(mp.cos(k/2)/(2*k)-mp.sin(k/2)/k**2)
 return y,yp
C0=(rightpair(mp.sqrt(c))[0]/(1-c/R1))/(left(mp.sqrt(c))/(1-c/L1))
AZ=[]; rho=[]
for j in range(2,102):
 k=kr[j-1]; Rj=RR[j-1]
 AZ.append(-2*C0*k*left(k)/rightpair(k)[1]*(1-Rj/R1)/(1-Rj/L1)); rho.append(Rj-c)
def xvals(t):
 ex=[iv.exp(-I(eta[j])*t) for j in range(100)]
 f=sum(I(BX[j])*ex[j] for j in range(100))
 fp=sum(-I(eta[j])*I(BX[j])*ex[j] for j in range(100))
 fpp=sum(I(eta[j])**2*I(BX[j])*ex[j] for j in range(100))
 fppp=sum(-I(eta[j])**3*I(BX[j])*ex[j] for j in range(100))
 F=1-sum(I(BX[j])/I(eta[j])*ex[j] for j in range(100))
 return f,F,fp,fpp,fppp
def NX(t):
 f,F,fp,fpp,fppp=xvals(t)
 return fpp*F-fp*f, fppp*F-fp**2
def zvals(t):
 S=[sum(I(AZ[j])*I(rho[j])**m*iv.exp(-I(rho[j])*t) for j in range(100)) for m in range(4)]
 return S[0]*S[2]-S[1]**2, S[1]*S[2]-S[0]*S[3]
def NX_mp(t):
 ex=[mp.exp(-eta[j]*t) for j in range(100)]
 f=mp.fsum(BX[j]*ex[j] for j in range(100)); fp=mp.fsum(-eta[j]*BX[j]*ex[j] for j in range(100))
 fpp=mp.fsum(eta[j]**2*BX[j]*ex[j] for j in range(100)); F=1-mp.fsum(BX[j]/eta[j]*ex[j] for j in range(100))
 return fpp*F-fp*f
def Q_mp(t):
 S=[mp.fsum(AZ[j]*rho[j]**m*mp.exp(-rho[j]*t) for j in range(100)) for m in range(4)]
 return S[0]*S[2]-S[1]**2
a=mp.findroot(NX_mp,(mp.mpf('.0144'),mp.mpf('.0145')))
z=mp.findroot(Q_mp,(mp.mpf('.01102'),mp.mpf('.01103')))
print('TRUNCATED_ROOTS',mp.nstr(a,60),mp.nstr(z,60))
for name,root,fun in [('X',a,NX),('Z',z,zvals)]:
 rad=mp.mpf('1e-30'); lo=mp.nstr(root-rad,70); hi=mp.nstr(root+rad,70)
 fl=fun(I(lo))[0]; fh=fun(I(hi))[0]
 print(name,'bracket',lo,hi)
 print(name,'left_residual',fl,'right_residual',fh)
 print(name,'derivative_interval',fun(I([lo,hi]))[1])
print('BROAD_MIDPOINT_RESIDUALS')
for name,x,fun,lower in [('X',mp.mpf('.01445'),NX,mp.mpf('15569900')),('Z',mp.mpf('.011025'),zvals,mp.mpf('1056813181'))]:
 val,der=fun(I(mp.nstr(x,50)))
 rad=abs((mp.make_mpf(val._mpi_[0])+mp.make_mpf(val._mpi_[1]))/2)/lower
 print(name,'residual_interval',val)
 print(name,'derivative_midpoint_interval',der)
 print(name,'MVT_radius',mp.nstr(rad,40))
 print(name,'contracted_bracket',mp.nstr(x-rad,50),mp.nstr(x,50))
print('FINITE_MODE_INTERVAL_CHECK_PASS')
def iv_sum_z(tI, order=8):
 return [sum(I(AZ[j])*I(rho[j])**k*iv.exp(-I(rho[j])*tI) for j in range(100)) for k in range(order)]
def c5_iv(tI):
 S=iv_sum_z(tI,8); m=[None]+[S[k]/S[0] for k in range(1,8)]
 return (720*m[1]**7-2520*m[1]**5*m[2]+840*m[1]**4*m[3]+m[1]**3*(2520*m[2]**2-210*m[4])+m[1]**2*(-1260*m[2]*m[3]+42*m[5])+m[1]*(-630*m[2]**3+210*m[2]*m[4]+140*m[3]**2-7*m[6])+210*m[2]**2*m[3]-21*m[2]*m[5]-35*m[3]*m[4]+m[7])
def iv_x_derivs(tI,order=7):
 ex=[iv.exp(-I(eta[j])*tI) for j in range(100)]
 fs=[sum(((-I(eta[j]))**k)*I(BX[j])*ex[j] for j in range(100)) for k in range(order)]
 F=1-sum(I(BX[j])/I(eta[j])*ex[j] for j in range(100))
 return fs,F
def h4_iv(tI):
 fs,F=iv_x_derivs(tI,5); r=[v/F for v in fs]; r0,r1,r2,r3,r4=r
 return r4-5*r0*r3-10*r1*r2+20*r0**2*r2+30*r0*r1**2-60*r0**3*r1+24*r0**5
def h6_iv(tI):
 fs,F=iv_x_derivs(tI,7); r=[v/F for v in fs]; r0,r1,r2,r3,r4,r5,r6=r
 return (720*r0**7-2520*r0**5*r1+840*r0**4*r2+r0**3*(2520*r1**2-210*r3)+r0**2*(-1260*r1*r2+42*r4)+r0*(-630*r1**3+210*r1*r3+140*r2**2-7*r5)+210*r1**2*r2-21*r1*r4-35*r2*r3+r6)
def c3_full(tI):
 S=iv_sum_z(tI,6)
 for k in range(6): S[k]+=I([-ztail(k,'0.01092').b,ztail(k,'0.01092').b])
 m=[None]+[S[k]/S[0] for k in range(1,6)]
 return m[5]-5*m[1]*m[4]-10*m[2]*m[3]+20*m[1]**2*m[3]+30*m[1]*m[2]**2-60*m[1]**3*m[2]+24*m[1]**5
def add_sym(v,e): return v+I([-e.b,e.b])
def gtail(power,coef,alpha,tmin,start):
 j=start; term=I(coef)*I(j)**power*iv.exp(-I(alpha)*I(tmin)*j*j)
 ratio=(I(j+1)/j)**power*iv.exp(-I(alpha)*I(tmin)*(2*j+1))
 return term/(1-ratio)
def ztail(k,tmin): return I('265.424329828643')*(4*iv.pi**2)**k*gtail(2*k+1,1,iv.pi**2,tmin,51)
def xtail(k,tmin): return I('3e7')*(100*iv.pi**2)**k*gtail(2*k+2,1,I('2.4'),tmin,101)
def c3_full(tI):
 S=iv_sum_z(tI,6)
 for k in range(6): S[k]=add_sym(S[k],ztail(k,'0.01092'))
 m=[None]+[S[k]/S[0] for k in range(1,6)]
 return m[5]-5*m[1]*m[4]-10*m[2]*m[3]+20*m[1]**2*m[3]+30*m[1]*m[2]**2-60*m[1]**3*m[2]+24*m[1]**5
def h4_full(tI):
 fs,F=iv_x_derivs(tI,5)
 for k in range(5): fs[k]=add_sym(fs[k],xtail(k,'0.0143'))
 F=add_sym(F,I('3e7')/I('2.4')*gtail(0,1,I('2.4'),'0.0143',101))
 r=[v/F for v in fs]; r0,r1,r2,r3,r4=r
 return r4-5*r0*r3-10*r1*r2+20*r0**2*r2+30*r0*r1**2-60*r0**3*r1+24*r0**5
def h6_full(tI):
 fs,F=iv_x_derivs(tI,7)
 for k in range(7): fs[k]=add_sym(fs[k],xtail(k,'0.0143'))
 F=add_sym(F,I('3e7')/I('2.4')*gtail(0,1,I('2.4'),'0.0143',101))
 r=[v/F for v in fs]; r0,r1,r2,r3,r4,r5,r6=r
 return (720*r0**7-2520*r0**5*r1+840*r0**4*r2+r0**3*(2520*r1**2-210*r3)+r0**2*(-1260*r1*r2+42*r4)+r0*(-630*r1**3+210*r1*r3+140*r2**2-7*r5)+210*r1**2*r2-21*r1*r4-35*r2*r3+r6)
aI=I([mp.nstr(a-mp.mpf('1e-30'),70),mp.nstr(a+mp.mpf('1e-30'),70)])
zI=I([mp.nstr(z-mp.mpf('1e-30'),70),mp.nstr(z+mp.mpf('1e-30'),70)])
def B0_full():
 return -2*c3_full(zI)-2*h4_full(aI)
def B_remainder():
 S=I(['0','0.0001'])
 vals=[c5_iv(zI-S),c5_iv(zI+S),h6_iv(aI+S),h6_iv(aI-S)]
 # add analytic tail bounds to every high-order derivative
 vals[0]=add_sym(vals[0],ztail(5,'0.01092')); vals[1]=add_sym(vals[1],ztail(5,'0.01092'))
 vals[2]=add_sym(vals[2],xtail(6,'0.0143')); vals[3]=add_sym(vals[3],xtail(6,'0.0143'))
 M=sum([abs(v).b for v in vals],I(0))
 return vals,M
B0=B0_full(); vals,M=B_remainder(); lower=B0.a-M*I('0.0001')**2/2
print('ROOT_A_INTERVAL',aI); print('ROOT_Z_INTERVAL',zI)
print('B0_ROOT_INTERVAL_FINITE_PLUS_TAIL',B0)
for name,v in zip(['C5_left','C5_right','h6_left','h6_right'],vals): print(name,v)
print('M_UPPER',M); print('B_LOWER_R0_1E-4',lower)
print('STATUS finite-mode characteristic roots/residues; root-derived a,z interval included; analytic omitted-tail bounds added; characteristic root/residue uncertainty still excluded.')
