import csv,json,sys,time,platform
import numpy as np
from numpy.polynomial.legendre import leggauss
N=int(sys.argv[1]) if len(sys.argv)>1 else 800
ORDER=int(sys.argv[2]) if len(sys.argv)>2 else 12
base='robin_first_edge_q_'
const=json.load(open(base+f'constants_N{N}.json'))
rows=list(csv.DictReader(open(base+f'spectral_N{N}.csv')))
eta=np.array([float(r['eta']) for r in rows]);BT=np.array([float(r['BT']) for r in rows])
rho=np.array([float(r['rho']) for r in rows]);sigma=np.array([float(r['sigma']) for r in rows])
rho2=float(const['rho2'])

def calc(t,order=ORDER,band_count=N):
    ex=np.exp(-eta*t)
    f=np.dot(BT,ex)
    fp=np.dot(-eta*BT,ex)
    F=1-np.dot(BT/eta,ex)
    h=f/F; A=-(fp/F-h*h)
    nodes,weights=leggauss(order)
    a=rho[:band_count]; b=sigma[:band_count]
    u=((a+b)[:,None]/2+(b-a)[:,None]*nodes[None,:]/2).reshape(-1)
    wu=((b-a)[:,None]/2*weights[None,:]).reshape(-1)
    delta=(u[:,None]-eta[None,:])*t
    phi=np.empty_like(delta)
    small=np.abs(delta)<1e-7
    pos=(delta>=1e-7)
    neg=(delta<=-1e-7)
    phi[pos]=np.exp(-eta[None,:].repeat(len(u),axis=0)[pos]*t)*(-np.expm1(-delta[pos]))*t/delta[pos]
    phi[neg]=np.exp(-u[:,None].repeat(len(eta),axis=1)[neg]*t)*(np.expm1(delta[neg]))*t/delta[neg]
    d=delta[small]
    phi[small]=np.exp(-eta[None,:].repeat(len(u),axis=0)[small]*t)*t*(1-d/2+d*d/6-d*d*d/24+d*d*d*d/120)
    I=np.dot(phi,BT)
    Ip=f-u*I
    Ipp=fp-u*Ip
    Q=Ipp/F-2*h*Ip/F+(h*h+A)*(I/F)
    vals=(Q/u).reshape(band_count,order)*wu.reshape(band_count,order)
    bands=vals.sum(axis=1)
    return {
      't':t,'f':f,'F':F,'h':h,'A':A,'bands':bands,
      'integral_all':float(bands.sum()),
      'Q_at_rho':Q_at_edges(rho[:min(8,band_count)],t,f,F,fp,h,A,BT,eta),
      'Q_at_sigma':Q_at_edges(sigma[:min(8,band_count)],t,f,F,fp,h,A,BT,eta)
    }

def Q_at_edges(us,t,f,F,fp,h,A,BT,eta):
    us=np.asarray(us,dtype=float)
    delta=(us[:,None]-eta[None,:])*t
    phi=np.empty_like(delta); small=np.abs(delta)<1e-7; pos=delta>=1e-7; neg=delta<=-1e-7
    phi[pos]=np.exp(-eta[None,:].repeat(len(us),axis=0)[pos]*t)*(-np.expm1(-delta[pos]))*t/delta[pos]
    phi[neg]=np.exp(-us[:,None].repeat(len(eta),axis=1)[neg]*t)*np.expm1(delta[neg])*t/delta[neg]
    d=delta[small]
    phi[small]=np.exp(-eta[None,:].repeat(len(us),axis=0)[small]*t)*t*(1-d/2+d*d/6-d*d*d/24+d*d*d*d/120)
    I=np.dot(phi,BT); Ip=f-us*I; Ipp=fp-us*Ip
    return Ipp/F-2*h*Ip/F+(h*h+A)*I/F

if __name__=='__main__':
    start=time.time()
    print('THETA1_WEIGHTED_SPECTRAL_INTEGRAL_DIAGNOSTIC')
    print('N',N,'rho2',const['rho2'],'quadrature_order_per_band',ORDER)
    for ts in ['0.01103','0.014','0.016','0.017','0.01765','0.018','0.020','0.0231','0.025']:
        r=calc(float(ts))
        print(ts,'Qrho2',r['Q_at_rho'][0],'Qrho3',r['Q_at_rho'][1],
              'Jpp_integral',r['integral_all'],'band2',r['bands'][0],
              'band3',r['bands'][1],'band2plus3',r['bands'][:2].sum())
    print('runtime_seconds',time.time()-start,'python',sys.version.split()[0],
          'numpy',np.__version__,'platform',platform.platform())
    print('STATUS FINITE_MODE_DIAGNOSTIC_ONLY')
