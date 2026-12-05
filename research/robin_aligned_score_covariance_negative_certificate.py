import sys,time,platform
import mpmath as mp
import robin_Dprime_origin_certificate_replay as R
from mpmath import iv
mp.mp.dps=90
iv.dps=60
I=iv.mpf
start=time.time()

def gaussian_tail(power,alpha,tau,first):
    j=I(first)
    term=j**power*iv.exp(-alpha*j*j*tau)
    ratio=((j+1)/j)**power*iv.exp(-alpha*(2*j+1)*tau)
    assert R.hi(ratio)<1
    return term/(1-ratio)

def sym(e):
    return R.sym(e)

def absup(x):
    return I(max(abs(R.lo(x)),abs(R.hi(x))))

def clip0(x):
    return I([max(mp.mpf('0'),R.lo(x)),R.hi(x)])

print('BUILD X SPECTRUM',flush=True)
kg_seed=R.scan(R.full_float,800,.05,152)
kg=[mp.findroot(R.full_mp,(x-mp.mpf('1e-5'),x+mp.mpf('1e-5'))) for x in kg_seed]
assert [R.node_count(k) for k in kg]==list(range(152))
lamI=[R.isolate(lambda q:R.full_pair_iv(q)[0],x,mp.mpf('1e-35')) for x in kg]
lam=[q*q for q in lamI]
krZ=[R.kR1]+R.krI[1:]
RR=[q*q for q in krZ]
c=lam[1]
lam1=lam[0]
R1=RR[0]

def PGp(k):
    return -R.full_pair_iv(k)[1]/(2*k*24)

def PR(k):
    return R.right_pair_iv(k)[0]/3

C=(1-c/R1)/PR(lamI[1])*(c*PGp(lamI[1]))/(1-c/lam1)
etaI=[]
BXI=[]
for i in range(2,152):
    ln=lam[i]
    etaI.append(ln-c)
    BXI.append(C*PR(lamI[i])/(1-ln/R1)*(1-ln/lam1)*(1-ln/c)/PGp(lamI[i]))
assert len(etaI)==150
print('SPECTRUM READY',time.time()-start,flush=True)

epsL=I('0.0015')
epsR=I('0.0005')
xtails=[I('3e7')*(100*iv.pi**2)**k*gaussian_tail(2*k+2,I('2.4'),epsL,151) for k in range(4)]
Ftail=I('3e7')/I('2.4')*gaussian_tail(0,I('2.4'),epsL,151)
ztails=[I('265.424329828643')*(4*iv.pi**2)**k*gaussian_tail(2*k+1,iv.pi**2,epsR,151) for k in range(4)]

def Xvals(t):
    ex=[iv.exp(-etaI[j]*t) for j in range(150)]
    fs=[]
    for k in range(4):
        v=sum(((-etaI[j])**k)*BXI[j]*ex[j] for j in range(150))
        fs.append(v+sym(xtails[k]))
    F=1-sum(BXI[j]/etaI[j]*ex[j] for j in range(150))+sym(Ftail)
    return F,fs

def Zvals(s):
    ex=[iv.exp(-R.rho[j]*s) for j in range(149)]
    ss=[]
    for k in range(4):
        v=sum(R.AZ[j]*(R.rho[j]**k)*ex[j] for j in range(149))
        ss.append(v+sym(ztails[k]))
    return [ss[0],-ss[1],ss[2],-ss[3]]

aI=R.aI
zI=R.zI
tI=aI+zI
FXa,fxa=Xvals(aI)
fza=Zvals(zI)
psi_a=fxa[1]/FXa
ell_z=fza[1]/fza[0]
print('psi_a',psi_a,'ell_z',ell_z,flush=True)

# Composite midpoint quadrature with an outward interval second-derivative remainder.
N=int(sys.argv[1]) if len(sys.argv)>1 else 300
L=tI-epsL-epsR
step=I(1)/N
sums=[I(0) for _ in range(4)]
errs=[I(0) for _ in range(4)]
for i in range(N):
    xlo=mp.mpf(i)/N
    xhi=mp.mpf(i+1)/N
    xm=(xlo+xhi)/2
    xbox=I([mp.nstr(xlo,70),mp.nstr(xhi,70)])
    xmid=I(mp.nstr(xm,70))
    ubox=epsL+xbox*L
    umid=epsL+xmid*L
    sbox=tI-ubox
    smid=tI-umid

    Fm,fxm=Xvals(umid)
    fzm=Zvals(smid)
    Am=clip0(fxm[1]-psi_a*Fm)
    Bm=clip0(fzm[1]-ell_z*fzm[0])
    gm=[Fm*fzm[0],Am*fzm[0],Fm*Bm,Am*Bm]

    Fb,fxb=Xvals(ubox)
    fzb=Zvals(sbox)
    Ab=clip0(fxb[1]-psi_a*Fb)
    A1b=fxb[2]-psi_a*fxb[0]
    A2b=fxb[3]-psi_a*fxb[1]
    Bb=clip0(fzb[1]-ell_z*fzb[0])
    B1b=fzb[2]-ell_z*fzb[1]
    B2b=fzb[3]-ell_z*fzb[2]
    g2=[
        fxb[1]*fzb[0]-2*fxb[0]*fzb[1]+Fb*fzb[2],
        A2b*fzb[0]-2*A1b*fzb[1]+Ab*fzb[2],
        fxb[1]*Bb-2*fxb[0]*B1b+Fb*B2b,
        A2b*Bb-2*A1b*B1b+Ab*B2b,
    ]
    for j in range(4):
        sums[j]+=L*step*gm[j]
        M2=absup(g2[j])
        errs[j]+=L**3*step**3*M2/24

mom=[]
for j in range(4):
    mom.append(sums[j]+I([-R.hi(errs[j]),R.hi(errs[j])]))
I0,Iphi,Ichi,Ipc=mom
print('INTERIOR MOMENT ENCLOSURES')
for name,x in zip(['I0','Iphi','Ichi','Ipc'],mom):
    print(name,'lo',mp.nstr(R.lo(x),35),'hi',mp.nstr(R.hi(x),35),'width',mp.nstr(R.hi(x)-R.lo(x),12))

# Endpoint tails: A_X=F_X(phi)>=0 and B_Z=f_Z(chi)>=0.
FXL,fxL=Xvals(epsL)
sL=tI-epsL
fZL=Zvals(sL)
ellL=fZL[1]/fZL[0]
AL=fxL[0]+absup(psi_a)*epsL*FXL
BLmax=(absup(ellL)+absup(ell_z))*fZL[0]
d0L=epsL*FXL*fZL[0]
dpcL=AL*BLmax

FXt,fxT=Xvals(tI)
AXt=clip0(fxT[1]-psi_a*FXt)
fZR=Zvals(epsR)
ellR=fZR[1]/fZR[0]
assert R.lo(ellR)>0
BZint=fZR[0]*(1+absup(ell_z)*epsR)
d0R=FXt*epsR*fZR[0]
dpcR=AXt*BZint
d0upper=R.hi(d0L+d0R)
dpcupper=R.hi(dpcL+dpcR)
print('TAIL UPPER BOUNDS')
for name,x in [('A_L',AL),('B_L_max',BLmax),('d0L',d0L),('dpcL',dpcL),('A_X(t)',AXt),('B_Z_integral',BZint),('d0R',d0R),('dpcR',dpcR)]:
    print(name,mp.nstr(R.hi(x),30))
print('ell(epsR) lower',mp.nstr(R.lo(ellR),30))
print('d0total',mp.nstr(d0upper,30),'dpc_total',mp.nstr(dpcupper,30))

# Omitted Iphi and Ichi tails are nonnegative, so dropping them raises the determinant.
I0upper=R.hi(I(R.hi(I0))+I(d0upper))
Nupper=R.hi(I(I0upper)*(I(R.hi(Ipc))+I(dpcupper))-I(R.lo(Iphi))*I(R.lo(Ichi)))
# For a negative numerator, an upper bound on the denominator gives the upper quotient.
covupper=R.hi(I(Nupper)/I(I0upper)**2)
assert R.hi(psi_a)<0 and R.hi(ell_z)<0 and R.lo(ellR)>0
assert R.lo(I0)>0 and Nupper<0 and covupper<mp.mpf('-237743.17')
print('DETERMINANT UPPER',mp.nstr(Nupper,40))
print('FULL_NORMALIZER UPPER',mp.nstr(I0upper,40))
print('COVARIANCE UPPER',mp.nstr(covupper,40))
print('STATUS PASS_NEGATIVE_COVARIANCE')
print('RUN',platform.platform(),'Python',platform.python_version(),'mpmath',mp.__version__,'interval_digits',iv.dps,'X modes',len(BXI),'Z modes',len(R.AZ),'boxes',N,'seconds',time.time()-start,flush=True)
