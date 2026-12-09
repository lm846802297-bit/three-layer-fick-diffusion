import time,platform,sys,hashlib,json
from mpfi_interval import I,pi,sqrt,exp,atan2,sin,cos,Cplx,cexp,mpc

def endpoint(kap):
 ka=I(kap); l=I(5)/66; n=I(8)/33
 def data(q):
  S=lambda x:(cexp(x)+cexp(-x))/2; H=lambda x:(cexp(x)-cexp(-x))/2
  c,s,C,t,U,V=S(l*q),H(l*q),S(n*q),H(n*q),S(q/2),H(q/2)
  y=c+ka/5/q*s; z=5*s+ka/q*c
  L=C*y+2*t*z; BL=t*y/2+C*z; R=U+ka/q*V; BR=V+ka/q*U
  return L,R,L*BR+R*BL
 def ls(x):return data(mpc(0,x))[0].real
 def rs(x):return data(mpc(0,x))[1].real
 def spec(x):return data(mpc(0,x))[2].imag
 def root(fun,lo,hi,name):
  lo,hi=I(lo),I(hi); fl,fh=fun(lo),fun(hi)
  sg=1 if fl.lower_cmp(0)>0 else -1
  assert (sg*fl).lower_cmp(0)>0 and (sg*fh).upper_cmp(0)<0,(name,fl,fh)
  for _ in range(120):
   mid=(lo+hi)/2; fm=sg*fun(mid)
   if fm.lower_cmp(0)>0:lo=mid
   elif fm.upper_cmp(0)<0:hi=mid
   else:raise ArithmeticError((name,'uncertain bisection',fm))
  return I([lo.lower_d()-1e-30,hi.upper_d()+1e-30])**2
 a=root(ls,'3.77','3.78','L1')
 b=root(rs,'4.5','4.6','R1')
 la=root(spec,'2.41','2.43','lambda1')
 c=root(spec,'3.9','4.0','lambda2')
 r2=root(rs,'10.17','10.18','R2')
 assert la<a<c<b and b.upper_cmp(21)<0
 assert (c-la).lower_cmp(0)>0 and (b-c).lower_cmp(0)>0
 rho2=r2-c
 assert rho2.lower_cmp(85)>0 and rho2.upper_cmp(95)<0
 # The first two global eigenvalues are below R1; the third is above the right first half mode.
 return {'kappa':kap,'L1':a,'R1':b,'lambda1':la,'lambda2':c,'R2':r2,'rho2':rho2}
start=time.time()
lo=endpoint('3.99999'); hi=endpoint('4.00001')
print('MPFI_S18_ROOT_BOX_CHECK: PASS')
for label,obj in [('lower_corner',lo),('upper_corner',hi)]:
 print(label)
 for k,v in obj.items():print(k,v)
print('runtime_s',time.time()-start,'platform',platform.platform(),'python',sys.version.split()[0],'interval_backend=MPFI 256-bit')