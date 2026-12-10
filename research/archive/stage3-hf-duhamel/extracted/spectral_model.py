import numpy as np, math
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

PARAMS=np.array([625.0,100.0/121.0,1.0,0.0868,6.5,6.5])
PNAMES=['D1','D2','D3','z','kappa_L','kappa_R']
OPS=[0.03,0.1,0.7]

def build_modes(par,N=260,dk=0.12,ng=160):
    D1,D2,D3,z,kL,kR=map(float,par); Ds=np.array([D1,D2,D3]); ws=np.array([z,.5-z,.5])
    optical=np.sum(ws/np.sqrt(Ds))
    def end(k):
        y,p=1.,kL; ys=None
        for i,(D,w) in enumerate(zip(Ds,ws)):
            q=k/math.sqrt(D); c=math.cos(q*w); s=math.sin(q*w)
            y,p=c*y+s*p/(D*q),-D*q*s*y+c*p
            if i==1: ys=y
        return p+kR*y
    kmax=(N+8)*math.pi/optical; grid=np.arange(1e-7,kmax+dk,dk)
    vals=np.array([end(k) for k in grid]); idx=np.where(vals[:-1]*vals[1:]<0)[0]; roots=[]
    for i in idx:
        roots.append(brentq(end,grid[i],grid[i+1],xtol=2e-13,rtol=1e-14))
        if len(roots)>=N: break
    if len(roots)<N: raise RuntimeError(f'only {len(roots)} roots')
    gx,gw=leggauss(ng); xs=[]; xws=[]
    for left,w in zip(np.r_[0,np.cumsum(ws)[:-1]],ws):
        xs.append(left+(gx+1)*w/2); xws.append(gw*w/2)
    xs=np.concatenate(xs); xws=np.concatenate(xws)
    layer_ids=np.concatenate([np.full(ng,i,dtype=int) for i in range(3)])
    def eval_y(k,x):
        x=np.asarray(x,dtype=float); yy=np.empty_like(x); deriv=np.empty_like(x)
        for ii,xx in enumerate(x):
            y=1.; p=kL; left=0.
            for Di,wi in zip(Ds,ws):
                dx=min(max(float(xx)-left,0.),float(wi)); q=k/math.sqrt(Di)
                c=math.cos(q*dx); sn=math.sin(q*dx)
                y,p=c*y+sn*p/(Di*q),-Di*q*sn*y+c*p
                if xx<=left+wi+1e-13:
                    yy[ii]=y; deriv[ii]=p/Di; break
                left+=wi
            else: yy[ii]=y; deriv[ii]=p/Ds[-1]
        return yy,deriv
    M=len(roots); Y=np.empty((M,len(xs))); Yp=np.empty_like(Y); norms=np.empty(M)
    Y0=np.ones(M); Y1=np.empty(M); Ys=np.empty(M); fluxz=np.empty(M)
    for n,k in enumerate(roots):
        yy,pp=eval_y(k,xs); Y[n]=yy; Yp[n]=pp; norms[n]=np.dot(xws,yy*yy)
        Y1[n]=eval_y(k,np.array([1.]))[0][0]; Ys[n]=eval_y(k,np.array([.5]))[0][0]
        pz=eval_y(k,np.array([z-1e-12]))[1][0]; fluxz[n]=pz*D1
    lam=np.array(roots)**2; PHI=Y/np.sqrt(norms)[:,None]; PHIP=Yp/np.sqrt(norms)[:,None]
    phi0=Y0/np.sqrt(norms); phi1=Y1/np.sqrt(norms); phis=Ys/np.sqrt(norms); fluxzn=fluxz/np.sqrt(norms)
    RL=1/kL+z/D1+(.5-z)/D2; RR=1/kR+.5/D3
    return dict(par=par.copy(),Ds=Ds,lam=lam,xws=xws,layer_ids=layer_ids,phip=PHIP,phi0=phi0,phi1=phi1,phis=phis,fluxz=fluxzn,
                ALinf=RR/(RL+RR),ARinf=RL/(RL+RR))

def observable(m,t):
    lam=m['lam']; e=np.exp(-lam*t)
    AL=m['ALinf']-np.dot(m['par'][4]*m['phis']*m['phi0']/lam,e)
    AR=m['ARinf']-np.dot(m['par'][5]*m['phis']*m['phi1']/lam,e)
    C=AL+AR
    return dict(AL=AL,AR=AR,C=C,Phi=AL/C)

def form_matrix(m,j):
    ids=m['layer_ids']; Pp=m['phip']; xws=m['xws']; Ds=m['Ds']
    if j in [0,1,2]:
        mask=ids==j; return (Pp[:,mask]*xws[mask])@Pp[:,mask].T
    if j==3: return np.outer(m['fluxz'],m['fluxz'])*(1/Ds[1]-1/Ds[0])
    if j==4: return np.outer(m['phi0'],m['phi0'])
    return np.outer(m['phi1'],m['phi1'])

def finite_difference(par,j,hrel=2e-5,N=260):
    dp=par[j]*hrel; pp=par.copy(); pm=par.copy(); pp[j]+=dp; pm[j]-=dp
    return build_modes(pp,N=N),build_modes(pm,N=N)
