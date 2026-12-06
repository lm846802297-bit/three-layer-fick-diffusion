from mpmath import iv
import os
iv.dps = 55
I = iv.mpf
kap = I([os.environ["KLO"], os.environ["KHI"]])
l, n = I(5)/66, I(8)/33

def data(q):
    S = lambda x: (iv.exp(x)+iv.exp(-x))/2
    H = lambda x: (iv.exp(x)-iv.exp(-x))/2
    C, S1 = S(l*q), H(l*q)
    c, s = S(n*q), H(n*q)
    U, V = S(q/2), H(q/2)
    y = C + I(4)/5/q*S1
    z = 5*S1 + 4/q*C
    L, BL = c*y+2*s*z, s*y/2+c*z
    R, BR = U+kap/q*V, V+kap/q*U
    return L, R, L*BR+R*BL

Q, h, M, t = 16, I(1)/4, 400, I(".07")
Y = (M+1)*h
val = I(0)
for j in range(M+1):
    q = iv.mpc(Q, j*h)
    p = q*q
    L, R, D = data(q)
    weight = (1 if j == 0 else 2)*2*h/iv.pi
    val += (weight*iv.exp(p*t)*(4*R-kap*L)/(q*q*D)).real

# On Re(q)>=8, the transfer bounds give |L/D|<=9 exp(-7 Re(q)/22)
# and |R/D|<=9 exp(-Re(q)/2). C=100 safely bounds the combined numerator.
A, d, C = 8, I(7)/22, I(100)
low, high = Q-A, Q+A
U = C*iv.exp(t*high**2-d*low)*iv.sqrt(iv.pi/t)
r = iv.exp(-2*iv.pi*A/h)
alias = 2*U*r/(1-r)
ratio = iv.exp(-t*(2*Y*h+h*h))
tail = 2*h*C*iv.exp(t*Q**2-d*Q-t*Y**2)/(1-ratio)
err = alias+tail
out = val+I([-err.b, err.b])
print("quadrature", val)
print("alias", alias, "tail", tail)
print("Delta(0.07) enclosure", out)
assert out.b < 0
print("PASS Delta(0.07)<0")
