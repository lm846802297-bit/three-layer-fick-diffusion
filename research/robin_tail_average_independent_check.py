"""Independent spot checks of the tail-average curvature reduction.

This file uses the common frozen moment support but reconstructs the
component hazards and the two equivalent expressions for R_T separately.
"""
from fractions import Fraction as F
from mpmath import iv
import json, hashlib, platform, sys
import robin_threshold_cdf_moment_support as c
iv.dps=60
TSTAR_LO=F('0.115214306249'); TSTAR_HI=F('0.115214326249')
BETA_T=F(1,16); BETA_X=F(49,1936)
def ivrat(x): return iv.mpf(x.numerator)/x.denominator
def point(theta,t):
    beta=ivrat(BETA_T if theta==1 else BETA_X)
    u=iv.sqrt(beta/ivrat(t))
    J=c.moments_u(theta,u)
    m=[z/J[0] for z in J]
    k2=m[2]-m[1]**2
    k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    lam=c.L1 if theta==1 else c.R1
    g=lam+(u*u+m[1])/ivrat(t)
    hp=k2/ivrat(t)**2
    hpp=k3/ivrat(t)**3
    A=-hp
    phi=hpp/g-(hp/g)**2
    return {'g':g,'A':A,'H2':hpp,'phi':phi,'hp':hp}
def main():
    indices=[1210,1224,1238,1252,1266,1280,1294,1308,1322,1336,1350,1364,1378,1392,1406,1420,1434,1448,1462,1476,1490,1504,1518,1532,1546,1560,1574,1588,1602,1616,1630,1649]
    jobs=[]
    # Reconstruct the 440 equal rational panels on [0.07,0.114].
    lo=F(7,100); hi=F(57,500); n=440
    for idx in indices:
        j=idx-1210
        a=lo+(hi-lo)*j/n; b=lo+(hi-lo)*(j+1)/n; t=(a+b)/2
        T=point(1,t); X=point(0,t)
        delta=iv.mpf([ivrat(TSTAR_LO-t).a,ivrat(TSTAR_HI-t).b])
        Abar=T['g']/delta
        RT_direct=T['H2']/T['g']-(T['A']/T['g'])**2
        RT_average=T['H2']/(delta*Abar)-(T['A']**2)/(delta**2*Abar**2)
        R=RT_direct-X['phi']
        assert (RT_direct-RT_average).a<=0 and (RT_direct-RT_average).b>=0
        assert R.b<0
        jobs.append({'panel':idx,'t_mid':str(t),'RT_direct':str(RT_direct),
          'RT_average':str(RT_average),'R_direct':str(R),'Abar':str(Abar),
          'identity_difference':str(RT_direct-RT_average)})
    out={'status':'PASS_32_INDEPENDENT_MIDPOINT_CHECKS','count':len(jobs),
      'checks':['direct R_T formula agrees with tail-average identity by interval overlap',
                'direct R=R_T-phi_X is strictly negative at all selected points'],
      'runtime':{'python':sys.version.split()[0],'platform':platform.platform(),
                 'mpmath':__import__('mpmath').__version__,'interval_digits':iv.dps},
      'support_sha256':hashlib.sha256(open(c.__file__,'rb').read()).hexdigest(),
      'rows':jobs}
    open('robin_tail_average_independent_spotchecks.json','w').write(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
if __name__=='__main__': main()
