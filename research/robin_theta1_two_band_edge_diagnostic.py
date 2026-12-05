"""Two-band spectral-edge diagnostic for theta=1, using the archived spectral builder."""
import time, platform, sys
import numpy as np
from robin_theta1_lowband_spectral_diagnostic import build, q_at_u, first_ten_bands

def main():
    tgrid=np.linspace(.01103,.025,41)
    for N in (400,800):
        start=time.time(); data=build(N); rho=data[1]; sigma=data[2]
        rows=[]
        for t in tgrid:
            q3=q_at_u(data,float(t),float(rho[1]))
            bands=first_ten_bands(data,float(t),16)[:2]
            rows.append((t,q3,float(bands.sum()),float(bands[0]),float(bands[1])))
        a=np.array(rows)
        print('N',N,'rho2',rho[0],'sigma2',sigma[0],'rho3',rho[1],'sigma3',sigma[1])
        for col,label in ((1,'Q_rho3'),(2,'first_two_band_sum')):
            j=int(np.argmin(a[:,col])); print('MIN',label,a[j,col],'AT_T',a[j,0])
        for j in (0,10,20,30,40): print('ROW',*[format(x,'.14g') for x in a[j]])
        print('SECONDS',time.time()-start)
    print('RUNTIME',platform.platform(),'Python',sys.version.split()[0])
    print('STATUS FINITE_MODE_POINT_DIAGNOSTIC_ONLY')
if __name__=='__main__': main()
