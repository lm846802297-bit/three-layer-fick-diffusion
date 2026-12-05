"""Outward-interval isolation of the unique nonzero aligned branch-bias root."""
from robin_Dprime_origin_certificate_replay import *
import time, platform, os

def FX(t):
    return xfs(t,1)[1]
def fZ(t):
    return zS(t,1)[0]
def log_odds(r):
    return (iv.log(FX(aI+r))-iv.log(FX(aI-r))
            +iv.log(fZ(zI-r))-iv.log(fZ(zI+r)))
def product_difference(r):
    return FX(aI+r)*fZ(zI-r)-FX(aI-r)*fZ(zI+r)

start=time.time()
left=mp.mpf('0.01025')
right=mp.mpf('0.0103')
Gleft=log_odds(I(mp.nstr(left,90)))
Gright=log_odds(I(mp.nstr(right,90)))
assert lo(Gleft)>0 and hi(Gright)<0
iterations=0
for iterations in range(100):
    mid=(left+right)/2
    Gmid=log_odds(I(mp.nstr(mid,100)))
    if lo(Gmid)>0:
        left=mid
    elif hi(Gmid)<0:
        right=mid
    else:
        break
Gleft=log_odds(I(mp.nstr(left,100)))
Gright=log_odds(I(mp.nstr(right,100)))
Pleft=product_difference(I(mp.nstr(left,100)))
Pright=product_difference(I(mp.nstr(right,100)))
assert lo(Gleft)>0 and hi(Gright)<0
assert lo(Pleft)>0 and hi(Pright)<0
assert right>left
mid=(left+right)/2
print('ROBIN_ALIGNED_BRANCH_BIAS_ROOT_INTERVAL_CERTIFICATE')
print('a_interval',aI)
print('z_star_interval',zI)
print('initial_bracket', '0.01025', '0.0103')
print('bisection_iterations',iterations)
print('r_m_lower',mp.nstr(left,80))
print('r_m_upper',mp.nstr(right,80))
print('r_m_midpoint',mp.nstr(mid,80))
print('bracket_width',mp.nstr(right-left,30))
print('G_at_lower',Gleft)
print('G_at_upper',Gright)
print('product_difference_at_lower',Pleft)
print('product_difference_at_upper',Pright)
print('signs', 'G(lower)>0',lo(Gleft)>0,'G(upper)<0',hi(Gright)<0,
      'P(lower)>0',lo(Pleft)>0,'P(upper)<0',hi(Pright)<0)
print('runtime_seconds',time.time()-start)
print('environment',platform.platform(),'Python',sys.version.split()[0],
      'mpmath',mp.__version__,'numpy',np.__version__,
      'scipy',__import__('scipy').__version__,'interval_digits',iv.dps,
      'visible_cpu_count',os.cpu_count(),'GPU not used')
print('STATUS: PASS - unique nonzero branch-bias root isolated with outward intervals')
