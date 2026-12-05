from robin_theta1_weighted_spectral_integral import calc, N, ORDER
import numpy as np,time,platform,sys
start=time.time()
times=np.linspace(0.01103,0.025,201)
vals=[]
for t in times:
    r=calc(float(t),order=ORDER,band_count=2)
    vals.append((float(t),r['bands'][0],r['bands'][1],
                 float(r['bands'][:2].sum()),
                 float(r['Q_at_rho'][0]),float(r['Q_at_rho'][1])))
mins={k:min(vals,key=lambda x:x[i]) for k,i in
      [('B2',1),('B3',2),('B23',3),('Qrho2',4),('Qrho3',5)]}
print('THETA1_TWO_BAND_BRIDGE_SCAN')
print(f'N={N} cached spectral data; 201 t points; {ORDER}-point Gauss-Legendre per band; finite-mode exploratory')
for k,v in mins.items(): print(k,v)
print('first',vals[0])
print('last',vals[-1])
print('runtime',time.time()-start,'python',sys.version.split()[0],
      'numpy',np.__version__,'platform',platform.platform())
print('STATUS: GRID DIAGNOSTIC ONLY; no continuous t enclosure')
