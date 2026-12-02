"""60-digit mpmath.iv spot checks of e=kappa3/(-kappa2) on the target wedge."""
import platform, sys, time
import mpmath
from mpmath import iv
from robin_iv_cdf_moments import dec, DX, DELTA, evaluate
iv.dps=60
THETAS=('0','0.25','0.5','0.75','1')
TIMES=('0.005','0.01','0.015','0.02','0.0231','0.024','0.025')
OPTICAL_THETAS=('0','0.5','1')
OPTICAL_U=('4','5','6','8','10','16')
def main():
    start=time.time(); values=[]
    print('ROBIN_THEOREM_WEDGE_RATIO_SPOTCHECK')
    print('mpmath',mpmath.__version__,'iv_digits',iv.dps)
    print('python',sys.version.split()[0],'platform',platform.platform())
    print('compact_region','theta in [0,1], u in [d_theta/(2*sqrt(0.025)),4]')
    print('optical_region','theta in {0,0.5,1}, u in {4,5,6,8,10,16}')
    print('candidate_bounds','2.9 <= e <= 3.2')
    for ths in THETAS:
        theta=dec(ths)
        for ts in TIMES:
            t=dec(ts);u=(DX+theta*DELTA)/(2*iv.sqrt(t))
            if u.b>4: continue
            J0,k2,k3,k4,D,tm,old,correct,K=evaluate(theta,u)
            assert J0>0 and k2<0 and k3>0
            e=k3/(-k2)
            assert e>dec('2.9') and e<dec('3.2')
            values.append((e,ths,ts,'time-grid'))
    for ths in THETAS:
        theta=dec(ths);u=dec('4')
        J0,k2,k3,k4,D,t,old,correct,K=evaluate(theta,u)
        e=k3/(-k2)
        assert J0>0 and k2<0 and k3>0 and e>dec('2.9') and e<dec('3.2')
        values.append((e,ths,'u=4','seam'))
    for ths in OPTICAL_THETAS:
        theta=dec(ths)
        for us in OPTICAL_U:
            u=dec(us)
            J0,k2,k3,k4,D,t,old,correct,K=evaluate(theta,u)
            assert J0>0 and k2<0 and k3>0
            e=k3/(-k2)
            assert e>dec('2.9') and e<dec('3.2')
            values.append((e,ths,'u='+us,'optical-grid'))
    minv=min(values,key=lambda v:v[0].a)
    maxv=max(values,key=lambda v:v[0].b)
    print('checked_point_intervals',len(values))
    print('minimum_e_interval',minv[0],'at theta',minv[1],'location',minv[2],minv[3])
    print('maximum_e_interval',maxv[0],'at theta',maxv[1],'location',maxv[2],maxv[3])
    print('candidate_bound_checks','PASS')
    print('runtime_seconds',time.time()-start)
    print('STATUS: PASS - all sampled intervals lie inside [2.9,3.2]; not a continuous cover')
if __name__=='__main__': main()
