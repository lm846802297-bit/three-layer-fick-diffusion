import runpy
import mpmath as mp
from pathlib import Path

base=runpy.run_path(str(Path(__file__).with_name('robin_spectral_base.py')))
iv=mp.iv
iv.dps=30
mp.mp.dps=60
eta=base['eta']; BX=base['BX']; AZ=base['AZ']; rho=base['rho']
a=base['a']; z=base['z']; N=100

def I(x):
    return iv.mpf(mp.nstr(x,55))

etaI=[I(x) for x in eta[:N]]
BXI=[I(x) for x in BX[:N]]
AZI=[I(x) for x in AZ[:N]]
rhoI=[I(x) for x in rho[:N]]
aI,zI=I(a),I(z)

def C5(t):
    S=[sum(AZI[j]*rhoI[j]**k*iv.exp(-rhoI[j]*t)
           for j in range(N)) for k in range(8)]
    m=[None]+[S[k]/S[0] for k in range(1,8)]
    return (720*m[1]**7-2520*m[1]**5*m[2]+840*m[1]**4*m[3]
      +m[1]**3*(2520*m[2]**2-210*m[4])
      +m[1]**2*(-1260*m[2]*m[3]+42*m[5])
      +m[1]*(-630*m[2]**3+210*m[2]*m[4]+140*m[3]**2-7*m[6])
      +210*m[2]**2*m[3]-21*m[2]*m[5]-35*m[3]*m[4]+m[7])

def h6(t):
    ex=[iv.exp(-etaI[j]*t) for j in range(N)]
    fs=[sum(((-etaI[j])**k)*BXI[j]*ex[j] for j in range(N))
        for k in range(7)]
    F=1-sum(BXI[j]/etaI[j]*ex[j] for j in range(N))
    r=[v/F for v in fs]
    r0,r1,r2,r3,r4,r5,r6=r
    return (720*r0**7-2520*r0**5*r1+840*r0**4*r2
      +r0**3*(2520*r1**2-210*r3)
      +r0**2*(-1260*r1*r2+42*r4)
      +r0*(-630*r1**3+210*r1*r3+140*r2**2-7*r5)
      +210*r1**2*r2-21*r1*r4-35*r2*r3+r6)

def B0():
    S=[sum(AZI[j]*rhoI[j]**k*iv.exp(-rhoI[j]*zI)
           for j in range(N)) for k in range(6)]
    m=[None]+[S[k]/S[0] for k in range(1,6)]
    c3=(m[5]-5*m[1]*m[4]-10*m[2]*m[3]+20*m[1]**2*m[3]
        +30*m[1]*m[2]**2-60*m[1]**3*m[2]+24*m[1]**5)
    ex=[iv.exp(-etaI[j]*aI) for j in range(N)]
    fs=[sum(((-etaI[j])**k)*BXI[j]*ex[j] for j in range(N))
        for k in range(5)]
    F=1-sum(BXI[j]/etaI[j]*ex[j] for j in range(N))
    r=[v/F for v in fs]
    r0,r1,r2,r3,r4=r
    h4=(r4-5*r0*r3-10*r1*r2+20*r0**2*r2+30*r0*r1**2
        -60*r0**3*r1+24*r0**5)
    return -2*c3-2*h4

b0=B0()
print("finite_mode_B0_interval",b0)
for r0s in ('0.00001','0.00005','0.0001','0.0002'):
    r0=mp.mpf(r0s)
    SI=iv.mpf(['0',str(r0)])
    terms=[C5(zI-SI),C5(zI+SI),h6(aI+SI),h6(aI-SI)]
    comp=[abs(v).b for v in terms]
    Mup=iv.mpf([0,0])
    for q in comp:
        Mup += iv.mpf([0,q])
    bound=b0-Mup*I(r0)**2/2
    print('r0',r0s,'M_upper_interval',Mup,
          'Taylor_B_lower_interval',bound,
          'finite_mode_acceptance',float(bound.a)>0)
print("STATUS: finite-mode interval arithmetic with point spectral roots/residues; no root uncertainty or infinite spectral tails enclosed.")
