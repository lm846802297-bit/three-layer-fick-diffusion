import numpy as np, mpmath as mp, json, platform, sys, hashlib
from scipy.optimize import brentq
from pathlib import Path
profile=[(0.,1/66,25.),(1/66,.5,.25),(.5,1.,1.)];y=.5
def prop(lam,x0,x1,state):
 u=np.full_like(lam,float(state[0]));v=np.full_like(lam,float(state[1]))
 for lo0,hi0,m in profile:
  lo=max(lo0,x0);hi=min(hi0,x1)
  if hi>lo+1e-14:
   k=np.sqrt(lam*m);z=k*(hi-lo);c=np.cos(z);s=np.sin(z);u,v=c*u+s/k*v,-k*s*u+c*v
 return u,v
def char(kind,lam):
 if kind=='L':return prop(lam,0,y,(1,4))[0]
 u,v=prop(lam,y,1,(0,1));return v+4*u
def roots(kind,n):
 grid=np.linspace(1e-8,1.2e6,700000);v=char(kind,grid);ix=np.flatnonzero(v[:-1]*v[1:]<0)
 if len(ix)<n:raise RuntimeError((kind,len(ix)))
 return np.array([brentq(lambda z:float(char(kind,np.array([z]))[0]),grid[j],grid[j+1],xtol=1e-12,rtol=1e-13) for j in ix[:n]])
mp.mp.dps=35
pairs=[{'name':'negative_minor','t':[.02,.08],'x':[20.,50.]},{'name':'positive_minor','t':[.08,.2],'x':[50.,100.]}]
results=[]
for N in [20,40,60,80,100]:
 ell=roots('L',N);r=roots('R',N);L=[mp.mpf(str(z)) for z in ell];R=[mp.mpf(str(z)) for z in r]
 def psiL(p):return mp.log((1+p/L[0])/(1+p/R[0]))
 def psiR(p):return mp.fsum(mp.log((1+p/R[k])/(1+p/L[k])) for k in range(1,N))
 def F(p):
  a=psiL(p);b=psiR(p);d=b-a
  return mp.e**(-a) if abs(d)<mp.mpf('1e-30') else (mp.e**(-a)-mp.e**(-b))/d
 cache={}
 def H(t,x):
  key=(t,x)
  if key not in cache:cache[key]=mp.invertlaplace(lambda p:p/(p+x)*F(p),mp.mpf(str(t)),method='dehoog')
  return cache[key]
 row={'N':N,'ell_first3':ell[:3].tolist(),'r_first3':r[:3].tolist(),'minors':[]}
 for q in pairs:
  t1,t2=q['t'];x1,x2=q['x'];M=[[H(t1,x1),H(t1,x2)],[H(t2,x1),H(t2,x2)]]
  det=M[0][0]*M[1][1]-M[0][1]*M[1][0]
  row['minors'].append({'name':q['name'],'matrix':[[float(v) for v in z] for z in M],'determinant':float(det)})
 results.append(row)
out={'status':'finite-mode convergence check; high-precision de Hoog inversion; not a rigorous infinite-spectrum enclosure','environment':{'python':sys.version,'platform':platform.platform(),'processor':next((q.split(':',1)[1].strip() for q in Path('/proc/cpuinfo').read_text().splitlines() if q.startswith('model name')),platform.processor()),'numpy':np.__version__,'scipy':__import__('scipy').__version__,'mpmath':mp.__version__,'dps':mp.mp.dps},'input':{'profile':profile,'source':y,'Robin':[4.,4.],'mode_counts':[20,40,60,80,100],'minors':pairs},'results':results}
out['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
out['input_sha256']=hashlib.sha256(json.dumps(out['input'],sort_keys=True).encode()).hexdigest()
Path(__file__).with_name('convergence_results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(results,indent=2))
print('source_sha256',out['source_sha256'])
print('input_sha256',out['input_sha256'])
