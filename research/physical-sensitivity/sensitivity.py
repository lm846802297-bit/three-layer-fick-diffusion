import numpy as np, math, json, hashlib, platform, os, sys, time
from scipy.optimize import brentq
from pathlib import Path

# Physical model: three layers, source/interface at x=1/2, ideal interfaces.
# State vector (y,p=D y'), left-normalized y(0)=1, p(0)=kappa_L.

def spectrum(params, N=260, dk=0.12):
    D1,D2,D3,z,kL,kR = map(float, params)
    widths=np.array([z,0.5-z,0.5],float)
    Ds=np.array([D1,D2,D3],float)
    if min(Ds)<=0 or not (0<z<0.5) or min(kL,kR)<=0: raise ValueError(params)
    optical=float(np.sum(widths/np.sqrt(Ds)))
    def end(k, ret=False):
        y,p=1.0,kL
        source=None
        for i,(Di,wi) in enumerate(zip(Ds,widths)):
            q=k/math.sqrt(Di); x=q*wi
            c=math.cos(x); s=math.sin(x)
            y,p=c*y+s*p/(Di*q), -Di*q*s*y+c*p
            if i==1: source=y
        val=p+kR*y
        return (val,source,y) if ret else val
    kmax=(N+8)*math.pi/optical
    grid=np.arange(1e-7,kmax+dk,dk)
    vals=np.array([end(k) for k in grid])
    idx=np.where(vals[:-1]*vals[1:]<0)[0]
    roots=[]
    for i in idx:
        roots.append(brentq(end,grid[i],grid[i+1],xtol=2e-13,rtol=1e-14))
        if len(roots)>=N: break
    if len(roots)<N: raise RuntimeError(f"only {len(roots)} roots for N={N}; kmax={kmax}")
    lam=[]; aL=[]; aR=[]
    for k in roots:
        _,ys,y1=end(k,True)
        y,p=1.0,kL; norm=0.0
        for Di,wi in zip(Ds,widths):
            q=k/math.sqrt(Di); A=y; B=p/(Di*q)
            # Integral_0^w (A cos(qx)+B sin(qx))^2 dx
            norm += (A*A+B*B)*wi/2 + (A*A-B*B)*math.sin(2*q*wi)/(4*q) + A*B*(math.sin(q*wi)**2)/q
            c=math.cos(q*wi); s=math.sin(q*wi)
            y,p=c*y+s*p/(Di*q),-Di*q*s*y+c*p
        l=k*k
        lam.append(l)
        aL.append(kL*ys/(l*norm))
        aR.append(kR*ys*y1/(l*norm))
    lam=np.array(lam); aL=np.array(aL); aR=np.array(aR)
    RL=1/kL+z/D1+(0.5-z)/D2
    RR=1/kR+0.5/D3
    ALinf=RR/(RL+RR); ARinf=RL/(RL+RR)
    return lam,aL,aR,ALinf,ARinf

def obs(spec,t):
    lam,aL,aR,ALinf,ARinf=spec
    e=np.exp(-lam*t)
    AL=ALinf-np.dot(aL,e)
    AR=ARinf-np.dot(aR,e)
    jL=np.dot(aL*lam,e); jR=np.dot(aR*lam,e)
    C=AL+AR; Phi=AL/C
    Delta=AL-AR; dDelta=jL-jR
    return dict(AL=AL,AR=AR,C=C,Phi=Phi,jL=jL,jR=jR,Delta=Delta,dDelta=dDelta)

def delta(spec,t):
    o=obs(spec,t); return o['Delta']

def roots_near(spec, centers):
    out=[]
    for c in centers:
        # The certified benchmark roots are simple; a local bracket tracks each branch.
        lo=max(1e-7,c*0.85); hi=c*1.15
        flo=delta(spec,lo); fhi=delta(spec,hi)
        if flo*fhi>0:
            # Expand geometrically but retain the local root branch.
            for fac in [0.7,0.6,0.5,0.4,0.3,1.3,1.5,1.8,2.0]:
                lo=max(1e-8,c*fac); hi=c*(2.0 if fac<1 else fac)
                flo=delta(spec,lo); fhi=delta(spec,hi)
                if flo*fhi<0: break
        if flo*fhi>=0: raise RuntimeError(f"could not bracket root near {c}: {flo}, {fhi}")
        out.append(brentq(lambda t:delta(spec,t),lo,hi,xtol=2e-13,rtol=1e-12))
    return np.array(out)

# Finite-three benchmark with certified crossing brackets from the archived proof.
base=np.array([625.0,100.0/121.0,1.0,0.0868,6.5,6.5])
param_names=['D1','D2','D3','z','kappa_L','kappa_R']
root_centers=np.array([0.013569415,0.0837375085,0.5967649475])
# Sensitivity calculations: centered relative perturbation +/- 1e-4, repeat at 5e-5.
N=260
start=time.time()
base_spec=spectrum(base,N=N)
base_roots=roots_near(base_spec,root_centers)
ops=[0.03,0.10,0.70]
base_obs={t:obs(base_spec,t) for t in ops}

# Modal convergence check for the base at physically informative times.
conv={}
for n in [120,180,260,360]:
    sp=spectrum(base,N=n)
    conv[str(n)]={str(t):obs(sp,t) for t in ops}

sensitivity={}
for hrel in [1e-4,5e-5,5e-6,2.5e-6]:
    rows={}
    for j,name in enumerate(param_names):
        dp=base[j]*hrel
        pp=base.copy(); pm=base.copy(); pp[j]+=dp; pm[j]-=dp
        sp=spectrum(pp,N=N); sm=spectrum(pm,N=N)
        # logarithmic elasticity of positive observables C and Phi
        vals=[]
        for t in ops:
            op=obs(sp,t); om=obs(sm,t); ob=base_obs[t]
            dlnC=(op['C']-om['C'])/(2*hrel*ob['C'])
            dlnPhi=(op['Phi']-om['Phi'])/(2*hrel*ob['Phi'])
            vals.append({'t':t,'E_C':dlnC,'E_Phi':dlnPhi,
                         'dC_dlnp':(op['C']-om['C'])/(2*hrel),
                         'dPhi_dlnp':(op['Phi']-om['Phi'])/(2*hrel)})
        rp=roots_near(sp,base_roots); rm=roots_near(sm,base_roots)
        Er=(rp-rm)/(2*hrel*base_roots)
        rows[name]={'operating_time_sensitivities':vals,'crossing_time_elasticities':Er.tolist(),
                    'crossing_time_derivative_logparam':((rp-rm)/(2*hrel)).tolist()}
    sensitivity[str(hrel)]=rows

# Base output and consistency diagnostics.
result={
 'benchmark':'finite_three_crossings',
 'parameters':dict(zip(param_names,base.tolist())),
 'units':'dimensionless model coordinates; elasticities are invariant under parameter units',
 'N_modes':N,
 'base_roots':base_roots.tolist(),
 'base_observables':{str(t):base_obs[t] for t in ops},
 'modal_convergence':conv,
 'sensitivity_centered_relative_steps':sensitivity,
 'method':'finite differences of the exact spectral-resolvent representation, re-solving the Sturm spectrum at each perturbed parameter; exact static capture split from branch resistances; local root tracking around each certified simple crossing.',
 'runtime_seconds':time.time()-start,
 'environment':{'python':sys.version,'platform':platform.platform(),'processor':platform.processor(),'numpy':np.__version__,'scipy':__import__('scipy').__version__,'cpu_count':os.cpu_count()},
}
text=json.dumps(result,indent=2,sort_keys=True)
Path('/mnt/data/robin_stage2/sensitivity_results.json').write_text(text+'\n')
Path('/mnt/data/robin_stage2/sensitivity_results.sha256').write_text(hashlib.sha256((text+'\n').encode()).hexdigest()+'  sensitivity_results.json\n')
print('BASE ROOTS',base_roots)
print('BASE OBS')
for t in ops: print(t,base_obs[t])
print('CONVERGENCE')
for n,v in conv.items(): print(n, {t:(x['C'],x['Phi']) for t,x in v.items()})
print('ELASTICITIES step 1e-4')
for p,row in sensitivity['0.0001'].items():
 print(p,'E_C',[round(x['E_C'],6) for x in row['operating_time_sensitivities']],
       'E_Phi',[round(x['E_Phi'],6) for x in row['operating_time_sensitivities']],
       'E_roots',[round(x,6) for x in row['crossing_time_elasticities']])
print('STEP CONVERGENCE relative difference')
for p in param_names:
 r1=sensitivity['0.0001'][p];r2=sensitivity['5e-05'][p]
 def rel(a,b): return abs(a-b)/max(1e-10,abs(a),abs(b))
 print(p,'C',max(rel(a['E_C'],b['E_C']) for a,b in zip(r1['operating_time_sensitivities'],r2['operating_time_sensitivities'])),
       'Phi',max(rel(a['E_Phi'],b['E_Phi']) for a,b in zip(r1['operating_time_sensitivities'],r2['operating_time_sensitivities'])),
       'roots',max(rel(a,b) for a,b in zip(r1['crossing_time_elasticities'],r2['crossing_time_elasticities'])))
print('RUNTIME',result['runtime_seconds'])
print('SMALL-STEP ROOT ELASTICITIES')
for p in param_names:
 r5=sensitivity['5e-06'][p]['crossing_time_elasticities']
 r25=sensitivity['2.5e-06'][p]['crossing_time_elasticities']
 print(p,'5e-6', ['%.9f'%x for x in r5], '2.5e-6', ['%.9f'%x for x in r25])
print('ROOT OBSERVABLES')
for t in base_roots:
 print('t=',repr(t),obs(base_spec,t))
