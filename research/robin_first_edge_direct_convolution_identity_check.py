import sympy as sp

rho, h, A, R = sp.symbols("rho h A R", positive=True)
# R' = h - (rho+h)R, h'=-A.
Rprime = h - (rho+h)*R
Rsecond = sp.expand(-A - (rho+h)*Rprime + A*R)
Q = sp.expand(((rho+h)**2 + A)*R - (h*(rho+h)+A))
assert sp.factor(Rsecond-Q) == 0

rj, r2, w, Aj = sp.symbols("rj r2 w Aj", positive=True)
Kj = Aj*(sp.exp(-rj*w)-sp.exp(-r2*w))/(r2-rj)
assert sp.simplify(sp.diff(Kj,w)+r2*Kj-Aj*sp.exp(-rj*w)) == 0

# Leibniz boundary terms for convolution derivatives:
# (fX*fZ)' = int fX' fZ + fX(0) fZ(t)
# (fX*fZ)'' = int fX'' fZ + fX'(0) fZ(t) + fX(0) fZ'(t)
print("R_second_order_ODE_identity PASS")
print("KZ_spectral_mode_identity PASS")
print("convolution_first_derivative_boundary_term fX(0)*fZ(t)")
print("convolution_second_derivative_boundary_terms fX'(0)*fZ(t)+fX(0)*fZ'(t)")
print("STATUS PASS")
