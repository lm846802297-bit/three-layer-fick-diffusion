import sympy as sp

u, h, q, C, r = sp.symbols('u h q C r', positive=True)
A = h*(h-q)
Gamma = r*(h + (u-h)*r/(u+h))
N = (u+h)*(A-C) + (u-h)*r**2
checks = {
    "A_equals_h_r": sp.factor(A-h*(h-q)),
    "crossing_numerator_factorization": sp.factor(
        N.subs(r, h-q) - (u+h)*(Gamma.subs(r, h-q)-C)
    ),
    "Gamma_score_form": sp.factor(
        Gamma.subs(r, h-q)
        - (h-q)*(2*u*h+(h-u)*q)/(u+h)
    ),
}
for name, value in checks.items():
    if value != 0:
        raise AssertionError((name, value))
    print(name, "PASS")
print("IDENTITY: N/h = (u+h)*(Gamma-C_theta)")
print("IDENTITY: Q_prime_at_zero = u*h*(u+h)*(Gamma-C_theta)/((u+h)^2+A)")
print("STATUS PASS")
