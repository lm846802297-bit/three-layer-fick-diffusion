import sympy as s
rho,h,r,rp,A,C=s.symbols('rho h r rp A C', positive=True)
hpp=h*r**2-h*rp
left=(rho+h)*hpp-2*(h*r)**2
right=h*((rho-h)*r**2-(rho+h)*rp)
identity1=s.factor(left-right)
N=(rho+h)*(A-C)+(rho-h)*r**2
substituted=s.factor((left/h).subs(rp,C-A)-N)
print('first_edge_factorization', 'PASS' if identity1==0 else 'FAIL', identity1)
print('reverse_hazard_gap_form', 'PASS' if substituted==0 else 'FAIL', substituted)
assert identity1==0 and substituted==0
print('STATUS ALL_FIRST_EDGE_GAP_IDENTITIES_PASS')
