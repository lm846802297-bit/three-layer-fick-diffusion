import csv,json,sys,time,platform
import numpy as np
from numpy.polynomial.legendre import leggauss
N=int(sys.argv[1]) if len(sys.argv)>1 else 800
ORDER=int(sys.argv[2]) if len(sys.argv)>2 else 12
CHUNK=int(sys.argv[3]) if len(sys.argv)>3 else 40
base='/mnt/data/robin_first_edge_q_'
const=json.load(open(base+f'constants_N{N}.json'))
rows=list(csv.DictReader(open(base+f'spectral_N{N}.csv')))
eta=np.array([float(r['eta']) for r in rows]); BT=np.array([float(r['BT']) for r in rows])
rho=np.array([float(r['rho']) for r in rows]); sigma=np.array([float(r['sigma']) for r in rows])
rho2=float(const['rho2'])
def q_edges(us,t,f,F,fp,h,A):
    us=np.asarray(us,dtype=float); delta=(us[:,None]-eta[None,:])*t
    phi=np.empty_like(delta); small=np.abs(delta)<1e-7; pos=delta>=1e-7; neg=delta<=-1e-7
    etamat=np.broadcast_to(eta,(len(us),len(eta))); umat=np.broadcast_to(us[:,None],delta.shape)
    phi[pos]=np.exp(-etamat[pos]*t)*(-np.expm1(-delta[pos]))*t/delta[pos]
    phi[neg]=np.exp(-umat[neg]*t)*np.expm1(delta[neg])*t/delta[neg]
    d=delta[small]; phi[small]=np.exp(-etamat[small]*t)*t*(1-d/2+d*d/6-d*d*d/24+d*d*d*d/120)
    I=phi@BT; Ip=f-us*I; Ipp=fp-us*Ip
    return Ipp/F-2*h*Ip/F+(h*h+A)*I/F
def calc(t):
    ex=np.exp(-eta*t); f=BT@ex; fp=(-eta*BT)@ex; F=1-(BT/eta)@ex
    h=f/F; A=-(fp/F-h*h)
    nodes,weights=leggauss(ORDER); bands=np.zeros(N)
    for start in range(0,N,CHUNK):
        stop=min(N,start+CHUNK); a=rho[start:stop]; b=sigma[start:stop]
        u=((a+b)[:,None]/2+(b-a)[:,None]*nodes[None,:]/2).reshape(-1)
        wu=((b-a)[:,None]/2*weights[None,:]).reshape(-1)
        delta=(u[:,None]-eta[None,:])*t
        phi=np.empty_like(delta); small=np.abs(delta)<1e-7; pos=delta>=1e-7; neg=delta<=-1e-7
        etamat=np.broadcast_to(eta,(len(u),len(eta))); umat=np.broadcast_to(u[:,None],delta.shape)
        phi[pos]=np.exp(-etamat[pos]*t)*(-np.expm1(-delta[pos]))*t/delta[pos]
        phi[neg]=np.exp(-umat[neg]*t)*np.expm1(delta[neg])*t/delta[neg]
        d=delta[small]; phi[small]=np.exp(-etamat[small]*t)*t*(1-d/2+d*d/6-d*d*d/24+d*d*d*d/120)
        I=phi@BT; Ip=f-u*I; Ipp=fp-u*Ip
        Q=Ipp/F-2*h*Ip/F+(h*h+A)*(I/F)
        bands[start:stop]=(Q/u*wu).reshape(stop-start,ORDER).sum(axis=1)
    q=q_edges(np.array([rho2,rho[1],rho[2]]),t,f,F,fp,h,A)
    return q,float(bands.sum()),bands
if __name__=='__main__':
    start=time.time(); print('THETA1_WEIGHTED_SPECTRAL_INTEGRAL_CHUNKED_FINITE_MODE')
    print('N',N,'rho2',const['rho2'],'order',ORDER,'chunk_bands',CHUNK)
    ts=[0.01103,0.0115,0.012,0.0125,0.013,0.0135,0.014,0.0145,0.015,0.0155,0.016,0.0165,0.017,0.01725,0.0175,0.01765,0.01767216928739082,0.01769,0.018]
    for t in ts:
        q,integral,bands=calc(t)
        print(f'{t:.14g} Qrho={q[0]: .12e} Qrho3={q[1]: .12e} Qrho4={q[2]: .12e} Jpp={integral: .12e} band2={bands[0]: .12e} band3={bands[1]: .12e} band2+3={bands[:2].sum(): .12e}',flush=True)
    print('runtime_seconds',time.time()-start,'python',sys.version.split()[0],'numpy',np.__version__,'platform',platform.platform())
    print('STATUS FINITE_MODE_POINT_DIAGNOSTIC_ONLY')
