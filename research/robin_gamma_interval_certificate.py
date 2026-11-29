"""Taylor-box interval certificate for the normalized Z-curvature gamma_Z.

Reuses the already certified L1, R1 and global lambda_2 brackets. Re-encloses
only right-half roots R2,...,R50 in their strict Prüfer phase cells. The
infinite residue tail is controlled by |A_j|<=B*j and pi^2*j^2<=rho_j<=4*pi^2*j^2.
No time-grid point sampling is used: every closed time segment is covered by
Taylor mean-value interval boxes.
"""
import json, math, os, platform, sys, time
from pathlib import Path
import mpmath as mp
import numpy as np
from mpmath import iv
from scipy.optimize import brentq

HERE=Path(__file__).resolve().parent
CFG=json.loads((HERE/"robin_gamma_interval_certificate_input.json").read_text(encoding="utf-8"))
mp.mp.dps=int(CFG["interval_arithmetic"]["mpmath_digits"])
iv.dps=int(CFG["interval_arithmetic"]["interval_digits"])
I=iv.mpf; K=I(CFG["benchmark"]["kappa"])

def mat_pair_iv(k,h,D):
    sd=iv.sqrt(D); a=h/sd; z=k*a; C,S=iv.cos(z),iv.sin(z); Cp,Sp=-a*S,a*C
    M=[[C,S/(sd*k)],[-sd*k*S,C]]
    Mp=[[Cp,(Sp*k-S)/(sd*k*k)],[-sd*(S+k*Sp),Cp]]
    return M,Mp

def mm(A,B):
    return [[A[0][0]*B[0][0]+A[0][1]*B[1][0],A[0][0]*B[0][1]+A[0][1]*B[1][1]],
            [A[1][0]*B[0][0]+A[1][1]*B[1][0],A[1][0]*B[0][1]+A[1][1]*B[1][1]]]

def pairmul(P,Q):
    A,Ap=P; B,Bp=Q; return mm(A,B),[[x+y for x,y in zip(r1,r2)] for r1,r2 in zip(mm(Ap,B),mm(A,Bp))]

def left_pair_iv(k):
    M,Mp=pairmul(mat_pair_iv(k,I(4)/33,I(1)/4),mat_pair_iv(k,I(25)/66,I(25)))
    return M[0][0]+M[0][1]*K,Mp[0][0]+Mp[0][1]*K

def right_pair_iv(k):
    Y=iv.cos(k/2)+K/k*iv.sin(k/2)
    Yp=-iv.sin(k/2)/2+K*(iv.cos(k/2)/(2*k)-iv.sin(k/2)/(k*k))
    return Y,Yp

def mat_mp(k,h,D):
    sd=mp.sqrt(D); z=k*h/sd; C,S=mp.cos(z),mp.sin(z); Cp,Sp=-h/sd*S,h/sd*C
    return ((C,S/(sd*k)),(-sd*k*S,C)),((Cp,(Sp*k-S)/(sd*k*k)),(-sd*(S+k*Sp),Cp))

def mm_mp(A,B): return tuple(tuple(sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)) for i in range(2))
def pairmul_mp(P,Q):
    A,Ap=P; B,Bp=Q; M=mm_mp(A,B)
    Mp=tuple(tuple(sum(Ap[i][q]*B[q][j]+A[i][q]*Bp[q][j] for q in range(2)) for j in range(2)) for i in range(2))
    return M,Mp

def left_y_mp(k):
    M,_=pairmul_mp(mat_mp(k,mp.mpf(4)/33,mp.mpf(1)/4),mat_mp(k,mp.mpf(25)/66,25))
    return M[0][0]+4*M[0][1]

def right_y_mp(k): return mp.cos(k/2)+4*mp.sin(k/2)/k

def isolate(fun_iv,root,rad):
    lo=mp.nstr(root-rad,75); hi=mp.nstr(root+rad,75)
    fl,fh=fun_iv(I(lo)),fun_iv(I(hi))
    assert (fl.b<0 and fh.a>0) or (fl.a>0 and fh.b<0),(lo,hi,fl,fh)
    return I([lo,hi])

def lo(x): return mp.make_mpf(x._mpi_[0])
def hi(x): return mp.make_mpf(x._mpi_[1])
def absmax(x): return max(abs(lo(x)),abs(hi(x)))
def sym(b): return I([-b.b,b.b])

def gaussian_tail(power,a,tau,start,jmax=500):
    total=I(0)
    for j in range(start,jmax+1): total += I(j)**power*iv.exp(-a*I(j)**2*tau)
    j=jmax+1; term=I(j)**power*iv.exp(-a*I(j)**2*tau)
    ratio=(I(j+1)/j)**power*iv.exp(-a*(2*j+1)*tau)
    assert ratio.b<1
    return total+term/(1-ratio)

start_time=time.time()
# Reuse the existing Q30 certified low-root enclosures.
kL1=I(CFG["reused_root_brackets"]["sqrt_L1"])
kR1=I(CFG["reused_root_brackets"]["sqrt_R1"])
kc=I(CFG["reused_root_brackets"]["sqrt_lambda2"])
for name,k,fun in [("L1",kL1,lambda x:left_pair_iv(x)[0]),
                   ("R1",kR1,lambda x:right_pair_iv(x)[0])]:
    fl,fh=fun(I(str(k.a))),fun(I(str(k.b)))
    assert (fl.b<0 and fh.a>0) or (fl.a>0 and fh.b<0),(name,fl,fh)
c=kc**2; L1=kL1**2; R1=kR1**2

# Right roots R2,...,R50: one root in each monotone Prüfer phase cell.
kr=[kR1]
for j in range(2,51):
    seed=brentq(lambda x:math.cos(x/2)+4*math.sin(x/2)/x,
                (2*j-1)*math.pi+1e-9,2*j*math.pi-1e-9,xtol=1e-13,rtol=1e-14)
    root=mp.findroot(right_y_mp,(mp.mpf(seed)-mp.mpf("1e-5"),mp.mpf(seed)+mp.mpf("1e-5")))
    k=isolate(lambda x:right_pair_iv(x)[0],root,mp.mpf(CFG["right_spectrum"]["root_bracket_radius"]))
    assert k.a>(2*j-1)*iv.pi and k.b<2*j*iv.pi,(j,k)
    kr.append(k)
RR=[k*k for k in kr]
YLc=left_pair_iv(kc)[0]; YRc=right_pair_iv(kc)[0]
C0=(YRc/(1-c/R1))/(YLc/(1-c/L1))
assert C0.a>0

AZ=[]; rho=[]
for j in range(2,51):
    k=kr[j-1]; Rj=RR[j-1]
    Aj=-2*C0*k*left_pair_iv(k)[0]/right_pair_iv(k)[1]*(1-Rj/R1)/(1-Rj/L1)
    AZ.append(Aj); rho.append(Rj-c)
Bz=I("265.424329828643")

def z_sum_bound(m,tau):
    finite=I(0)
    for r,Aj in zip(rho,AZ): finite += I(absmax(Aj))*I(absmax(r))**m*iv.exp(-r*tau)
    tail=Bz*(4*iv.pi**2)**m*gaussian_tail(2*m+1,iv.pi**2,tau,51)
    return finite+tail

def z_tail_bound(m,tau):
    return Bz*(4*iv.pi**2)**m*gaussian_tail(2*m+1,iv.pi**2,tau,51)

def Z_center(tc,tails):
    f,fp,fpp,fppp=I(0),I(0),I(0),I(0)
    for r,Aj in zip(rho,AZ):
        ex=iv.exp(-r*tc)
        f+=Aj*ex; fp-=r*Aj*ex; fpp+=r**2*Aj*ex; fppp-=r**3*Aj*ex
    for m,x in enumerate(tails):
        if m==0: f+=sym(x)
        elif m==1: fp+=sym(x)
        elif m==2: fpp+=sym(x)
        elif m==3: fppp+=sym(x)
    return f,fp,fpp,fppp

def gamma_box(a,b,S3,S4,tails):
    T=I([mp.nstr(a,50),mp.nstr(b,50)]); center=(a+b)/2; rad=(b-a)/2; H=I([-rad,rad])
    f0,fp0,fpp0,fppp0=Z_center(I(mp.nstr(center,50)),tails)
    f=f0+fp0*H+fpp0*H**2/2+I([-hi(S3)*rad**3/6,hi(S3)*rad**3/6])
    fp=fp0+fpp0*H+fppp0*H**2/2+I([-hi(S4)*rad**3/6,hi(S4)*rad**3/6])
    fpp=fpp0+fppp0*H+I([-hi(S4)*rad**2/2,hi(S4)*rad**2/2])
    assert f.a>0,("conditional density interval not positive",center,f)
    C=(fp*fp-f*fpp)/(f*f)
    return T**3*C/(I(2)/121)

# Short-time analytic gamma lower bound from the existing reflection certificate.
dz2=I(4)/121; v0=I("0.0015")
short_gamma=I(1)-3*v0/dz2-I(2)*I("0.189082")*v0/dz2-I(2)*I("48410.72")*v0**3/dz2
assert lo(short_gamma)>I("0.83")

segments=CFG["time_segments"]
results=[]
for seg in segments:
    name=seg["name"]; a=mp.mpf(seg["interval"][0]); b=mp.mpf(seg["interval"][1]); tau=I(seg["tail_anchor"])
    S3=z_sum_bound(3,tau); S4=z_sum_bound(4,tau)
    tails=[z_tail_bound(m,tau) for m in range(4)]
    width=mp.mpf(seg["box_width"]); n=int(mp.ceil((b-a)/width))
    worst=None; worstbox=None
    for j in range(n):
        l=a+(b-a)*j/n; r=a+(b-a)*(j+1)/n
        val=gamma_box(l,r,S3,S4,tails); bound=lo(val)
        if bound<=0: raise RuntimeError((name,"nonpositive interval lower bound",j,l,r,val))
        if worst is None or bound<worst: worst=bound; worstbox=(l,r,val)
    target=mp.mpf(seg["target_lower"])
    assert worst>target,(name,worst,target,worstbox)
    results.append((name,n,worst,target,worstbox))

lines=[
 "ROBIN_GAMMA_Z_TAYLOR_BOX_CERTIFICATE: PASS",
 "benchmark: static equal-resistance three-layer Robin; kappa=4",
 "reused low roots: L1, R1, lambda2 from existing Q30 interval certificate",
 "right roots: R2,...,R50 enclosed in monotone Prüfer phase cells",
 "right residue bound: |A_j|<=265.424329828643*j; pi^2*j^2<=rho_j<=4*pi^2*j^2",
 "finite right residues: j=2,...,50; infinite tails included for f_Z derivatives through order 4",
 "each Taylor box verifies the lower interval endpoint of f_Z is strictly positive",
 f"interval precision: mpmath {mp.mp.dps} digits; mpmath.iv {iv.dps} digits; root bracket radius {CFG['right_spectrum']['root_bracket_radius']}",
 f"short-time analytic bound: gamma_Z(t) >= {mp.nstr(lo(short_gamma),18)} > 0.83 for 0<t<=0.0015"
]
for name,n,worst,target,wb in results:
    lines.append(f"{name}: {n} Taylor boxes; gamma_Z lower bound {mp.nstr(worst,20)} > {target}")
    lines.append(f"{name} worst box: [{mp.nstr(wb[0],18)}, {mp.nstr(wb[1],18)}]")
lines += [
 "conclusion: gamma_Z>0.75 on (0,0.0026]; gamma_Z>0.62 on (0,0.00468]; gamma_Z>0.55 on (0,0.0057356]",
 f"runtime_seconds: {time.time()-start_time:.6f}",
 f"environment: {platform.platform()} Python {sys.version.split()[0]} mpmath {mp.__version__} NumPy {np.__version__} SciPy {__import__('scipy').__version__} architecture {platform.machine()} cpu_count {os.cpu_count()} GPU not used"
]
out="\n".join(lines)+"\n"
(HERE/"robin_gamma_interval_certificate_output.txt").write_text(out,encoding="utf-8")
print(out,end="")
