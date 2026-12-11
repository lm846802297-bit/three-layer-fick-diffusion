import numpy as np, json, sys, platform, os, time, csv
from pathlib import Path
from spectral_model import PARAMS, PNAMES, OPS, build_modes, form_matrix, observable, finite_difference
N=500; HREL=2e-5; start=time.time(); m=build_modes(PARAMS,N=N,ng=512); lam=m['lam']; M=len(lam)
def kernel(t):
    f=(1-np.exp(-lam*t))/lam; lm=lam[:,None]; ln=lam[None,:]; den=lm-ln
    K=np.empty((M,M)); mask=np.abs(den)>1e-12*np.maximum(lm,ln)
    K[mask]=((f[None,:]-f[:,None])[mask]/den[mask])
    np.fill_diagonal(K,(1-(1+lam*t)*np.exp(-lam*t))/lam**2)
    return K
phi0=m['phi0']; phi1=m['phi1']; phis=m['phis']; kL=PARAMS[4]; kR=PARAMS[5]
rows=[]; all_results={}
for j,name in enumerate(PNAMES):
    V=form_matrix(m,j); dlam=np.diag(V); pp,pm=finite_difference(PARAMS,j,HREL,N)
    fdlam=(pp['lam']-pm['lam'])/(2*HREL*PARAMS[j])
    hf_rel=np.abs(dlam[:20]-fdlam[:20])/np.maximum(np.abs(fdlam[:20]),1e-12); dObs=[]
    for t in OPS:
        K=kernel(t); f=(1-np.exp(-lam*t))/lam
        exL=np.dot(phis*phi0,f) if j==4 else 0.; exR=np.dot(phis*phi1,f) if j==5 else 0.
        duL=-kL*np.sum(phi0[:,None]*V*phis[None,:]*K)+exL
        duR=-kR*np.sum(phi1[:,None]*V*phis[None,:]*K)+exR
        duC=duL+duR; ob=observable(m,t); duPhi=(duL*ob['C']-ob['AL']*duC)/ob['C']**2
        op=observable(pp,t); om=observable(pm,t)
        fdL=(op['AL']-om['AL'])/(2*HREL*PARAMS[j]); fdR=(op['AR']-om['AR'])/(2*HREL*PARAMS[j])
        fdC=(op['C']-om['C'])/(2*HREL*PARAMS[j]); fdPhi=(op['Phi']-om['Phi'])/(2*HREL*PARAMS[j])
        dObs.append(dict(t=t,dAL_Duhamel=float(duL),dAL_FD=float(fdL),dAR_Duhamel=float(duR),dAR_FD=float(fdR),
                         dC_Duhamel=float(duC),dC_FD=float(fdC),dPhi_Duhamel=float(duPhi),dPhi_FD=float(fdPhi)))
    elast=[float(PARAMS[j]*dlam[n]/lam[n]) for n in range(3)]
    all_results[name]=dict(HF_dlambda_first3=dlam[:3].tolist(),HF_eigenvalue_elasticities_first3=elast,
                           HF_vs_FD_max_relative_error_first20=float(np.max(hf_rel)),Duhamel_vs_FD=dObs)
    for n in range(3):
        rows.append(dict(parameter=name,mode=n+1,lambda_=float(lam[n]),d_lambda_d_parameter=float(dlam[n]),
                         eigenvalue_elasticity=elast[n],HF_FD_relative_error=float(hf_rel[n])))
result=dict(benchmark='finite_three_crossings',parameters=dict(zip(PNAMES,PARAMS.tolist())),N_modes=N,
            quadrature_points_per_layer=512,finite_difference_relative_step=HREL,operating_times=OPS,
            HF_and_Duhamel=all_results,environment=dict(python=sys.version,platform=platform.platform(),
            processor=platform.processor(),numpy=np.__version__,scipy=__import__('scipy').__version__,cpu_count=os.cpu_count()),
            runtime_seconds=time.time()-start)
Path('hf_duhamel_results.json').write_text(json.dumps(result,indent=2)+'\\n')
with open('hf_eigenvalue_elasticities.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print('HF max relative errors', {k:v['HF_vs_FD_max_relative_error_first20'] for k,v in all_results.items()})
