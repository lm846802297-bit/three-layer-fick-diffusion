"""Point-parameter interval grid for the Xi-prime bracket on 0.0231<=t<=0.025."""
import platform,sys,time,mpmath
from mpmath import iv
from robin_iv_cdf_moments import dec,DX,DELTA,moments
iv.dps=50
THETAS=('0','0.5','1')
TIMES=('0.0231','0.025')
FIXED_X=('0.005','0.010','0.015','0.020','0.022')
NEAR_X=('0.024','0.0249','0.02499','0.024999')
def h_A_h2(theta,t):
    d=DX+theta*DELTA;u=d/(2*iv.sqrt(t));J=moments(theta,u);assert J[0]>0
    m=[v/J[0] for v in J];k2=m[2]-m[1]**2;k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    assert k2<0 and k3>0
    return (u*u+m[1])/t,-k2/t**2,k3/t**3
def main():
    start=time.time();count=0;closest=None;most_negative=None
    print('ROBIN_THEOREM_WEDGE_H_BRACKET_SUMMARY')
    print('mpmath',mpmath.__version__,'iv_digits',iv.dps)
    print('python',sys.version.split()[0],'platform',platform.platform())
    for ths in THETAS:
        theta=dec(ths);cache={}
        def get(xs):
            if xs not in cache:cache[xs]=h_A_h2(theta,dec(xs))
            return cache[xs]
        for ts in TIMES:
            ht,At,h2t=get(ts);assert h2t>0
            xs=list(FIXED_X)
            if ts=='0.025':xs+=list(NEAR_X)
            for xs0 in xs:
                if float(xs0)>=float(ts):continue
                hx,Ax,h2x=get(xs0)
                B=(hx-ht)*h2x-2*Ax*(Ax-At)
                assert B<0 and Ax>At
                if closest is None or B.b>closest[0]:closest=(B.b,ths,ts,xs0)
                if most_negative is None or B.a<most_negative[0]:most_negative=(B.a,ths,ts,xs0)
                count+=1
    print('theta_grid',','.join(THETAS),'t_grid',','.join(TIMES))
    print('x_grid_fixed',','.join(FIXED_X),'near_diagonal',','.join(NEAR_X))
    print('certified_point_intervals',count)
    print('largest_B_upper',closest)
    print('smallest_B_lower',most_negative)
    print('runtime_seconds',time.time()-start)
    print('STATUS: PASS - all sampled B intervals strictly negative; not a continuous cover')
if __name__=='__main__':main()
