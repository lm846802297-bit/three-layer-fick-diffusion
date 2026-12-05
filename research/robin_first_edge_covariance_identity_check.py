import sympy as sp
u,h,q,r,cov=sp.symbols('u h q r cov', real=True)
A=h*(h-q)
C=A-h*r-cov
identity_gap=sp.factor((A-C).subs(r,h-q)-(h*(h-q)+cov))
N_over_h=(u+h)*(A-C)+(u-h)*r**2
Gamma=r*(2*u*h+(h-u)*q)/(u+h)
identity_cross=sp.factor(N_over_h.subs(r,h-q)-(u+h)*(cov+Gamma.subs(r,h-q)))
identity_gamma=sp.factor(Gamma.subs(r,h-q)-(r*(h+(u-h)*r/(u+h))).subs(r,h-q))
checks={
 "A_minus_C_covariance_identity": identity_gap,
 "first_edge_covariance_threshold": identity_cross,
 "gamma_equivalent_form": identity_gamma,
}
for name,value in checks.items():
    print(name, "PASS" if value == 0 else "FAIL", value)
assert all(value == 0 for value in checks.values())
print("STATUS ALL_FIRST_EDGE_COVARIANCE_IDENTITIES_PASS")
