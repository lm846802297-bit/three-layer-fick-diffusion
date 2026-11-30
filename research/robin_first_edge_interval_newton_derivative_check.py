import sympy as s
rho,h,A,R=s.symbols('rho h A R')
hp=-A
Ap=s.symbols('Ap')
Rp=h-(rho+h)*R
Q=s.expand(hp*(1-R)+A*R-(rho+h)*Rp)
# Equivalent explicit Q from the previously archived formula.
Q_explicit=s.expand(((rho+h)**2+A)*R-(h*(rho+h)+A))
assert s.simplify(Q-Q_explicit)==0
# Differentiate Q using h'=-A, A'= -h'', R'=h-(rho+h)R.
hpp=s.symbols('hpp')
Qprime=s.diff(Q_explicit,h)*hp+s.diff(Q_explicit,A)*Ap+s.diff(Q_explicit,R)*Rp
Qprime=s.factor(Qprime.subs(Ap,-hpp))
Qprime_expected=hpp*(1-R)+2*A*Rp-(rho+h)*Q_explicit
assert s.simplify(Qprime-Qprime_expected)==0
# h=f/F, F'=f. Derive h' and h'' in f,f',f'',F.
f,fp,fpp,F=s.symbols('f fp fpp F', nonzero=True)
h_expr=f/F
D=lambda expr: s.diff(expr,f)*fp+s.diff(expr,fp)*fpp+s.diff(expr,F)*f
hprime=s.factor(D(h_expr))
hsecond=s.factor(D(hprime))
hsecond_expected=fpp/F-3*f*fp/F**2+2*f**3/F**3
assert s.simplify(hprime-(fp/F-h_expr**2))==0
assert s.simplify(hsecond-hsecond_expected)==0
print("Q_explicit_identity PASS")
print("Q_prime_interval_newton_identity PASS")
print("h_second_requires_only_f_fprime_fsecond_PASS")
print("Q_prime =",Qprime)
print("h_second =",hsecond)
print("STATUS PASS")
