import sympy as s
r=s.symbols('r0:6')
def dx(e):
    return s.expand(sum(s.diff(e,r[k])*(r[k+1]-r[k]*r[0]) for k in range(5)))
psi1=r[2]-r[1]*r[0]
psi2=dx(psi1)
psi3=r[4]-3*r[0]*r[3]-4*r[1]*r[2]+6*r[0]**2*r[2]+6*r[0]*r[1]**2-6*r[0]**3*r[1]
m=s.symbols('m0:6')
def dz(e):
    return s.expand(sum(s.diff(e,m[k])*(-m[k+1]+m[1]*m[k]) for k in range(1,5)))
C1=m[3]-3*m[1]*m[2]+2*m[1]**3
C2=-m[4]+4*m[1]*m[3]+3*m[2]**2-12*m[1]**2*m[2]+6*m[1]**4
checks={
'psi_X_third_derivative':s.simplify(dx(psi2)-psi3)==0,
'C_Z_second_derivative':s.simplify(dz(C1)-C2)==0
}
for k,v in checks.items(): print(k,'PASS' if v else 'FAIL')
assert all(checks.values())
print('STATUS ALL_LOCAL_ODD_IDENTITIES_PASS')
