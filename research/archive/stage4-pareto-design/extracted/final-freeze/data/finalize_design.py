import numpy as np,json,time,sys,platform,hashlib,csv
from scipy.optimize import brentq
from analytic_model import spectrum,obs
BASE=np.array([625.,100/121,1.,.0868,6.5,6.5]); T=.1
# Pareto selection by dense exact transfer-matrix grid over Robin rates.
ks=np.linspace(3.25,13.,31); grid=[]; start=time.time()
for kl in ks:
 for kr in ks:
  p=BASE.copy();p[4]=kl;p[5]=kr;o=obs(spectrum(p,100),T)
  grid.append({'kappa_L':float(kl),'kappa_R':float(kr),**o})
pareto=[a for a in grid if not any(b['C']>=a['C'] and b['Phi']>=a['Phi'] and (b['C']>a['C'] or b['Phi']>a['Phi']) for b in grid)]
pareto=sorted(pareto,key=lambda a:a['Phi'])
# Select continuous frontier at max kappa_L and solve kappa_R for capture floors.
rows=[]
for cmin in [.36,.38,.40,.42,.43]:
 def C_of_kr(kr,N=160):
  p=BASE.copy();p[4]=13.;p[5]=kr
  return obs(spectrum(p,N),T)['C']
 kr=brentq(lambda x:C_of_kr(x)-cmin,3.25,13.,xtol=1e-10)
 p=BASE.copy();p[4]=13.;p[5]=kr
 vals=[]
 for n in [100,160,240,360]: vals.append({'N':n,**obs(spectrum(p,n),T)})
 rows.append({'C_min':cmin,'parameters':dict(zip(['D1','D2','D3','z','kappa_L','kappa_R'],p.tolist())),'validation':vals})
# Robustness around a mid-front design, +/- 1% one variable at a time; 240 modes.
robust_p=np.array(rows[2]['validation'][-2:][0:1] and list(rows[2]['parameters'].values()))
center=obs(spectrum(robust_p,240),T); pert=[]
for j,name in enumerate(['D1','D2','D3','z','kappa_L','kappa_R']):
 for sign in [-1,1]:
  q=robust_p.copy(); q[j]*=1+sign*.01
  if j==3 and not (0<q[j]<.5): continue
  o=obs(spectrum(q,240),T)
  pert.append({'parameter':name,'relative_change':sign*.01,**o,'delta_C':o['C']-center['C'],'delta_Phi':o['Phi']-center['Phi']})
res={'benchmark':dict(zip(['D1','D2','D3','z','kappa_L','kappa_R'],BASE.tolist())),'operation_time':T,'base_observables':obs(spectrum(BASE,360),T),'design_domain':{'D1_D2_D3_fixed':True,'z_fixed':True,'kappa_L':[3.25,13.0],'kappa_R':[3.25,13.0]},'grid_scan':{'points':len(grid),'N_modes':100,'pareto_points':pareto},'capture_floor_frontier':rows,'robustness_mid_frontier_design':{'parameters':dict(zip(['D1','D2','D3','z','kappa_L','kappa_R'],robust_p.tolist())),'center':center,'one_percent_one_at_a_time':pert},'environment':{'python':sys.version,'platform':platform.platform(),'numpy':np.__version__,'scipy':__import__('scipy').__version__},'runtime_seconds':time.time()-start}
txt=json.dumps(res,indent=2);open('/mnt/data/robin_stage5/design_results.json','w').write(txt+'\n');open('/mnt/data/robin_stage5/design_results.sha256','w').write(hashlib.sha256((txt+'\n').encode()).hexdigest()+'  design_results.json\n')
with open('/mnt/data/robin_stage5/pareto_frontier.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['kappa_L','kappa_R','AL','AR','C','Phi']);w.writeheader();w.writerows(pareto)
with open('/mnt/data/robin_stage5/capture_floor_designs.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['C_min','D1','D2','D3','z','kappa_L','kappa_R','C_N360','Phi_N360']);w.writeheader()
 for row in rows:
  p=row['parameters'];v=row['validation'][-1];w.writerow({'C_min':row['C_min'],**p,'C_N360':v['C'],'Phi_N360':v['Phi']})
print('BASE',res['base_observables'])
print('PARETO COUNT',len(pareto),'front minmax',pareto[0],pareto[-1])
for row in rows: print('FLOOR',row['C_min'],row['parameters']['kappa_R'],row['validation'])
print('ROBUST CENTER',center)
for q in pert: print('PERT',q)
print('RUNTIME',res['runtime_seconds'])
