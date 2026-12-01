import sympy as sp

# Frozen kappa=4 optical benchmark constants.
t0 = sp.Rational(15, 10000)
d = sp.Rational(7, 22)
D = d**2
dr = sp.Rational(31, 66)
Dhi = sp.Rational(102, 1000)
u_min = sp.Rational(98, 1000)
d_min = sp.Rational(318, 1000)
R1 = sp.Integer(21)

# 1. r_alpha integral moments, with P(z) <= 10 z^2 + 5.1 z and beta <= 20.
z = sp.symbols('z', nonnegative=True)
P = 10*z**2 + sp.Rational(51, 10)*z
beta = sp.Integer(20)
H_bounds = [
    1 + beta*t0*z,
    beta*z + P*(1 + beta*t0*z),
    P**2*(1 + beta*t0*z) + 2*beta*z*P,
    P**3*(1 + beta*t0*z) + 3*beta*z*P**2,
    P**4*(1 + beta*t0*z) + 4*beta*z*P**3,
]
Ialpha = [sp.integrate(sp.exp(-z)*v, (z, 0, sp.oo)) for v in H_bounds]
r_alpha_bounds = [
    2*t0/d_min*Ialpha[0],
    2/d_min*(Ialpha[0] + t0*Ialpha[1]),
    2/d_min*(2*Ialpha[1] + t0*Ialpha[2]),
    2/d_min*(3*Ialpha[2] + t0*Ialpha[3]),
    2/d_min*(4*Ialpha[3] + t0*Ialpha[4]),
]

# 2. Derivative bounds for j,J from L(t,y).
y = sp.symbols('y', nonnegative=True)
A1 = 63*y + sp.Rational(8,100)*y**2
A2 = 1665*y + 2400*y**2
A3 = 197650*y**2 + 192000*y**3
A4 = 23040000*y**4 + 32256000*y**3
U_deriv_bounds = [
    sp.Integer(1),
    A1,
    A2 + A1**2,
    A3 + 4*A1*A2 + A1**3,
    A4 + 4*A1*A3 + 3*A2**2 + 6*A1**2*A2 + A1**4,
]
Iexp = [sp.integrate(sp.exp(-y)*v, (y, 0, sp.oo)) for v in U_deriv_bounds]
Cpref = 4/D
jJ_bounds = [
    Cpref*t0**2*Iexp[0],
    Cpref*(2*t0*Iexp[0] + t0**2*Iexp[1]),
    Cpref*(2*Iexp[0] + 4*t0*Iexp[1] + t0**2*Iexp[2]),
    Cpref*(6*Iexp[1] + 6*t0*Iexp[2] + t0**2*Iexp[3]),
    Cpref*(12*Iexp[2] + 8*t0*Iexp[3] + t0**2*Iexp[4]),
]

# 3. Elementary ratios and the fourth derivative of r_q.
r0_bounds = [
    2*sp.Rational(319,1000)*t0/u_min,
    2*sp.Rational(319,1000)*Dhi/u_min**2,
    8*sp.Rational(319,1000)*Dhi/u_min**3,
    48*sp.Rational(319,1000)*Dhi/u_min**4,
    384*sp.Rational(319,1000)*Dhi/u_min**5,
]
rb_bounds = [
    4*t0**2/u_min,
    8*t0*Dhi/u_min**2,
    8*Dhi**2/u_min**3,
    48*Dhi**2/u_min**4,
    384*Dhi**2/u_min**5,
]
rq4_bound = rb_bounds[4]*(1 + R1*jJ_bounds[0]) + R1*(
    4*rb_bounds[3]*jJ_bounds[1]
    + 6*rb_bounds[2]*jJ_bounds[2]
    + 4*rb_bounds[1]*jJ_bounds[3]
    + rb_bounds[0]*jJ_bounds[4]
)

# 4. Fourth derivative of delta by Leibniz's rule.
Ecoef, Fcoef, Gcoef, alpha = 6, 9, 8, sp.Rational(4,5)
prod_alpha_r0 = sum(sp.binomial(4,k)*r_alpha_bounds[k]*r0_bounds[4-k] for k in range(5))
prod_j_r0 = sum(sp.binomial(4,k)*jJ_bounds[k]*r0_bounds[4-k] for k in range(5))
delta4_bound = alpha*r0_bounds[4] + Ecoef*prod_alpha_r0 + Fcoef*rq4_bound + Gcoef*prod_j_r0

# 5. Fourth reflected derivative. The n=4 contour multiplier is bounded by
# (1+c/sigma)^4(1+v^2)^2, so the same J4 integral applies.
C0 = sp.Rational(24,10)
C4_bound = C0*(dr**2/sp.Integer(4)*sp.Rational(1001,1000))**4
D4_bound = 8*C4_bound*sp.Rational(1773,1000)/D  # sqrt(pi) < 1.773

# Uniform reflected quotient derivative bounds a_n <= D_n t^(-2n) exp(-gamma/t).
gamma = sp.Rational(65,2178)
Dvals = [sp.Integer(340), sp.Integer(20), sp.Rational(12,10), sp.Rational(8,100), D4_bound]
Eopt = sp.exp(-gamma/t0)
a_bounds = [Dvals[n]*t0**(-2*n)*Eopt for n in range(5)]
Lbounds = [sp.Rational(3,100)*t0**-2,
           sp.Rational(56,1000)*t0**-3,
           sp.Rational(16,100)*t0**-4,
           sp.Rational(64,100)*t0**-5]
r_bound = sp.Rational(9,10**7)
r2_bound = a_bounds[2] + 2*Lbounds[0]*a_bounds[1] + (Lbounds[0]**2+Lbounds[1])*r_bound
r3_bound = a_bounds[3] + 3*Lbounds[0]*a_bounds[2] + 3*(Lbounds[0]**2+Lbounds[1])*a_bounds[1] + (Lbounds[0]**3+3*Lbounds[0]*Lbounds[1]+Lbounds[2])*r_bound
r4_bound = (
    a_bounds[4] + 4*Lbounds[0]*a_bounds[3]
    + 6*(Lbounds[0]**2+Lbounds[1])*a_bounds[2]
    + (4*Lbounds[0]**3+12*Lbounds[0]*Lbounds[1]+4*Lbounds[2])*a_bounds[1]
    + (Lbounds[0]**4+6*Lbounds[0]**2*Lbounds[1]+3*Lbounds[1]**2
       +4*Lbounds[0]*Lbounds[2]+Lbounds[3])*r_bound
)

# 6. Combine delta and reflected terms, then pass from w to ell=log(1+w).
w1 = sp.Rational(85,10)
w2 = sp.Integer(3000)
w3 = sp.Rational(55,10)*10**7
w4 = sp.Rational(221,100)*10**12
smin = sp.Rational(99,100)
ell2 = w2/smin + w1**2/smin**2
ell3 = w3/smin + 3*w1*w2/smin**2 + 2*w1**3/smin**3
ell4 = (w4/smin + 4*w1*w3/smin**2 + 3*w2**2/smin**2
        + 12*w1**2*w2/smin**3 + 6*w1**4/smin**4)

# 7. Leading-path P0 lower bound and perturbation error ratio.
c0 = sp.Rational(468,10000)**2*sp.Rational(892,10000)
q1coef, q2coef, q3coef = sp.Rational(55,1000), sp.Rational(16,100), sp.Rational(64,100)
e2,e3,e4 = sp.Integer(3200), sp.Rational(56,10)*10**7, sp.Rational(224,100)*10**12
q1abs=q1coef*t0**-3; q2abs=q2coef*t0**-4; q3abs=q3coef*t0**-5
P0lower=c0*t0**-9
error=(2*q2abs*e3 + e3**2 + q1abs*e4 + q3abs*e2 + e2*e4
       +6*q1abs**2*e2 +6*q1abs*e2**2 +2*e2**3)
ratio=error/P0lower

# Symbolic check of the quotient derivative identity for r''''.
L,L1,L2,L3,a1,a2,a3,a4,r=sp.symbols('L L1 L2 L3 a1 a2 a3 a4 r')
r1=a1-L*r
r3=a3-3*L*a2+3*(L**2-L1)*a1+(-L**3+3*L*L1-L2)*r
def Dt(expr):
    repl={a1:a2-L*a1,a2:a3-L*a2,a3:a4-L*a3,L:L1,L1:L2,L2:L3,r:r1}
    return sp.expand(sum(sp.diff(expr,x)*v for x,v in repl.items()))
r4_claim=a4-4*L*a3+6*(L**2-L1)*a2+(-4*L**3+12*L*L1-4*L2)*a1+(L**4-6*L**2*L1+3*L1**2+4*L*L2-L3)*r
assert sp.simplify(Dt(r3)-r4_claim)==0

# Acceptance assertions for all quoted coarse bounds.
assert all(float(v) < b for v,b in zip(r_alpha_bounds,[.0098,7,660,1.4e5,6.1e7]))
assert all(float(v) < b for v,b in zip(jJ_bounds,[9e-5,.13,100,22000,1.11e7]))
assert float(rq4_bound) < 2e6
assert float(delta4_bound) < 6.3e7
assert float(C4_bound) < 3e-5
assert float(D4_bound) < .0043
assert float(r2_bound) < 1300
assert float(r3_bound) < 5.3e7
assert float(r4_bound) < 2.2e12
assert float(ell2) < 3200 and float(ell3) < 5.6e7 and float(ell4) < 2.24e12
assert float(ratio) < .01

print('ROBIN_OPTICAL_FOURTH_ORDER_CONSTANTS: PASS')
print('Ialpha_exact', [str(v) for v in Ialpha])
print('r_alpha_bounds', [f'{float(v):.12g}' for v in r_alpha_bounds])
print('Iexp_exact', [str(v) for v in Iexp])
print('jJ_bounds', [f'{float(v):.12g}' for v in jJ_bounds])
print('r_q_fourth_bound', f'{float(rq4_bound):.12g}')
print('delta_fourth_bound', f'{float(delta4_bound):.12g}')
print('C4_bound', f'{float(C4_bound):.12g}')
print('D4_bound', f'{float(D4_bound):.12g}')
print('reflected_r2_r3_r4_bounds', [f'{float(v):.12g}' for v in [r2_bound,r3_bound,r4_bound]])
print('ell2_ell3_ell4_bounds', [f'{float(v):.12g}' for v in [ell2,ell3,ell4]])
print('P0_lower_at_t0', f'{float(P0lower):.12g}')
print('P_error_upper_at_t0', f'{float(error):.12g}')
print('relative_P_error_upper', f'{float(ratio):.12g}')
print('symbolic_r4_identity: PASS')
print('sympy', sp.__version__)
