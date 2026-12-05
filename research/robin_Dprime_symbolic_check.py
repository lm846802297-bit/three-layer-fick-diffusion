import sympy as s
f,F,g,h,j=s.symbols('f F g h j', nonzero=True)
def Dt(e):
    return s.diff(e,F)*f+s.diff(e,f)*g+s.diff(e,g)*h+s.diff(e,h)*j
H=f/F
H2=s.factor(Dt(Dt(H)))
expected=h/F-3*f*g/F**2+2*f**3/F**3
q=g/f
score_root=s.factor((H2-2*H**2*(H-q)).subs(g,h*F/f))
S0,S1,S2,S3=s.symbols('S0 S1 S2 S3', nonzero=True)
m1,m2,m3=S1/S0,S2/S0,S3/S0
C=m1**2-S2/S0
Cp=s.factor(-S1*s.diff(C,S0)-S2*s.diff(C,S1)-S3*s.diff(C,S2))
expected_Cp=m3-3*m1*(S2/S0)+2*m1**3
at_root=s.simplify((expected_Cp-(m3-m1**3)).subs(S2,S1**2/S0))
checks={
'h_X_second_quotient_identity':s.simplify(H2-expected)==0,
'h_X_second_score_root_identity':s.simplify(score_root)==0,
'C_Z_prime_spectral_moment_identity':s.simplify(Cp-expected_Cp)==0,
'C_Z_prime_at_curvature_root_identity':at_root==0}
for k,v in checks.items(): print(k,'PASS' if v else 'FAIL')
assert all(checks.values())
print('STATUS: ALL_SYMBOLIC_IDENTITIES_PASS')