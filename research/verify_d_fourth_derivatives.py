import sympy as sp

# Verify normalized spectral-moment derivative identities.
m = sp.symbols('m1:7')
m1,m2,m3,m4,m5,m6 = m

def moment_derivative(expr):
    out = 0
    for k in range(1, 6):
        out += sp.diff(expr, m[k-1]) * (-m[k] + m1*m[k-1])
    return sp.expand(out)

C = m1**2 - m2
C1 = sp.factor(moment_derivative(C))
C2 = sp.factor(moment_derivative(C1))
C3 = sp.factor(moment_derivative(C2))
expected_C1 = m3 - 3*m1*m2 + 2*m1**3
expected_C2 = -m4 + 4*m1*m3 + 3*m2**2 - 12*m1**2*m2 + 6*m1**4
expected_C3 = (m5 - 5*m1*m4 - 10*m2*m3 + 20*m1**2*m3
               + 30*m1*m2**2 - 60*m1**3*m2 + 24*m1**5)

f0,f1,f2,f3,f4,F = sp.symbols('f0 f1 f2 f3 f4 F')
fs=[f0,f1,f2,f3,f4]
def total_derivative(expr):
    return sp.expand(sum(sp.diff(expr,fs[i])*fs[i+1] for i in range(4))
                      + sp.diff(expr,F)*f0)

h=f0/F
hderivs=[]
for _ in range(4):
    h=sp.factor(total_derivative(h))
    hderivs.append(h)
expected_h4=(f4/F - (5*f0*f3+10*f1*f2)/F**2
            + (20*f0**2*f2+30*f0*f1**2)/F**3
            - 60*f0**3*f1/F**4 + 24*f0**5/F**5)

checks = {
    'C1': sp.simplify(C1-expected_C1),
    'C2': sp.simplify(C2-expected_C2),
    'C3': sp.simplify(C3-expected_C3),
    'h4': sp.simplify(hderivs[3]-expected_h4),
}
for name, value in checks.items():
    print(f'{name}_difference = {value}')
    assert value == 0

r,z,a = sp.symbols('r z a', real=True)
Cfun=sp.Function('C')
hfun=sp.Function('h')
D_ftc=Cfun(z-r)-Cfun(z+r)-sp.diff(hfun(a+r),r)+sp.diff(hfun(a-r),r)
D2=sp.diff(D_ftc,r,2)
expected_D2=sp.diff(Cfun(z-r),r,2)-sp.diff(Cfun(z+r),r,2)-sp.diff(hfun(a+r),r,3)+sp.diff(hfun(a-r),r,3)
print('D2_identity_difference =',sp.simplify(D2-expected_D2))
assert sp.simplify(D2-expected_D2)==0
print('ALL_SYMBOLIC_CHECKS: PASS')
