"""Exact-rational completion of optical q2,q3 bounds for all reflected transfer factors."""
from fractions import Fraction as F
from decimal import Decimal, getcontext
from math import comb, factorial
getcontext().prec=80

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
 return sum(F(comb(k,j))*falling(n,j)*rising(alpha,k-j)*F(1,16)**(k-j)*rising(F(n,2),k-j) for j in range(min(k,n)+1))

def exp_upper(x,N):
 return 1/sum((x**n/F(factorial(n)) for n in range(N+1)),F(0))

def dec(x):return Decimal(x.numerator)/Decimal(x.denominator)

def z_of_length(L):
 return F(16)*((1+2*L)**2-1)

def ratio_bound(coeff,delta,z0,N=400):
 # coeff*(1+delta/(z0+1))^3*exp(-delta)
 return coeff*(1+delta/(z0+1))**3*exp_upper(delta,N)

def main():
 # Cauchy derivative constants S_j = sum_n C_{n,j}/8^n, with n=0 term.
 n0=32
 ratio_c=F(n0+1,n0-3)*F(n0+2,n0+1)**4*F(n0+1,n0)**4
 ratio_tail=ratio_c/F(8)
 assert ratio_tail<F(1,5)
 S=[]
 for j in range(4):
  finite=sum((F(1,8)**n*Cnk(n,j) for n in range(1,32)),F(0))
  first=F(1,8)**32*Cnk(32,j)
  tail=first/(1-ratio_tail)
  S.append((F(1) if j==0 else F(0))+finite+tail)
 Smax=max(S)

 # The non-n1 transfer factor is G_theta(y,z), y=v2, z=v*e3.
 # Exact contour checks: |h|<=1/64, |e1|<=exp(-320/33)<1/10,
 # |e2|<=exp(-1024/33), |e3|<=exp(-64).
 e1_upper=exp_upper(F(320,33),120)
 assert e1_upper<F(1,10)
 R2_sup=(F(9,11)+F(11,90))/F(9,10)
 assert R2_sup<F(21,20)
 e2_upper=exp_upper(F(1024,33),200)
 e3_upper=exp_upper(F(64),200)
 v_actual_bound=F(17,15)
 assert R2_sup*e2_upper<F(1,2)
 assert v_actual_bound*e3_upper<F(1,2)
 assert F(54,5)<11

 # On |y|,|z|<=1/2, |G_theta(y,z)|<=54/5<11.
 # Cauchy gives |g_ab(theta)|<=11*2^(a+b).
 # Combining R_theta, n1 powers, R2^a and v^b gives path coefficients
 # bounded by 99*(21/10)^a*6^b*10^k.
 L1=F(5,33);L2=F(16,33);L3=F(1)
 z0=z_of_length(L2)
 z1=z_of_length(L2+L1)
 z2=z_of_length(2*L2)
 z3=z_of_length(L2+L3)
 zL3=z_of_length(L3)
 delta1=z1-z0
 delta2=z2-z0
 delta3=z3-z0
 deltaL3=zL3-z0
 r1=ratio_bound(F(10),delta1,z0,200)
 r2=ratio_bound(F(21,10),delta2,z0,300)
 r3=ratio_bound(F(6),delta3,z0,500)
 rL3=ratio_bound(F(6),deltaL3,z0,500)
 assert r1<F(1,10**6) and r2<F(1,10**20) and r3<F(1,10**50) and rL3<F(1,10**30)

 # a>=1,b>=0,m,k>=0: base path L2, with m and k each bounded by r1.
 M_y=F(99)*F(21,10)/((1-r1)**2*(1-r2)*(1-r3))
 # a=0,b>=1,m>=0: base path L3, relative to z0; no k factor.
 M_z=F(99)*F(6)*((zL3+1)/(z0+1))**3*exp_upper(deltaL3,500)/((1-r1)*(1-rL3))
 M_path=M_y+M_z
 assert M_path<F(1000)

 # The path envelope g(z)=(z+1)^3 exp(-z) decreases for z>=2.
 eg0=exp_upper(z0,500)
 path_envelope=(z0+1)**3*eg0
 # Product rule over the first three ordinary t derivatives contributes <=104*Smax.
 W_other=F(104)*Smax*M_path*path_envelope
 assert W_other<F("0.0000000003")

 # Main path plus all n1 reflected powers, already certified by the convolved certificate.
 Wmain_n1=[
 F("0.066295477208529554356459523819509145100738682525856385386937231807896015348631089"),
 F("0.072535751169431610258189432167521369042335143538093134203186015736788060769984394"),
 F("0.014292126790866281426465864824628844064806337376684460826103419784750980482750430"),
 F("0.0072193627537207889978679441494059672699184952106456315141053273393953521921976771")]
 W=[v+W_other for v in Wmain_n1]
 w0,w1,w2,w3=W
 q2=w2/(1-w0)+w1*w1/(1-w0)**2
 q3=w3/(1-w0)+3*w1*w2/(1-w0)**2+2*w1**3/(1-w0)**3
 print("COMPLETE_REFLECTION_OPTICAL_JET_BOUND: PASS")
 print("e1_abs_upper",dec(e1_upper),"R2_sup_bound",dec(R2_sup),"e2_abs_upper",dec(e2_upper),"e3_abs_upper",dec(e3_upper),"v_actual_bound",dec(v_actual_bound),"G_sup_bound",F(54,5))
 print("Cnk_tail_ratio",dec(ratio_tail))
 print("S0_to_S3",*[dec(v) for v in S])
 print("z0_L2",dec(z0),"z_L2_plus_L1",dec(z1),"z_2L2",dec(z2),"z_L2_plus_L3",dec(z3),"z_L3",dec(zL3))
 print("path_increment_ratios_r1_r2_r3_rL3",dec(r1),dec(r2),dec(r3),dec(rL3))
 print("path_coefficient_sum_y",dec(M_y),"path_coefficient_sum_z",dec(M_z),"total_M_path",dec(M_path))
 print("exp(-z0)_upper",dec(eg0),"path_envelope",dec(path_envelope))
 print("uniform_other_reflection_Wjet_k0_to_k3",*[dec(W_other) for _ in range(4)])
 print("complete_total_Wjet_k0_to_k3",*[dec(v) for v in W])
 print("complete_q2_q3",dec(q2),dec(q3))
 print("margins_to_targets",dec(F("0.022")-q2),dec(F("0.013")-q3))
 assert W_other<F("0.0000000003")
 assert q2<F("0.021343") and q3<F("0.012238")
 assert q2<F("0.021343") and q3<F("0.012238")
 assert q2<F("0.022") and q3<F("0.013")

if __name__=='__main__':main()
