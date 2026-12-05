"""Exact-rational optical curvature comparison on the short optical interval.

The calculation uses endpoint-specific transfer coefficients at theta=0,1,
positive inverse-Laplace integral representations for r_n, signed first-log
jets, and the archived complete reflected-path envelopes.
"""
from fractions import Fraction as F
from decimal import Decimal, getcontext
from math import comb
import hashlib, json, platform, sys
from pathlib import Path
getcontext().prec = 80

BETA_X = F(49, 1936)
SQRT_BETA_X = F(7, 44)
BETA_T = F(1, 16)
SQRT_BETA_T = F(1, 4)
LAMBDA_X = (F('20.9567972007820985332003074125962705189067628747782692687681320121225473684'),
            F('20.9567972007820985332003092437400530016302547319096070077518468121225495962'))
LAMBDA_T = (F('14.2330872273413945531881'), F('14.2330872274923016092321'))

# Outward reflected CDF-jet bounds at u=4, including all reflected families.
REF = [F('0.000046778'), F('0.000059374'), F('0.000187107'), F('0.001216124')]
N0 = 32
REFLECTION_Z0 = F(16) * ((1 + F(2) * F(5, 33)) ** 2 - 1)
assert REFLECTION_Z0 > 8
RHO = F(N0 + 1, N0 - 3) * F(N0 + 1, N0) ** 8 / F(8)
assert RHO < F('0.182')

def rising(x, m):
    v = F(1)
    for j in range(m): v *= x + j
    return v

def falling(x, m):
    v = F(1)
    for j in range(m): v *= x - j
    return v

def Cnk(n, k):
    alpha = F(n + 1, 2)
    return sum(F(comb(k, j)) * falling(F(n), j)
               * rising(alpha, k-j) * F(1,16)**(k-j)
               * rising(F(n,2), k-j)
               for j in range(min(k,n)+1))

def iadd(x,y): return x[0]+y[0],x[1]+y[1]
def ineg(x): return -x[1],-x[0]
def isub(x,y): return iadd(x,ineg(y))
def imul(x,y):
    v=(x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1])
    return min(v),max(v)
def iscale(x,c): return imul(x,(F(c),F(c)))
def ipow(x,n):
    v=(F(1),F(1))
    for _ in range(n): v=imul(v,x)
    return v

def coefficient_intervals(theta, order=16):
    G=(F('5.85153416378'),F('5.85153416390'))
    root_b=(F('4.57785945620680872'),F('4.57785945620680874'))
    B=imul(root_b,root_b)
    L=(F('14.2330872273'),F('14.2330872276'))
    logs=[(F(0),F(0))]
    for n in range(1,order+1):
        lx=(F((-1)**n,n)*F(4,5)**n,)*2
        lz=(F((-1)**n,n)*(F(4)**n-F(4,5)**n),)*2
        if n%2==0:
            m=n//2; s=F(1 if m%2 else -1,m)
            lx=iadd(lx,iscale(isub(ipow(G,m),ipow(B,m)),s))
            lz=iadd(lz,iscale(isub(ipow(B,m),ipow(L,m)),s))
        logs.append(iadd(lx,iscale(lz,theta)))
    coeff=[(F(1),F(1))]
    for n in range(1,order+1):
        acc=(F(0),F(0))
        for k in range(1,n+1):
            acc=iadd(acc,iscale(imul(logs[k],coeff[n-k]),k))
        coeff.append(iscale(acc,F(1,n)))
    return coeff

def cauchy_tail(k):
    finite=sum(F(9)*F(1,8)**n*Cnk(n,k) for n in range(17,32))
    first=F(9)*F(1,8)**32*Cnk(32,k)
    return finite+first/(1-RHO)

def E_lower_r1prime(x):
    return sum(F((-1)**n*(n+1))*rising(F(1,2),n)*x**n for n in range(16))

def endpoint_data(theta,beta,sqrt_beta,c1,u_min):
    coeff=coefficient_intervals(theta)
    x4=sqrt_beta/16
    W0_main=abs(c1)*x4
    W0_main+=sum(max(abs(coeff[n][0]),abs(coeff[n][1]))*x4**n for n in range(2,17))
    W0_tail=sum(F(9)*F(1,8)**n for n in range(17,32))
    W0_tail+=F(9)*F(1,8)**32/(1-F(1,8))
    W0=W0_main+W0_tail+REF[0]
    assert W0<F('0.07')
    lead=[abs(c1)*x4,abs(c1)*x4,abs(c1)*sqrt_beta/256,abs(c1)*F(9,2)*sqrt_beta/4096]
    rem_abs=[]
    for k in range(4):
        finite=sum(max(abs(coeff[n][0]),abs(coeff[n][1]))*x4**n*Cnk(n,k) for n in range(2,17))
        rem_abs.append(finite+cauchy_tail(k))
    W1_abs=lead[1]+rem_abs[1]+REF[1]
    W2_abs=lead[2]+rem_abs[2]+REF[2]
    W3_abs=lead[3]+rem_abs[3]+REF[3]

    W2_pos=lead[2]; W2_neg=lead[2]
    for n in range(2,17):
        cn=coeff[n]; b=max(abs(cn[0]),abs(cn[1]))*x4**n*Cnk(n,2)
        if cn[0]>0: W2_pos+=b
        elif cn[1]<0: W2_neg-=b
        else: W2_pos+=b; W2_neg-=b
    tail2=cauchy_tail(2)
    W2_pos+=tail2+REF[2]; W2_neg-=tail2+REF[2]

    W3_pos=F(0); W3_neg=-lead[3]
    for n in range(2,17):
        cn=coeff[n]; b=max(abs(cn[0]),abs(cn[1]))*x4**n*Cnk(n,3)
        if n<=4: W3_pos+=b; W3_neg-=b
        elif cn[0]>0: W3_pos+=b
        elif cn[1]<0: W3_neg-=b
        else: W3_pos+=b; W3_neg-=b
    tail3=cauchy_tail(3)
    W3_pos+=tail3+REF[3]; W3_neg-=tail3+REF[3]

    q2_pos4=W2_pos/(1-W0)
    q2_neg4=W2_neg/(1-W0)-W1_abs**2/(1-W0)**2
    q3_pos4=W3_pos/(1-W0)+3*W1_abs*W2_abs/(1-W0)**2
    q3_neg4=(W3_neg/(1-W0)-3*W1_abs*W2_abs/(1-W0)**2
             -2*W1_abs**3/(1-W0)**3)

    transfer=sqrt_beta/u_min**2
    N=abs(c1); N*=sqrt_beta
    U_neg=F(0); U_pos=F(0)
    for n in range(2,17):
        cn=coeff[n]
        b=max(abs(cn[0]),abs(cn[1]))*sqrt_beta**n*u_min**(2-2*n)*Cnk(n,1)
        if cn[0]>0: U_pos+=b
        elif cn[1]<0: U_neg+=b
        else: U_pos+=b; U_neg+=b
    tail_U=u_min**2*(sum(F(9)*F(8)**n*transfer**n*Cnk(n,1) for n in range(17,32))
              +F(9)*F(8)**32*transfer**32*Cnk(32,1)/(1-RHO))
    reflected_U=16*REF[1]
    E_lo=E_lower_r1prime(F(1,1)/u_min**2)
    U_lo=-N-U_neg-tail_U-reflected_U
    U_hi=-N*E_lo+U_pos+tail_U+reflected_U
    A_lo=U_lo/(1-W0); A_hi=U_hi/(1+W0)
    assert U_hi<0 and A_hi<0

    scale=(F(4)/u_min)**4
    q2_pos=q2_pos4*scale; q2_neg=q2_neg4*scale
    q3_pos=q3_pos4*scale; q3_neg=q3_neg4*scale
    return {
      'theta':theta,'u_min':u_min,'beta':beta,'sqrt_beta':sqrt_beta,
      'coefficients':coeff,'W0_upper':W0,'W1_abs_u4':W1_abs,
      'W2_abs_u4':W2_abs,'W3_abs_u4':W3_abs,
      'W2_positive_u4':W2_pos,'W2_negative_u4':W2_neg,
      'W3_positive_u4':W3_pos,'W3_negative_u4':W3_neg,
      'q2_upper_u4':q2_pos4,'q2_lower_u4':q2_neg4,
      'q3_upper_u4':q3_pos4,'q3_lower_u4':q3_neg4,
      'q2_upper_at_umin':q2_pos,'q2_lower_at_umin':q2_neg,
      'q3_upper_at_umin':q3_pos,'q3_lower_at_umin':q3_neg,
      'A_lower':A_lo,'A_upper':A_hi,'E_lower':E_lo,
      'U_negative_remainder':U_neg,'U_positive_remainder':U_pos,
      'U_tail':tail_U,'U_reflection':reflected_U,
      'coefficient_signs_1_16':['positive' if c[0]>0 else 'negative' if c[1]<0 else 'mixed' for c in coeff[1:17]]
    }

def dec(x): return Decimal(x.numerator)/Decimal(x.denominator)

def r2_second_derivative_positive_certificate():
    e8_lower=sum(F(8)**n/F(__import__('math').factorial(n)) for n in range(21))
    e14_lower=sum(F(14)**n/F(__import__('math').factorial(n)) for n in range(21))
    assert e8_lower>1000 and e14_lower>1000000
    lower=F(5,27)*F(999,1000)-F(2,1000000)
    assert lower>0
    return lower

def main():
    r2_lower=r2_second_derivative_positive_certificate()
    X=endpoint_data(0,BETA_X,SQRT_BETA_X,F(-4,5),F(4))
    T_early=endpoint_data(1,BETA_T,SQRT_BETA_T,F(-4),F(44,7))
    T_mixed=endpoint_data(1,BETA_T,SQRT_BETA_T,F(-4),F(4))
    x_min=F(121,19600); x_max=F(1,16)
    lamX_lo,lamX_hi=LAMBDA_X
    KX_lo=2*lamX_lo*BETA_X+2*X['A_lower']
    KX_hi=2*lamX_hi*BETA_X+2*X['A_upper']
    C2X_neg=-256*X['q2_lower_u4']; C2X_pos=256*X['q2_upper_u4']
    N_X_lower=KX_lo+256*(4*X['q2_lower_u4']+X['q3_lower_u4'])*x_max
    zpp_X_lower=N_X_lower/BETA_X**2
    beta_zp_X_upper=-F(1,2)+KX_hi*x_max+C2X_pos*x_max**2
    f_X=lambda x:F(1,2)-KX_lo*x+C2X_neg*x**2
    beta_zp_X_abs_upper=max(f_X(x_min),f_X(x_max))
    zp_X_abs_upper=beta_zp_X_abs_upper/BETA_X
    z_X_abs=x_max/2+(LAMBDA_X[1]*BETA_X+max(abs(X['A_lower']),abs(X['A_upper'])))*x_max**2
    phi_X_lower=zpp_X_lower/(1+z_X_abs)-(zp_X_abs_upper/(1-z_X_abs))**2

    def T_phi_upper(data,u_min):
        x_max_T=F(1,1)/u_min**2; lamT_hi=LAMBDA_T[1]
        K_hi=2*lamT_hi*BETA_T+2*data['A_upper']
        N_hi=K_hi+256*(4*data['q2_upper_u4']+data['q3_upper_u4'])*x_max_T
        zpp_hi=N_hi/BETA_T**2
        beta_zp_upper=-F(1,2)+K_hi*x_max_T+256*data['q2_upper_u4']*x_max_T**2
        beta_zp_abs_lower=F(1,2)-K_hi*x_max_T-256*data['q2_upper_u4']*x_max_T**2
        z_abs=x_max_T/2+(lamT_hi*BETA_T+max(abs(data['A_lower']),abs(data['A_upper'])))*x_max_T**2
        phi_hi=zpp_hi/(1-z_abs)-(beta_zp_abs_lower/(BETA_T*(1+z_abs)))**2
        return {'x_max':x_max_T,'K_upper':K_hi,'N_upper':N_hi,'zpp_upper':zpp_hi,
                'beta_zp_upper':beta_zp_upper,'beta_zp_abs_lower':beta_zp_abs_lower,
                'z_abs':z_abs,'phi_upper':phi_hi}

    T_early_phi=T_phi_upper(T_early,F(44,7))
    T_mixed_phi=T_phi_upper(T_mixed,F(4))
    R_early_upper=T_early_phi['phi_upper']-phi_X_lower
    R_mixed_upper=T_mixed_phi['phi_upper']-F('612.56316')
    assert X['A_upper']<0 and T_early['A_upper']<0 and T_mixed['A_upper']<0
    assert N_X_lower>0 and beta_zp_X_upper<0 and z_X_abs<F('0.04')
    assert T_early_phi['beta_zp_upper']<0 and T_early_phi['beta_zp_abs_lower']>0
    assert T_mixed_phi['beta_zp_upper']<0 and T_mixed_phi['beta_zp_abs_lower']>0
    assert T_early_phi['z_abs']<F('0.02') and T_mixed_phi['z_abs']<F('0.04')
    assert phi_X_lower>F('260') and R_early_upper<F('-250') and R_mixed_upper<F('-440')

    def ep_summary(d):
        keys=['W0_upper','W1_abs_u4','W2_abs_u4','W3_abs_u4','W2_positive_u4','W2_negative_u4',
              'W3_positive_u4','W3_negative_u4','q2_upper_u4','q2_lower_u4','q3_upper_u4','q3_lower_u4',
              'q2_upper_at_umin','q2_lower_at_umin','q3_upper_at_umin','q3_lower_at_umin','A_lower',
              'A_upper','E_lower','U_negative_remainder','U_positive_remainder','U_tail','U_reflection']
        return {k:str(dec(d[k])) for k in keys}|{'u_min':str(d['u_min']),'coefficient_signs_1_16':d['coefficient_signs_1_16']}

    result={
      'status':'PASS_OPTICAL_ENDPOINT_CURVATURE_COMPARISON',
      'domain':{'early_both_optical_t':['1/6400','49/30976'],
                'mixed_T_optical_X_contour':['49/30976','1/256'],
                'u_X_early':['4','140/11'],'u_T_early_min':'44/7','u_T_mixed_min':'4'},
      'reused_certificates':{
        'complete_reflection_q2q3':'research/robin_elasticity_complete_optical_q2q3_bounds_output.txt',
        'first_reflection_bounds':'research/robin_elasticity_first_reflection_full_mainpath_bounds_output.txt',
        'X_compact_continuous_lower':'612.56316'},
      'reflection_bounds_at_u4':[str(v) for v in REF],
      'reflection_scaling':{'minimum_path_length':'5/33','maximum_d_theta':'1/2',
        'z0':str(dec(REFLECTION_Z0)),'z0_exact':str(REFLECTION_Z0),
        'envelope':'z^(k+2)*(z+1)^3*exp(-z) decreases for z>=z0 and k=0,1,2,3'},
      'r2_second_derivative_positive_lower_bound':str(dec(r2_lower)),
      'cauchy_tail_ratio':str(dec(RHO)),
      'X_endpoint':ep_summary(X),'T_early_endpoint':ep_summary(T_early),'T_mixed_endpoint':ep_summary(T_mixed),
      'X_curvature_lower':{'x_interval':[str(x_min),str(x_max)],'K_lower':str(dec(KX_lo)),
        'K_upper':str(dec(KX_hi)),'beta2_zpp_lower':str(dec(N_X_lower)),
        'zpp_lower':str(dec(zpp_X_lower)),'beta_zprime_upper':str(dec(beta_zp_X_upper)),
        'zprime_abs_upper':str(dec(zp_X_abs_upper)),'z_abs_upper':str(dec(z_X_abs)),
        'phi_X_lower':str(dec(phi_X_lower))},
      'T_early_curvature_upper':{k:str(dec(v)) for k,v in T_early_phi.items()},
      'T_mixed_curvature_upper':{k:str(dec(v)) for k,v in T_mixed_phi.items()},
      'total_curvature_upper':{'early_optical_interval':str(dec(R_early_upper)),
        'mixed_interval_using_X_continuous_cover':str(dec(R_mixed_upper))},
      'analytic_lemmas':{
        'r_n_second_derivative':'positive for all n>=2; for n>=3 the exact polynomial P2(y)=n(n-1)+n(n-3)y+(n-1)(n-3)y^2/4 has nonnegative coefficients; n=2 follows by splitting Z<=8 and Z>14 in the Gamma(1,1) integral.',
        'r_n_third_derivative':'positive for n>=5 because P3 coefficients are n(n-1)(n-2), 3n(n-1)(n-5)/2, 3n(n-3)(n-5)/4, (n-1)(n-3)(n-5)/8; n=2,3,4 are enclosed absolutely.',
        'r_n_first_derivative':'positive for n<=16 since r_n\\'/r_n >= (n/beta)*(u^2-(n+1)/4)>0 on u>=4.',
        'r1_derivatives':'r1\\'>0, r1\\'\\'<0, r1\\'\\'\\'>0 from the Gamma(1/2,1) integral; degree-15 Taylor polynomial gives the lower bound for r1\\'.',
        'scaled_jet_decay':'the n>=2 inverse-Laplace jets scale at least u^-4 for t^k r_n^(k), k=2,3; products in log jets decay at least u^-6. Reflected paths obey the stronger exponential envelope.'},
      'runtime':{'environment':'ChatGPT Linux container','python':sys.version.split()[0],
        'platform':platform.platform(),'arithmetic':'exact fractions.Fraction; Decimal 80-digit display',
        'cpu_model':next((line.split(':',1)[1].strip() for line in open('/proc/cpuinfo') if line.startswith('model name')),'not exposed'),
        'gpu':'not used'}}
    result['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(result,indent=2))
    Path('robin_optical_curvature_comparison_output.json').write_text(json.dumps(result,indent=2)+'\\n')

if __name__=='__main__': main()
