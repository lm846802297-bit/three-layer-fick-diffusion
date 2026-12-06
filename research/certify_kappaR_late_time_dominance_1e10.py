from mpmath import iv
import os
iv.dps = 60
I = iv.mpf
klo, khi = I(os.environ["KLO"]), I(os.environ["KHI"])
lam1 = I([
    "5.85153416379512624417847029921421056435542404544276652613889",
    "5.85153416388412761673750805804488419124332099978934204049587"
])
lam2 = I([
    "15.8011230645988928422394745011929881947597595",
    "15.8011230646907728080536851478583361789700233"
])
b = I([
    "20.9567972005956368766246493739825182688038917",
    "20.9567972009685601897732412870979670461197457"
])
a1 = I([
    "0.0836001179739111502783842721606692383974319473508229505794408",
    "0.0836001180395094324603639126641553066270013097815062016137031"
])

def dinf(k):
    return (1/k+I(".5")-I(".75"))/(1/k+I(".5")+I(".75"))

dlo, dhi = dinf(klo), dinf(khi)
print("d_infinity at kappa_R endpoints:", dlo, dhi)

# Trace estimate: ||phi_n||_infinity^2 <= 1+4 sqrt(lambda_n).
# Thus |a_n| <= (4+kappa_R)(1+4 sqrt(lambda_n))/lambda_n < 15.
coefficient_bound = I(15)

first_lower = lam1.b*a1.a*iv.exp(-lam1.b)
terms = [lam2.a*iv.exp(-lam2.a), b.a*iv.exp(-b.a)]
for n in range(4, 31):
    x = I("2.4")*(n-1)**2
    terms.append(x*iv.exp(-x))
ratio = I(16)/9*iv.exp(-I("2.4")*7)
remainder = terms[-1]*ratio/(1-ratio)
tail_upper = coefficient_bound*(sum(terms)+remainder)
print("first-mode derivative lower bound at t=1:", first_lower)
print("all higher-mode derivative upper bound at t=1:", tail_upper)
print("uniform positive derivative margin:", first_lower-tail_upper)
assert first_lower.a > tail_upper.b

# Delta(1) is negative, so the second root on d_infinity>0 lies after t=1.
a1_exp = a1.a*iv.exp(-lam1.b)
value_tail = coefficient_bound*(
    iv.exp(-lam2.a)+iv.exp(-b.a)
    +sum(iv.exp(-I("2.4")*(n-1)**2) for n in range(4, 31))
    +iv.exp(-I("2.4")*30**2)*ratio/(1-ratio)
)
dinf_max = max(dlo.b, dhi.b)
Delta1_upper = dinf_max-a1_exp+value_tail
print("Delta(1) upper bound:", Delta1_upper)
assert Delta1_upper < 0

print("lambda1 inverse interval:", 1/lam1)
print("24 a1 interval:", 24*a1)
print("leading late-root estimates, delta_kappa=4-kappa_R:")
for eps in ("1e-12", "1e-13", "1e-14", "1e-15"):
    x = I(eps)
    t2 = (1/lam1)*iv.log(24*a1/x)
    print(eps, t2)
print("PASS: Delta prime >0 for every t>=1; Delta(1)<0.")
