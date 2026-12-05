import math, time, sys
import mpmath as mp
import numpy as np
from mpmath import iv
from scipy.optimize import brentq
mp.mp.dps=70
iv.dps=50
I=iv.mpf
kap=I(4)
w1,w2,wr=I(25)/66,I(4)/33,I(1)/2
D1,D2,DR=I(25),I(1)/4,I(1)
N=80
ROOT_HALF=mp.mpf('1e-30')

def mat_pair(k,h,D):
    sd=iv.sqrt(D); a=h/sd; z=k*a
    C=iv.cos(z); S=iv.sin(z); Cp=-a*S; Sp=a*C
    M=[[C,S/(sd*k)],[-sd*k*S,C]]
    Mp=[[Cp,(Sp*k-S)/(sd*k*k)],[-sd*(S+k*Sp),Cp]]
    return M,Mp

def mm(A,B):
    return [[A[0][0]*B[0][0]+A[0][1]*B[1][0],A[0][0]*B[0][1]+A[0][1]*B[1][1]],
            [A[1][0]*B[0][0]+A[1][1]*B[1][0],A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
def madd(A,B): return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]
def pairmul(P,Q):
    A,Ap=P; B,Bp=Q
    return mm(A,B),madd(mm(Ap,B),mm(A,Bp))
def full_pair_iv(k):
    A,Ap=pairmul(pairmul(mat_pair(k,wr,DR),mat_pair(k,w2,D2)),mat_pair(k,w1,D1))
    y=A[0][0]+A[0][1]*kap; p=A[1][0]+A[1][1]*kap
    yp=Ap[0][0]+Ap[0][1]*kap; pp=Ap[1][0]+Ap[1][1]*kap
    return p+kap*y,pp+kap*yp
def right_pair_iv(k):
    Y=iv.cos(k/2)+kap/k*iv.sin(k/2)
    Yp=-iv.sin(k/2)/2+kap*(iv.cos(k/2)/(2*k)-iv.sin(k/2)/(k*k))
    return Y,Yp
def mat_mp(k,h,D):
    z=k*h/mp.sqrt(D); c=mp.cos(z); s=mp.sin(z)
    return [[c,s/(mp.sqrt(D)*k)],[-mp.sqrt(D)*k*s,c]]
def mm_mp(A,B): return [[sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)] for i in range(2)]
def fullF_mp(k):
    M=mm_mp(mat_mp(k,mp.mpf(1)/2,1),mm_mp(mat_mp(k,mp.mpf(4)/33,mp.mpf(1)/4),mat_mp(k,mp.mpf(25)/66,25)))
    y=M[0][0]+4*M[0][1]; p=M[1][0]+4*M[1][1]
    return p+4*y
def mat_float(k,h,D):
    z=k*h/math.sqrt(D); c=math.cos(z); s=math.sin(z)
    return np.array([[c,s/(math.sqrt(D)*k)],[-math.sqrt(D)*k*s,c]])
def fullF_float(k):
    M=mat_float(k,.5,1)@mat_float(k,4/33,.25)@mat_float(k,25/66,25)
    y=M[0,0]+4*M[0,1]; p=M[1,0]+4*M[1,1]
    return p+4*y
def scan(fun,kmax,step,count):
    grid=np.arange(1e-5,kmax+step,step); vals=np.array([fun(float(x)) for x in grid]); out=[]
    for a,b,fa,fb in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]):
        if fa*fb<0:
            x=brentq(fun,a,b,xtol=1e-13,rtol=1e-14)
            if not out or x-out[-1]>1e-7: out.append(x)
            if len(out)==count: break
    if len(out)!=count: raise RuntimeError((len(out),count))
    return out
def node_count_interval(kI):
    y=I(1); p=I(4); total=0
    for h,D in [(I(25)/66,I(25)),(I(4)/33,I(1)/4),(I(1)/2,I(1))]:
        sd=iv.sqrt(D); phi=iv.atan2(p/(sd*kI),y); theta=kI*h/sd
        km=(mp.mpf(kI.a)+mp.mpf(kI.b))/2
        ym=mp.mpf(y.mid); pm=mp.mpf(p.mid); Dm=mp.mpf(D.mid); hm=mp.mpf(h.mid)
        phim=mp.atan2(pm/(mp.sqrt(Dm)*km),ym); thetam=km*hm/mp.sqrt(Dm)
        low=(phim-mp.pi/2-thetam)/mp.pi; high=(phim-mp.pi/2)/mp.pi
        m0=int(mp.floor(low))-1; m1=int(mp.ceil(high))+1
        for m in range(m0,m1+1):
            z=phi-iv.pi/2-m*iv.pi
            if z.a>0 and z.b<theta.a: total+=1
            elif z.b<0 or z.a>theta.b: pass
            else: raise RuntimeError(('ambiguous Sturm zero',kI,m,z))
        M=mat_pair(kI,h,D)[0]
        y,p=M[0][0]*y+M[0][1]*p,M[1][0]*y+M[1][1]*p
    return total
def isolate(fun_iv,root):
    lo=mp.nstr(root-ROOT_HALF,75); hi=mp.nstr(root+ROOT_HALF,75)
    flo=fun_iv(I(lo)); fhi=fun_iv(I(hi))
    assert (flo.b<0 and fhi.a>0) or (flo.a>0 and fhi.b<0),(lo,hi,flo,fhi)
    return I([lo,hi])

start=time.time()
seeds=scan(fullF_float,500,.05,N+2)
kg=[mp.findroot(fullF_mp,(mp.mpf(x)-mp.mpf('1e-5'),mp.mpf(x)+mp.mpf('1e-5'))) for x in seeds]
kI=[isolate(lambda x:full_pair_iv(x)[0],x) for x in kg]
nodes=[node_count_interval(k) for k in kI]
assert nodes==list(range(N+2)),nodes
lam=[k*k for k in kI]
lam1,c=lam[0],lam[1]
kR1=I(['4.57785945620680872964282824434745928699999999999999999999999999999999997873','4.57785945620680872964282844434745928700000000000000000000000000000000006073'])
R1=kR1*kR1
def PGp(k): return -full_pair_iv(k)[1]/(2*k*24)
def PR(k): return right_pair_iv(k)[0]/3
C=(1-c/R1)/PR(kI[1])*(c*PGp(kI[1]))/(1-c/lam1)
assert abs(C).b<1
eta=[]; B=[]
for i in range(2,N+1):
    ln=lam[i]; eta.append(ln-c)
    B.append(C*PR(kI[i])/(1-ln/R1)*(1-ln/lam1)*(1-ln/c)/PGp(kI[i]))
assert B[0].a>0 and B[1].a>0
for i in range(N-2): assert eta[i+1].a>eta[i].b
# Infinite-tail bounds: |B_i|<=3e7 i^2; eta_i>=14i^2; eta_i<=100*pi^2*i^2 for i>=81.
tau=I('0.0015'); Cb=I('3e7'); Ce=I(100)*iv.pi**2; al=I(14)
def sum_tail(power):
    j=N+1
    term=I(j)**power*iv.exp(-al*tau*j*j)
    ratio=(I(j+1)/j)**power*iv.exp(-al*tau*(2*j+1))
    assert ratio.b<1
    return term/(1-ratio)
M=8
Sbounds=[]
for m in range(M+6):
    finite=I(0)
    for e,bv in zip(eta,B):
        finite += abs(bv)*e**m*iv.exp(-e*tau)
    tail=Cb*Ce**m*sum_tail(2*m+2)
    Sbounds.append(finite.b+tail.b)
print('Sbounds_count',len(Sbounds),'Sbounds0_13',[mp.nstr(x,8) for x in Sbounds])

def multinomial3(n,i,j,k):
    return math.factorial(n)//(math.factorial(i)*math.factorial(j)*math.factorial(k))
def H3_derivative_bound(n):
    total=I(0)
    for i in range(n+1):
        for j in range(n-i+1):
            k=n-i-j
            coeff=multinomial3(n,i,j,k)
            total += coeff*(
                I(Sbounds[i])*I(Sbounds[j+2])*I(Sbounds[k+4])
               +I(Sbounds[i])*I(Sbounds[j+3])*I(Sbounds[k+3])
               +I(Sbounds[i+1])*I(Sbounds[j+1])*I(Sbounds[k+4])
               +2*I(Sbounds[i+1])*I(Sbounds[j+2])*I(Sbounds[k+3])
               +I(Sbounds[i+2])*I(Sbounds[j+2])*I(Sbounds[k+2]))
    return total.b
rem_bound=H3_derivative_bound(M+1)
print('H3_derivative_bound_order9',mp.nstr(rem_bound,25))

def taylor_box(lo,hi):
    center=(lo+hi)/2
    radius=(hi-lo)/2
    tc=I(mp.nstr(center,75))
    fder=[I(0) for _ in range(M+5)]
    for e,bv in zip(eta,B):
        ex=iv.exp(-e*tc)
        powe=I(1)
        for m in range(M+5):
            if m: powe *= -e
            fder[m] += bv*powe*ex
    for m in range(M+5):
        tail=Cb*Ce**m*sum_tail(2*m+2)
        fder[m] += I([-tail.b,tail.b])
    coeff=[]
    for n in range(M+1):
        acoef=I(0)
        for i in range(n+1):
            for j in range(n-i+1):
                k=n-i-j
                fac=mp.factorial(i)*mp.factorial(j)*mp.factorial(k)
                acoef += (
                    fder[i]*fder[j+2]*fder[k+4]
                   -fder[i]*fder[j+3]*fder[k+3]
                   -fder[i+1]*fder[j+1]*fder[k+4]
                   +2*fder[i+1]*fder[j+2]*fder[k+3]
                   -fder[i+2]*fder[j+2]*fder[k+2]
                )/fac
        coeff.append(acoef)
    h=I([-radius,radius])
    poly=coeff[M]
    for n in range(M-1,-1,-1): poly=poly*h+coeff[n]
    rem=I(rem_bound)*I(mp.nstr(radius,75))**(M+1)/mp.factorial(M+1)
    return poly+I([-rem.b,rem.b]),rem

for width in ['0.00001']:
    a=mp.mpf('0.0015'); b=mp.mpf('0.0231'); n=int(mp.ceil((b-a)/mp.mpf(width)))
    sup=None; worst=None; maxrem=I(0); ok=True
    start_idx=int(sys.argv[1]) if len(sys.argv)>1 else 0
    stop_idx=int(sys.argv[2]) if len(sys.argv)>2 else n
    for j in range(start_idx,min(stop_idx,n)):
        lo=a+(b-a)*j/n; hi=a+(b-a)*(j+1)/n
        H3,rem=taylor_box(lo,hi)
        if H3.b>=0:
            ok=False; worst=(j,lo,hi,H3,rem); break
        if sup is None or H3.b>sup: sup=H3.b; worst=(j,lo,hi,H3,rem)
        if rem.b>maxrem.b: maxrem=rem
    print('width',width,'boxes',n,'chunk',start_idx,stop_idx,'pass',ok,'sup_H3_upper',sup,'maxrem',maxrem,'worst',worst)
    if ok: break
if not ok: raise RuntimeError('H3 Taylor interval sign failed')
print('runtime',time.time()-start)
