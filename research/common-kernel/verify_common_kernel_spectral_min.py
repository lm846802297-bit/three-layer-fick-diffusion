#!/usr/bin/env python3
"""Reproduce transfer-matrix spectra and independent P1 FEM convergence."""
import json, hashlib, platform, sys
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import brentq
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import eigsh

ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/"input.json").read_text())
prof=[(z["left"],z["right"],z["m"]) for z in cfg["speed_density"]]
y=float(cfg["source"]); a=float(cfg["robin_left"]); b=float(cfg["robin_right"])

def trans(h,m,lam):
    k=np.sqrt(np.maximum(lam*m,1e-300)); z=k*h
    c=np.cos(z); s=np.sin(z)
    return c,s/k,-k*s,c

def prop(x0,x1,lam,state):
    u=np.full_like(lam,float(state[0])); v=np.full_like(lam,float(state[1]))
    for l,r,m in prof:
        lo=max(l,x0); hi=min(r,x1)
        if hi>lo+1e-14:
            c,A,B,d=trans(hi-lo,m,lam); u,v=c*u+A*v,B*u+d*v
    return u,v

def roots(x0,x1,state,terminal,n):
    grid=np.linspace(1e-9,float(cfg["transfer_max_lambda"]),int(cfg["transfer_grid_points"]))
    u,v=prop(x0,x1,grid,state); vals=terminal(u,v)
    ix=np.flatnonzero(vals[:-1]*vals[1:]<0)
    def f(q):
        u,v=prop(x0,x1,np.array([q]),state); return float(terminal(u,v)[0])
    if len(ix)<n: raise RuntimeError("Insufficient sign-changing brackets")
    return np.array([brentq(f,grid[k],grid[k+1],xtol=1e-12) for k in ix[:n]])

N=int(cfg["spectral_modes"])
lam=roots(0,1,[1,a],lambda u,v:v+b*u,N)
ell=roots(0,y,[1,a],lambda u,v:u,N)
rr=roots(y,1,[0,1],lambda u,v:v+b*u,N)
mu=np.minimum(ell,rr)

def m_at(x):
    for l,r,m in prof:
        if l-1e-12<=x<=r+1e-12:return m
    raise ValueError(x)

def fem(x0,x1,bc0,bc1,nper,modes=3):
    pts=sorted(set([x0,x1]+[z["left"] for z in cfg["speed_density"] if x0<z["left"]<x1]+[z["right"] for z in cfg["speed_density"] if x0<z["right"]<x1]))
    xs=[]
    for l,r in zip(pts[:-1],pts[1:]):
        n=max(3,int(round(nper*(r-l)/(x1-x0))))
        xs.extend(np.linspace(l,r,n+1)[:-1])
    xs.append(x1); xs=np.asarray(xs); n=len(xs)
    K=lil_matrix((n,n)); M=lil_matrix((n,n))
    for i in range(n-1):
        h=xs[i+1]-xs[i]; m=m_at((xs[i]+xs[i+1])/2)
        ke=np.array([[1.,-1.],[-1.,1.]])/h
        me=m*h/6*np.array([[2.,1.],[1.,2.]])
        for j in range(2):
            for k in range(2):
                K[i+j,i+k]+=ke[j,k]; M[i+j,i+k]+=me[j,k]
    if bc0[0]=="R": K[0,0]+=bc0[1]
    if bc1[0]=="R": K[-1,-1]+=bc1[1]
    keep=np.arange(n)
    if bc0[0]=="D": keep=keep[1:]
    if bc1[0]=="D": keep=keep[:-1]
    vals=eigsh(K.tocsr()[keep,:][:,keep],k=modes,M=M.tocsr()[keep,:][:,keep],sigma=0,which="LM",return_eigenvectors=False,tol=1e-10)
    return np.sort(vals)

cases={"full":((0,1),("R",a),("R",b),lam[:3]),"left":((0,y),("R",a),("D",0),ell[:3]),"right":((y,1),("D",0),("R",b),rr[:3])}
femout={}
for nper in cfg["fem_mesh_sizes"]:
    femout[str(nper)]={}
    for name,(interval,bc0,bc1,ref) in cases.items():
        val=fem(*interval,bc0,bc1,nper)
        femout[str(nper)][name]={"eigenvalues":val.tolist(),"max_abs_error_vs_transfer":float(np.max(np.abs(val-ref)))}

SL=sum((r-l)*np.sqrt(m) for l,r,m in prof if r<=y+1e-14)
SR=sum((r-l)*np.sqrt(m) for l,r,m in prof if l>=y-1e-14)
source_hash=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
input_hash=hashlib.sha256((ROOT/"input.json").read_bytes()).hexdigest()
out={"environment":{"python":sys.version,"platform":platform.platform(),"cpu":platform.processor(),"numpy":np.__version__,"scipy":scipy.__version__},
"input_sha256":input_hash,"source_sha256":source_hash,
"spectra":{"lambda":lam.tolist(),"ell":ell.tolist(),"r":rr.tolist(),"mu":mu.tolist(),"lambda_over_mu":(lam/mu).tolist()},
"weyl":{"optical_left":SL,"optical_right":SR,"optical_total":SL+SR,"limit_lambda_over_mu":(max(SL,SR)/(SL+SR))**2},
"fem":femout,
"checks":{"lambda_le_ell":bool(np.all(lam<=ell)),"lambda_le_r":bool(np.all(lam<=rr)),"mu_increasing":bool(np.all(np.diff(mu)>0)),"ell_r_cross_between_modes_1_2":bool((ell[0]-rr[0])*(ell[1]-rr[1])<0),
"fem_refinement_decreases":all(femout[str(cfg["fem_mesh_sizes"][i+1])][name]["max_abs_error_vs_transfer"]<femout[str(cfg["fem_mesh_sizes"][i])][name]["max_abs_error_vs_transfer"] for i in range(len(cfg["fem_mesh_sizes"])-1) for name in cases)}}
(ROOT/"results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out["checks"],indent=2))
print("input_sha256",input_hash)
print("source_sha256",source_hash)
