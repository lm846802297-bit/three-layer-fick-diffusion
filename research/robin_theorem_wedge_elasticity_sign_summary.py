"""Sign classification of the corrected scaled-cumulant numerator in the target wedge."""
import platform,sys,time,mpmath
from fractions import Fraction
from mpmath import iv
from robin_iv_cdf_moments import dec,box,DX,DELTA,evaluate
iv.dps=60
THETAS=('0','0.25','0.5','0.75','1')
TIMES=('0.0231','0.024','0.025')
def D_at(theta_text,time_text):
    theta=dec(theta_text);t=dec(time_text);u=(DX+theta*DELTA)/(2*iv.sqrt(t))
    return evaluate(theta,u)[4]
def bracket_theta(time_text):
    lo=Fraction(3,4);hi=Fraction(1,1)
    for _ in range(25):
        mid=(lo+hi)/2
        th=box(dec(str(mid)),dec(str(mid)));t=dec(time_text);u=(DX+th*DELTA)/(2*iv.sqrt(t))
        D=evaluate(th,u)[4]
        if D<0: lo=mid
        elif D>0: hi=mid
        else: break
    def eval_frac(q):
        th=box(dec(str(q)),dec(str(q)));t=dec(time_text);u=(DX+th*DELTA)/(2*iv.sqrt(t))
        return evaluate(th,u)[4]
    return lo,hi,eval_frac(lo),eval_frac(hi)
def main():
    start=time.time(); neg=pos=0; min_upper=None;max_lower=None
    print('ROBIN_THEOREM_WEDGE_ELASTICITY_SIGN_SUMMARY')
    print('mpmath',mpmath.__version__,'iv_digits',iv.dps)
    print('python',sys.version.split()[0],'platform',platform.platform())
    for ths in THETAS:
        for ts in TIMES:
            D=D_at(ths,ts)
            if D<0: neg+=1; min_upper=D.b if min_upper is None or D.b<min_upper else min_upper
            elif D>0: pos+=1; max_lower=D.a if max_lower is None or D.a>max_lower else max_lower
            else: raise ArithmeticError(('unresolved',ths,ts,D))
    print('grid_theta',','.join(THETAS),'grid_t',','.join(TIMES))
    print('negative_point_boxes',neg,'positive_point_boxes',pos)
    print('most_negative_upper_endpoint',min_upper)
    print('smallest_positive_lower_endpoint',max_lower)
    for ts in TIMES:
        lo,hi,Dlo,Dhi=bracket_theta(ts)
        assert Dlo<0 and Dhi>0
        print('theta_sign_change_bracket_at_t',ts,'theta_lo',lo,'theta_hi',hi,'Dlo',Dlo,'Dhi',Dhi)
    print('runtime_seconds',time.time()-start)
    print('STATUS: PASS - D changes sign inside the theorem time wedge; global eprime monotonicity is false there')
if __name__=='__main__': main()
