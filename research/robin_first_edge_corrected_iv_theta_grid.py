import importlib.util
from fractions import Fraction
from mpmath import mp
from scipy.optimize import brentq
from pathlib import Path
mp.dps=70

def load(name,path):
 s=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
HERE=Path(__file__).resolve().parent
M=load('first_edge_mp',str(HERE/'robin_first_edge_corrected_mp_diagnostic.py'))
V=load('first_edge_iv32',str(HERE/'robin_first_edge_corrected_iv_endpoint.py'))
iv=V.iv
rows=[]
for i in range(11):
 th=mp.mpf(i)/10
 guess=mp.mpf('.010687')+th*mp.mpf('.007004')
 def qfun(tt):
  u=(M.DX+th*M.DELTA)/(2*mp.sqrt(tt))
  return M.normalized(th,u,True)[0]
 root=brentq(lambda x: float(qfun(mp.mpf(str(x)))),float(guess-mp.mpf('.0003')),float(guess+mp.mpf('.0003')),xtol=1e-14)
 ths=str(Fraction(i,10)); eps=mp.mpf('1e-10')
 th_iv=iv.mpf([ths,ths]); t_iv=iv.mpf([str(root-eps),str(root+eps)])
 u_iv=(V.DX+th_iv*V.DELTA)/(2*iv.sqrt(t_iv))
 S,dlogtS,dthetaS=V.normalized(th_iv,u_iv,True)
 contains_zero=(S.a<=0 and S.b>=0)
 assert contains_zero,(i,root,S)
 assert dlogtS.b<0,(i,root,dlogtS)
 assert dthetaS.a>0,(i,root,dthetaS)
 slope=-t_iv*dthetaS/dlogtS
 assert slope.a>0
 rows.append((float(th),root,float(dlogtS.a),float(dlogtS.b),float(dthetaS.a),float(dthetaS.b),float(slope.a),float(slope.b)))
 print(i, f'theta={float(th):.2f}', f'te={root:.12f}', f'dlogtS=[{float(dlogtS.a):.6g},{float(dlogtS.b):.6g}]', f'dthetaS=[{float(dthetaS.a):.6g},{float(dthetaS.b):.6g}]', f'theta_slope=[{float(slope.a):.6g},{float(slope.b):.6g}]')
print('PASS: 11 pointwise theta boxes; S zero bracketed, dlogtS<0, dthetaS>0.')
print('root range',min(r[1] for r in rows),max(r[1] for r in rows))
print('dlogtS global sampled enclosure',min(r[2] for r in rows),max(r[3] for r in rows))
print('dthetaS global sampled enclosure',min(r[4] for r in rows),max(r[5] for r in rows))
print('dt_e/dtheta global sampled enclosure',min(r[6] for r in rows),max(r[7] for r in rows))
