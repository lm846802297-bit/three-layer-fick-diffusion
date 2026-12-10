import csv,hashlib,json,sys,platform,time,os
from pathlib import Path
import numpy as np, scipy
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from functools import lru_cache
from analytic_model import spectrum, obs

cfg=json.loads(Path('input.json').read_text()); low,high=cfg['kappa_bounds']; T=np.array(cfg['times'])
base=[*cfg['D'],cfg['z']]; N=cfg['spectral_modes']; nv=cfg['validation_spectral_modes']
def params(k): return [*base,high,float(k)]
@lru_cache(None)
def spec(k,n=N): return spectrum(params(k),n)
def out(k,t,n=N): return obs(spec(float(k),n),t)
def crossing_time(k,c): return brentq(lambda t:out(k,t)['C']-c,1e-3,2.0,xtol=cfg['capture_floor_root_xtol'])
def frontier(k,t): return dict(t=float(t),kappa_L=high,kappa_R=float(k),**out(k,t))

# Independent spatial node-volume scheme, positive common edge fluxes:
# mass_j * du_j/dt = g_j(u_(j+1)-u_j)+g_(j-1)(u_(j-1)-u_j)-sink_j*u_j.
# Source at the interface node is an exact unit atom; mass_j is the dual-cell length.
# Integrate the semidiscrete ODE by symmetric tridiagonal diagonalization, not continuum roots.
def spatial(k,n,times):
    D1,D2,D3,z,kl,kr=params(k)
    h=np.repeat(np.array([z,.5-z,.5])/n,n)
    g=np.repeat([D1,D2,D3],n)/h
    m=np.r_[h[0],h[:-1]+h[1:],h[-1]]/2
    K=np.r_[g[0]+kl,g[:-1]+g[1:],g[-1]+kr]
    lam,v=eigh_tridiagonal(K/m,-g/np.sqrt(m[:-1]*m[1:]),lapack_driver='stebz',tol=1e-13)
    assert lam[0]>0
    init=v[2*n,:]/np.sqrt(m[2*n])
    # Discrete harmonic left allocation from series resistance, with exact endpoint resistors.
    reff=1/kl+np.sum(1/g)+1/kr
    L=1-(1/kl+np.r_[0,np.cumsum(1/g)])/reff
    alinf=L[2*n]; arinf=1-alinf
    ol=(np.sqrt(m)*L)@v; oran=(np.sqrt(m)*(1-L))@v; oS=np.sqrt(m)@v
    result=[]
    for t in times:
        w=init*np.exp(-lam*t)
        al=alinf-ol@w; ar=arinf-oran@w; C=al+ar; S=oS@w
        integ=init*(-np.expm1(-lam*t))/lam
        al2=kl/np.sqrt(m[0])*(v[0,:]@integ); ar2=kr/np.sqrt(m[-1])*(v[-1,:]@integ)
        result.append(dict(AL=float(al),AR=float(ar),C=float(C),Phi=float(al/C),mass_residual=float(abs(C+S-1)),boundary_integral_residual=float(max(abs(al-al2),abs(ar-ar2)))))
    return result

def dumpcsv(path,rows):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def main():
    start=time.monotonic()
    prev=list(csv.DictReader(open('stage4_reference.csv')))
    # Spectra are cached by rate, and Stage 4's frontier table is reused for t=0.1.
    rates=np.linspace(low,high,cfg['frontier_nodes'])
    sweeps=[]; max_ref=0.
    for t in T:
        if t==0.1:
            rows=[dict(t=float(t),**{k:float(v) for k,v in q.items()}) for q in prev]
            rows.sort(key=lambda q:q['kappa_R'])
            for j in [0,len(rows)//2,len(rows)-1]:
                a=rows[j]; b=out(a['kappa_R'],t); max_ref=max(max_ref,*(abs(a[f]-b[f]) for f in ['AL','AR','C','Phi']))
        else: rows=[frontier(k,t) for k in rates]
        assert len(rows)==len(rates) and np.all(np.diff([q['C'] for q in rows])>0) and np.all(np.diff([q['Phi'] for q in rows])<0)
        assert all(q['AL']>0 and q['AR']>0 and 0<q['C']<1 for q in rows)
        sweeps.extend(rows)
    designs=[]; check=[]
    for t in T:
        l=out(low,t); u=out(high,t)
        check.extend([(low,t),(high,t)])
        for c in cfg['capture_floors']:
            if c>u['C']: k=None; state='infeasible'
            elif c<=l['C']: k=low; state='left_share_endpoint'
            else:
                k=brentq(lambda x:out(x,t)['C']-c,low,high,xtol=cfg['capture_floor_root_xtol']); state='active_capture_floor'
                assert abs(out(k,t)['C']-c)<3e-11
                check.append((k,t))
            alg=out(k,t) if k is not None else {'C':None,'Phi':None}
            designs.append(dict(t=float(t),capture_floor=c,state=state,kappa_L=high if k is not None else None,kappa_R=k,C=alg['C'],Phi=alg['Phi'],maximum_feasible_capture=u['C']))
    transitions=[dict(capture_floor=c,feasibility_time=crossing_time(high,c),time_floor_stops_binding=crossing_time(low,c)) for c in cfg['capture_floors']]
    for q in transitions:
        check.extend([(high,q['feasibility_time']),(low,q['time_floor_stops_binding'])])
    checks=[]
    for k in sorted({k for k,t in check}):
        ts=sorted({t for x,t in check if x==k})
        vals=[spatial(k,n,ts) for n in cfg['validation_mesh_edges_per_layer']]
        for j,t in enumerate(ts):
            p=out(k,t); ref=out(k,t,nv)
            meshes=[dict(n=n,**v[j]) for n,v in zip(cfg['validation_mesh_edges_per_layer'],vals)]
            if t==T[0]:
                meshes.extend(dict(n=n,**spatial(k,n,[t])[0]) for n in cfg['early_time_extra_mesh_edges_per_layer'])
            checks.append(dict(kappa_R=k,t=float(t),continuum=p,spectral_refined=ref,spatial=meshes))
    quantities=['AL','AR','C','Phi']
    mx=max(abs(x['continuum'][f]-x['spatial'][-1][f]) for x in checks for f in quantities)
    sh=max(abs(x['spatial'][-2][f]-x['spatial'][-1][f]) for x in checks for f in quantities)
    nominal=max(abs(x['continuum'][f]-x['spectral_refined'][f]) for x in checks for f in quantities)
    mass=max(v['mass_residual'] for x in checks for v in x['spatial'])
    disflux=max(v['boundary_integral_residual'] for x in checks for v in x['spatial'])
    assert mx<cfg['tolerance_independent_absolute'] and sh<cfg['tolerance_independent_mesh_shift'],(mx,sh)
    assert nominal<cfg['tolerance_spectral_and_stage4'] and max_ref<cfg['tolerance_spectral_and_stage4'],(nominal,max_ref)
    assert mass<cfg['tolerance_mass_balance'] and disflux<1e-6,(mass,disflux)
    dumpcsv('frontier.csv',sweeps); dumpcsv('capture_floor.csv',designs); dumpcsv('threshold_times.csv',transitions)
    sha=lambda f:hashlib.sha256(Path(f).read_bytes()).hexdigest()
    env=dict(python=sys.version,numpy=np.__version__,scipy=scipy.__version__,platform=platform.platform(),machine=platform.machine(),cpu=os.cpu_count(),blas_threads=1)
    report=dict(input=cfg,source_hashes={f:sha(f) for f in ['analytic_model.py','stage4_reference.csv','input.json','stage5.py']},environment=env,elapsed_s=time.monotonic()-start,validation=dict(n=len(checks),max_spectral_delta=nominal,max_stage4_delta=max_ref,max_independent_abs=mx,max_mesh_shift=sh,max_mass_residual=mass,max_discrete_boundary_integral_residual=disflux,checks=checks))
    Path('validation.json').write_text(json.dumps(report,indent=2)+'\n')
    for i in range(0,len(sweeps),len(rates)):
        print('endpoints:',sweeps[i],sweeps[i+len(rates)-1])
    print('thresholds:',transitions)
    print('validation:',{k:v for k,v in report['validation'].items() if k!='checks'})
if __name__=='__main__': main()
