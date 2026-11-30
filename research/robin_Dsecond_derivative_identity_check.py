import sympy as s
# Z normalized spectral moments m_k=S_k/S_0, m_k'=-m_{k+1}+m_1*m_k
m=s.symbols('m0:8')
def dz(expr):
    return s.expand(sum(s.diff(expr,m[k])*(-m[k+1]+m[1]*m[k]) for k in range(1,7)))
C2=-m[4]+4*m[1]*m[3]+3*m[2]**2-12*m[1]**2*m[2]+6*m[1]**4
C3=m[5]-5*m[1]*m[4]-10*m[2]*m[3]+20*m[1]**2*m[3]+30*m[1]*m[2]**2-60*m[1]**3*m[2]+24*m[1]**5
C4=(120*m[1]**6-360*m[1]**4*m[2]+120*m[1]**3*m[3]+270*m[1]**2*m[2]**2-30*m[1]**2*m[4]-120*m[1]*m[2]*m[3]+6*m[1]*m[5]-30*m[2]**3+15*m[2]*m[4]+10*m[3]**2-m[6])
checks={
'CZ_third_derivative':s.simplify(dz(C2)-C3)==0,
'CZ_fourth_derivative':s.simplify(dz(C3)-C4)==0,
}
# X density/CDF ratios r_k=f^(k)/F, r_k'=r_(k+1)-r_k*r_0
r=s.symbols('r0:7')
def dx(expr):
    return s.expand(sum(s.diff(expr,r[k])*(r[k+1]-r[k]*r[0]) for k in range(6)))
H3=r[3]-4*r[0]*r[2]-3*r[1]**2+12*r[0]**2*r[1]-6*r[0]**4
H4=r[4]-5*r[0]*r[3]-10*r[1]*r[2]+20*r[0]**2*r[2]+30*r[0]*r[1]**2-60*r[0]**3*r[1]+24*r[0]**5
H5=(r[5]-6*r[0]*r[4]-15*r[1]*r[3]-10*r[2]**2+30*r[0]**2*r[3]+120*r[0]*r[1]*r[2]+30*r[1]**3-120*r[0]**3*r[2]-270*r[0]**2*r[1]**2+360*r[0]**4*r[1]-120*r[0]**6)
checks.update({'hX_fourth_derivative':s.simplify(dx(H3)-H4)==0,'hX_fifth_derivative':s.simplify(dx(H4)-H5)==0})
for k,v in checks.items(): print(k,'PASS' if v else 'FAIL')
assert all(checks.values())
print('STATUS ALL_DERIVATIVE_IDENTITIES_PASS')
