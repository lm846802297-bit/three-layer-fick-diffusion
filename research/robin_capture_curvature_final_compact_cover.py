"""Finish the compact final-curvature cover and the threshold endpoint."""
from fractions import Fraction as F
import time, platform, sys
import robin_capture_curvature_compact_interval_cover as base
from mpmath import iv
iv.dps=60

def Fbox(a,b):
    return iv.mpf([iv.mpf(a.numerator)/a.denominator,iv.mpf(b.numerator)/b.denominator])

def cover_R(a,b,depth=0,max_depth=26):
    I=Fbox(a,b)
    try:
        val=base.curvature(I)
        if val.b<0:
            return {'boxes':1,'depth':depth,'margin':-val.b,'width':b-a,'upper':val.b}
    except (ArithmeticError,ValueError,ZeroDivisionError):
        pass
    if depth>=max_depth:
        raise RuntimeError(f'unresolved R interval [{a},{b}]')
    m=(a+b)/2
    x=cover_R(a,m,depth+1,max_depth); y=cover_R(m,b,depth+1,max_depth)
    return {'boxes':x['boxes']+y['boxes'],'depth':max(x['depth'],y['depth']),
            'margin':min(x['margin'],y['margin']),'width':max(x['width'],y['width']),
            'upper':max(x['upper'],y['upper'])}

def hazard_jets(theta,t,lam):
    d=base.DX+theta*base.DELTA
    u=d/(2*iv.sqrt(t))
    J=base.moments(theta,u)
    if not (J[0]>0): raise ArithmeticError('J0 positivity unresolved')
    m=[v/J[0] for v in J]
    k2=m[2]-m[1]**2
    k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    h=lam+(u*u+m[1])/t
    hp=k2/t**2
    hpp=k3/t**3
    return h,hp,hpp

def cover_A(a,b,depth=0,max_depth=24):
    I=Fbox(a,b)
    try:
        h,hp,hpp=hazard_jets(1,I,base.L1)
        A=-hp
        if A.a>0:
            return {'boxes':1,'depth':depth,'Amin':A.a,'Amax':A.b,'H2max':hpp.b,'width':b-a}
    except (ArithmeticError,ValueError,ZeroDivisionError):
        pass
    if depth>=max_depth:
        raise RuntimeError(f'unresolved T hazard interval [{a},{b}]')
    m=(a+b)/2
    x=cover_A(a,m,depth+1,max_depth); y=cover_A(m,b,depth+1,max_depth)
    return {'boxes':x['boxes']+y['boxes'],'depth':max(x['depth'],y['depth']),
            'Amin':min(x['Amin'],y['Amin']),'Amax':max(x['Amax'],y['Amax']),
            'H2max':max(x['H2max'],y['H2max']),'width':max(x['width'],y['width'])}

def main():
    t0=time.time()
    # Direct R cover up to the start of the threshold neighborhood.
    lo=F(1,6400); cut=F(114,1000)
    n0=64
    Rparts=[]
    for i in range(n0):
        a=lo+(cut-lo)*i/n0; b=lo+(cut-lo)*(i+1)/n0
        Rparts.append(cover_R(a,b))
    Rboxes=sum(x['boxes'] for x in Rparts)
    Rmargin=min(x['margin'] for x in Rparts)
    Rupper=max(x['upper'] for x in Rparts)
    Rdepth=max(x['depth'] for x in Rparts)
    Rwidth=max(x['width'] for x in Rparts)

    # Uniform T-hazard bounds on [0.114,0.116] enclose [0.114,t_star].
    A_lo=F(114,1000); A_hi=F(116,1000)
    na=32
    Aparts=[]
    for i in range(na):
        a=A_lo+(A_hi-A_lo)*i/na; b=A_lo+(A_hi-A_lo)*(i+1)/na
        Aparts.append(cover_A(a,b))
    Amin=min(x['Amin'] for x in Aparts)
    Amax=max(x['Amax'] for x in Aparts)
    H2max=max(x['H2max'] for x in Aparts)
    Aboxes=sum(x['boxes'] for x in Aparts)
    Adepth=max(x['depth'] for x in Aparts)
    Awidth=max(x['width'] for x in Aparts)
    tstar_hi=F('0.115214326249')
    delta_max=tstar_hi-A_lo
    if H2max<=0:
        delta_crit=iv.inf
        threshold_pass=True
    else:
        delta_crit=(Amin/Amax)**2*Amin/H2max
        threshold_pass=delta_max<delta_crit
    assert Amin>0 and threshold_pass

    print('FINAL_CURVATURE_COMPACT_AND_THRESHOLD: PASS')
    print('direct_R_domain',str(lo),str(cut),'boxes',Rboxes,'depth',Rdepth,'max_width',Rwidth)
    print('direct_R_upper',Rupper,'minimum_margin',Rmargin)
    print('T_hazard_domain',str(A_lo),str(A_hi),'boxes',Aboxes,'depth',Adepth,'max_width',Awidth)
    print('A_min',Amin,'A_max',Amax,'H2_max',H2max)
    print('tstar_upper',tstar_hi,'delta_max',delta_max,'delta_critical',delta_crit)
    print('threshold_R_T_upper_formula','H2_max/(A_min*delta)-(A_min/A_max)^2/delta^2 < 0')
    print('R_X_sign_input','analytic R_X<0 for t>=0.0231')
    print('wall_seconds',time.time()-t0,'runtime',platform.platform(),'python',sys.version.split()[0])

if __name__=='__main__': main()
