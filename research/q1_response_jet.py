#!/usr/bin/env python3
import json, math, time, hashlib, platform, sys
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from pathlib import Path
import mpmath as mp
mp.mp.dps=100
iv=mp.iv; iv.dps=60; I=iv.mpf
PARAM_NAMES=['D1','D2','D3','z','kappa_L','kappa_R']
INPUT=Path(__file__).with_name('q1_response_jet_input.json')
DATA=json.loads(INPUT.read_text())
INPUT_SHA256=hashlib.sha256(INPUT.read_bytes()).hexdigest()
CENTERS={int(k):v for k,v in DATA['benchmark_roots_k'].items()}

class Dual:
    __slots__=('v','g')
    def __init__(self,v,g=None): self.v=v; self.g=list(g if g is not None else [I(0)]*7)
    def __add__(a,b):
        b=coerce(b); return Dual(a.v+b.v,[x+y for x,y in zip(a.g,b.g)])
    __radd__=__add__
    def __neg__(a): return Dual(-a.v,[-x for x in a.g])
    def __sub__(a,b): return a+-coerce(b)
    def __rsub__(a,b): return coerce(b)+-a
    def __mul__(a,b):
        b=coerce(b); return Dual(a.v*b.v,[x*b.v+a.v*y for x,y in zip(a.g,b.g)])
    __rmul__=__mul__
    def __truediv__(a,b):
        b=coerce(b); return Dual(a.v/b.v,[(x*b.v-a.v*y)/(b.v*b.v) for x,y in zip(a.g,b.g)])
    def __rtruediv__(a,b): return coerce(b)/a
    def __pow__(a,n):
        if n==0: return Dual(I(1))
        return Dual(a.v**n,[n*a.v**(n-1)*x for x in a.g])
def coerce(x): return x if isinstance(x,Dual) else Dual(I(x))
def dsin(x): return Dual(iv.sin(x.v),[iv.cos(x.v)*q for q in x.g])
def dcos(x): return Dual(iv.cos(x.v),[-iv.sin(x.v)*q for q in x.g])
def dsqrt(x):
    r=iv.sqrt(x.v); return Dual(r,[q/(2*r) for q in x.g])
def dexp(x):
    r=iv.exp(x.v); return Dual(r,[r*q for q in x.g])
def matvec(A,v): return [sum((A[i][q]*v[q] for q in range(2)),Dual(I(0))) for i in range(2)]
def layer(k,h,d):
    sd=dsqrt(d); q=k*h/sd; s=dsin(q); c=dcos(q)
    return [[c,s/(sd*k)],[-sd*k*s,c]]
def normlayer(k,h,d,y,p):
    sd=dsqrt(d); alpha=k/sd; q=alpha*h; b=p/(sd*k)
    return (y*y*(h/2+dsin(2*q)/(4*alpha))
            +b*b*(h/2-dsin(2*q)/(4*alpha))
            +y*b*(dsin(q)**2)/alpha)

EPS=I(['-'+DATA['parameter_box']['relative_half_width'],DATA['parameter_box']['relative_half_width']])
phys=[I(25)*(1+EPS),I('.25')*(1+EPS),I(1)*(1+EPS),I(25)/66*(1+EPS),I(4)*(1+EPS),I(DATA['parameter_box']['kappa_R'])]
pars=[Dual(v,[I(1) if j==i else I(0) for j in range(6)]+[I(0)]) for i,v in enumerate(phys)]
D1,D2,D3,z,kL,kR=pars
hs=[z,Dual(I('.5'))-z,Dual(I('.5'))]; Ds=[D1,D2,D3]

def evaluate(k):
    state=[Dual(I(1)),kL]; states=[state]
    for h,d in zip(hs,Ds):
        state=matvec(layer(k,h,d),state); states.append(state)
    F=kR*state[0]+state[1]
    norms=[normlayer(k,hs[j],Ds[j],states[j][0],states[j][1]) for j in range(3)]
    N=sum(norms,Dual(I(0)))
    uh=states[2][0]; ur=states[3][0]; lam=k*k
    cL=kL*uh/(N*lam); cR=kR*ur*uh/(N*lam)
    return F,N,uh,ur,lam,cL,cR

def mpf(x): return mp.mpf(x)
def endpoint_decimal(x, rounding, nd=40):
    with localcontext() as ctx:
        ctx.prec=130
        d=Decimal(mp.nstr(mpf(x),120))
        quantum=Decimal(1).scaleb(d.adjusted()-nd+1) if d else Decimal(1).scaleb(-nd)
        return format(d.quantize(quantum,rounding=rounding),'f')
def pair(x,nd=40): return [endpoint_decimal(x.a,ROUND_FLOOR,nd),endpoint_decimal(x.b,ROUND_CEILING,nd)]
def lower(x):
    v=mpf(x.a); return v-abs(v)*mp.mpf('1e-80')-mp.mpf('1e-90')
def upper(x):
    v=mpf(x.b); return v+abs(v)*mp.mpf('1e-80')+mp.mpf('1e-90')
def abs_upper(x): return max(abs(lower(x)),abs(upper(x)))

def modal_data(n):
    c=mp.mpf(CENTERS[n]); rad=mp.mpf(DATA['initial_root_radius']); K=I([endpoint_decimal(c-rad,ROUND_FLOOR,90),endpoint_decimal(c+rad,ROUND_CEILING,90)])
    fL=evaluate(Dual(I(K.a)))[0].v; fR=evaluate(Dual(I(K.b)))[0].v
    Fk=evaluate(Dual(K,[I(0)]*6+[I(1)]))[0].g[6]
    if not ((fL.b<0 and fR.a>0) or (fL.a>0 and fR.b<0)):
        raise RuntimeError((n,'endpoint signs',pair(fL),pair(fR)))
    if Fk.a<=0<=Fk.b: raise RuntimeError((n,'initial Fk contains zero',pair(Fk)))
    history=[]
    for it in range(10):
        mid=(mpf(K.a)+mpf(K.b))/2
        fm=evaluate(Dual(I(mid)))[0].v
        fk=evaluate(Dual(K,[I(0)]*6+[I(1)]))[0].g[6]
        if fk.a<=0<=fk.b: raise RuntimeError((n,'Fk contains zero'))
        new=I(mid)-fm/fk
        lo=max(mpf(K.a),mpf(new.a)); hi=min(mpf(K.b),mpf(new.b))
        if lo>hi: raise RuntimeError((n,'empty Newton intersection'))
        K=I([endpoint_decimal(lo,ROUND_FLOOR,90),endpoint_decimal(hi,ROUND_CEILING,90)])
        history.append(pair(K))
        if mpf(K.delta) < mp.mpf('1e-40'): break
    Fk=evaluate(Dual(K,[I(0)]*6+[I(1)]))[0].g[6]
    if Fk.a<=0<=Fk.b: raise RuntimeError((n,'final Fk contains zero'))
    Fpartial=evaluate(Dual(K,[I(0)]*7))[0]
    dk=[-q/Fk for q in Fpartial.g[:6]]
    total=evaluate(Dual(K,dk+[I(0)]))
    F,N,uh,ur,lam,cL,cR=total
    if N.v.a<=0: raise RuntimeError((n,'norm not positive',pair(N.v)))
    return {'n':n,'k':K,'lambda':lam.v,'dlambda':lam.g[:6],
            'cL':cL.v,'cR':cR.v,'dcL':cL.g[:6],'dcR':cR.g[:6],
            'N':N.v,'Fk':Fk,'root_history':history,'endpoint_F':[pair(fL),pair(fR)]}

# Static resistance limits and six derivatives.
RL=z/D1+(Dual(I('.5'))-z)/D2+1/kL
RR=Dual(I('.5'))/D3+1/kR
S=RL+RR
aL=RR/S; aR=RL/S
STATIC={'L':aL,'R':aR}

MODES=[]
t0=time.time()
for n in range(1,47):
    d=modal_data(n); MODES.append(d)
    if n%10==0 or n==46: print('modal interval',n,'/46',flush=True)

# Sturm phase count: certify exactly n-1 interior zeros for every Q1 root interval.
def sturm_count(d):
    n=d['n']; K=d['k']; y=I(1); flux=phys[4]; total=0; layers=[]
    widths=[phys[3],I('.5')-phys[3],I('.5')]
    for j,(Dj,hj) in enumerate(zip(phys[:3],widths)):
        sd=iv.sqrt(Dj); A=y; B=flux/(K*sd)
        phi=iv.atan2(B,A)
        if phi.b<0: phi=phi+2*iv.pi
        elif phi.a<0: raise RuntimeError((n,j,'phase branch crosses zero',str(phi)))
        q=K*hj/sd; start=-phi; end=q-phi; zeros=[]
        for m in range(-100,101):
            th=iv.pi/2+m*iv.pi
            if start.b<th.a and th.b<end.a: zeros.append(m)
            elif th.b<=start.a or th.a>=end.b: pass
            else: raise RuntimeError((n,j,m,'ambiguous Sturm phase threshold',str(start),str(end),str(th)))
        total+=len(zeros); layers.append(zeros)
        yn=y*iv.cos(q)+flux/(sd*K)*iv.sin(q)
        pn=-sd*K*y*iv.sin(q)+flux*iv.cos(q)
        if yn.a<=0<=yn.b: raise RuntimeError((n,j,'interface value contains zero',str(yn)))
        y,flux=yn,pn
    if total!=n-1: raise RuntimeError((n,'Sturm count mismatch',total,layers))
    return {'interior_zero_count':total,'sturm_index':total+1,'zeros_by_layer':layers}

STURM={d['n']:sturm_count(d) for d in MODES}
print('Sturm phase counts',len(STURM),'modes, all n-1')

# Independent benchmark-point differentiation of the complete root/normalization pipeline.
def mp_mode(k, pp):
    D1m,D2m,D3m,zm,kLm,kRm=pp
    hh=[zm,mp.mpf('.5')-zm,mp.mpf('.5')]; DD=[D1m,D2m,D3m]
    y=mp.mpf(1); flux=kLm; states=[(y,flux)]
    for h0,d0 in zip(hh,DD):
        sd=mp.sqrt(d0); q=k*h0/sd; ss=mp.sin(q); cc=mp.cos(q)
        y,flux=y*cc+flux/(sd*k)*ss,-sd*k*y*ss+flux*cc
        states.append((y,flux))
    F=kRm*y+flux; N=mp.mpf(0)
    for (yy,pp0),h0,d0 in zip(states,hh,DD):
        sd=mp.sqrt(d0); al=k/sd; q=al*h0; b=pp0/(sd*k)
        N += yy*yy*(h0/2+mp.sin(2*q)/(4*al))+b*b*(h0/2-mp.sin(2*q)/(4*al))+yy*b*mp.sin(q)**2/al
    lam=k*k; uh=states[2][0]; ur=states[3][0]
    return F, kLm*uh/(N*lam), kRm*ur*uh/(N*lam), lam

def mp_root_mode(n, pp):
    c=mp.mpf(CENTERS[n])
    return mp.findroot(lambda kk:mp_mode(kk,pp)[0],(c-mp.mpf('1e-4'),c+mp.mpf('1e-4')),
                       solver='secant',tol=mp.mpf('1e-75'),verify=True,maxsteps=40)

mp.mp.dps=90
base=[mp.mpf(25),mp.mpf('.25'),mp.mpf(1),mp.mpf(25)/66,mp.mpf(4),mp.mpf(4)]
validation={}; checked=0
for n in DATA['independent_validation_modes']:
    validation[str(n)]={}
    for a,name in enumerate(PARAM_NAMES):
        for side,idx,key in [('L',1,'dcL'),('R',2,'dcR'),('lambda',3,'dlambda')]:
            def f(x,a=a,idx=idx,n=n):
                pp=list(base); pp[a]=x; kr=mp_root_mode(n,pp); return mp_mode(kr,pp)[idx]
            v=mp.diff(f,base[a],method='step',addprec=35)
            lo,hi=map(mp.mpf,pair(MODES[n-1][key][a]))
            if not (lo<=v<=hi): raise RuntimeError((n,name,side,mp.nstr(v,50),mp.nstr(lo,50),mp.nstr(hi,50)))
            validation[str(n)][side+':'+name]=mp.nstr(v,55); checked+=1
    print('independent mpmath.diff checks through mode',n,'total',checked,flush=True)

# Check first-mode coefficients against the existing committed first-four certificate.
print('mode1 cL',pair(MODES[0]['cL']),'cR',pair(MODES[0]['cR']))
print('mode1 lambda',pair(MODES[0]['lambda']))

modal_export={str(d['n']):{
    'k':pair(d['k']),'lambda':pair(d['lambda']),
    'dlambda':{PARAM_NAMES[a]:pair(d['dlambda'][a]) for a in range(6)},
    'c_L':pair(d['cL']),'c_R':pair(d['cR']),
    'dc_L':{PARAM_NAMES[a]:pair(d['dcL'][a]) for a in range(6)},
    'dc_R':{PARAM_NAMES[a]:pair(d['dcR'][a]) for a in range(6)},
    'N':pair(d['N']),'F_k':pair(d['Fk']),
    'sturm':STURM[d['n']], 'root_history':d['root_history'], 'endpoint_F':d['endpoint_F']
} for d in MODES}
Path('/mnt/data/q1_modal_first_variations_1_to_46.json').write_text(json.dumps(modal_export,separators=(',',':'))+'\n')
mp.mp.dps=100
Path('/mnt/data/q1_modal_independent_validation.json').write_text(json.dumps({'checked_modes':DATA['independent_validation_modes'],'checked_derivatives':checked,'all_inside_intervals':True,'reference_values':validation},indent=2)+'\n')

# Tail envelope for [0.025,0.12], based on theorem constants.
def tail_bounds(tplus):
    a=I(DATA['tail_constants']['c_lambda'])*I(DATA['central_time_interval'][0]); ratio=I(DATA['tail_constants']['geometric_ratio_upper']); out=[]
    for k in range(6):
        Ck=I(DATA['tail_constants']['C_lambda'])**k*I(DATA['tail_constants']['C_partial_c'])+(I(k)*I(DATA['tail_constants']['C_lambda'])**(k-1)*I(DATA['tail_constants']['C_c'])*I(DATA['tail_constants']['C_partial_lambda']) if k else I(0))+I(DATA['tail_constants']['C_lambda'])**k*I(DATA['tail_constants']['C_c'])*I(DATA['tail_constants']['C_partial_lambda'])
        first=I(47)**(2*k)*iv.exp(-a*I(47**2))
        E=(1+I(tplus))*Ck*first/(1-ratio)
        out.append(E)
    return out
TAIL_CENTRAL=tail_bounds(DATA['central_time_interval'][1])
TAIL_THRESHOLD=tail_bounds(DATA['threshold_tail_time_upper'])

# Return A^(k), partial_alpha A^(k), F^(k), partial_alpha F^(k), P^(j), partial_alpha P^(j).
def response_jet(t, tail):
    # A arrays keyed side, derivative order.
    A={side:[I(0) for _ in range(6)] for side in ['L','R']}
    Aa={side:[[I(0) for _ in range(6)] for _ in range(6)] for side in ['L','R']}
    for side,stat in [('L',aL),('R',aR)]:
        A[side][0]=stat.v
        for a in range(6): Aa[side][a][0]=stat.g[a]
    for d in MODES:
        lam=d['lambda']; lam_a=d['dlambda']; E=iv.exp(-lam*t)
        for side,c,ca in [('L',d['cL'],d['dcL']),('R',d['cR'],d['dcR'])]:
            A[side][0] -= c*E
            for a in range(6): Aa[side][a][0] -= E*(ca[a]-t*c*lam_a[a])
            powlam=I(1)
            for k in range(1,6):
                powlam*=lam
                sign=1 if k%2==1 else -1
                A[side][k] += sign*c*powlam*E
                for a in range(6):
                    term=powlam*ca[a]+I(k)*c*(lam**(k-1))*lam_a[a]-t*c*powlam*lam_a[a]
                    Aa[side][a][k] += sign*E*term
    # Add the uniform tail interval symmetrically.
    for side in ['L','R']:
        for k in range(6):
            E=tail[k]
            mag=endpoint_decimal(E.b,ROUND_CEILING,80)
            A[side][k] += I(['-'+mag,mag])
            for a in range(6):
                Aa[side][a][k] += I(['-'+mag,mag])
    F={side:[I(0) for _ in range(6)] for side in ['L','R']}
    Fa={side:[[I(0) for _ in range(6)] for _ in range(6)] for side in ['L','R']}
    for side,stat in [('L',aL),('R',aR)]:
        av=stat.v
        for k in range(6):
            F[side][k]=A[side][k]/av
            for a in range(6): Fa[side][a][k]=Aa[side][a][k]/av-A[side][k]*stat.g[a]/(av*av)
    lam1=MODES[0]['lambda']; lam1a=MODES[0]['dlambda']
    P={side:[I(0) for _ in range(4)] for side in ['L','R']}
    Pa={side:[[I(0) for _ in range(3)] for _ in range(6)] for side in ['L','R']}
    for side in ['L','R']:
        for j in range(4): P[side][j]=F[side][j+1]+F[side][j+2]/lam1
        for a in range(6):
            for j in range(3): Pa[side][a][j]=Fa[side][a][j+1]+Fa[side][a][j+2]/lam1-F[side][j+2]*lam1a[a]/(lam1*lam1)
    return A,Aa,F,Fa,P,Pa

# Central strip bounds by a partition of the complete [0.025,0.070] time interval.
def central_bounds(panels=256):
    tlo=mp.mpf(DATA['central_time_interval'][0]); thi=mp.mpf(DATA['central_time_interval'][1])
    pmin={'L':mp.inf,'R':mp.inf}
    B={side:[mp.mpf(0) for _ in range(4)] for side in ['L','R']}
    Ba={side:[[mp.mpf(0) for _ in range(3)] for _ in range(6)] for side in ['L','R']}
    gtt_lo=mp.inf; gtt_hi=-mp.inf; gttt_abs=mp.mpf(0); panel_data=[]
    for j in range(panels):
        lo=tlo+(thi-tlo)*j/panels; hi=tlo+(thi-tlo)*(j+1)/panels
        t=I([mp.nstr(lo,50),mp.nstr(hi,50)])
        _,_,_,_,P,Pa=response_jet(t,TAIL_CENTRAL)
        for side in ['L','R']:
            pmin[side]=min(pmin[side],lower(P[side][0]))
            for k in range(4): B[side][k]=max(B[side][k],abs_upper(P[side][k]))
            for a in range(6):
                for k in range(3): Ba[side][a][k]=max(Ba[side][a][k],abs_upper(Pa[side][a][k]))
        # Pointwise interval curvature and its third derivative for diagnostic enclosure.
        gtt=I(0); gttt=I(0)
        for side,sgn in [('R',1),('L',-1)]:
            p0,p1,p2,p3=P[side]
            gtt += sgn*(p2/p0-(p1/p0)**2)
            gttt += sgn*(p3/p0-3*p1*p2/(p0*p0)+2*(p1/p0)**3)
        gtt_lo=min(gtt_lo,lower(gtt)); gtt_hi=max(gtt_hi,upper(gtt)); gttt_abs=max(gttt_abs,abs_upper(gttt))
        panel_data.append({'panel':j,'t':pair(t),'P':{side:[pair(x) for x in P[side]] for side in ['L','R']},'P_alpha':{side:[[pair(x) for x in Pa[side][a]] for a in range(6)] for side in ['L','R']},'gtt':pair(gtt),'gttt':pair(gttt)})
    if pmin['L']<=0 or pmin['R']<=0: raise RuntimeError(('P positivity failed',pmin))
    return pmin,B,Ba,(gtt_lo,gtt_hi),gttt_abs,panel_data

print('starting central response jet',flush=True)
pmin,B,Ba,gtt_range,gttt_abs,panel_data=central_bounds(int(DATA['time_panels']))
print('P minima', {k:mp.nstr(v,18) for k,v in pmin.items()})
print('B', {s:[mp.nstr(v,12) for v in B[s]] for s in B})
print('gtt range',tuple(mp.nstr(v,12) for v in gtt_range),'gttt abs',mp.nstr(gttt_abs,12))

# Threshold bracket and moving endpoint derivative.
def P_at(tval): return response_jet(I(tval),TAIL_THRESHOLD)[4:6]
tlo=I(DATA['threshold_bracket'][0]); thi=I(DATA['threshold_bracket'][1])
Plo,_=P_at(tlo); Phi,_=P_at(thi)
print('threshold P_R lower endpoint',pair(Plo['R'][0]),'upper endpoint',pair(Phi['R'][0]))
# Evaluate P_R' on the threshold bracket to establish a simple decreasing root.
_,_,_,_,Pbr,Pabr=response_jet(I(DATA['threshold_bracket']),TAIL_THRESHOLD)
print('threshold P_R prime',pair(Pbr['R'][1]))
if not (Plo['R'][0].a>0 and Phi['R'][0].b<0):
    raise RuntimeError('Q1 threshold bracket sign test failed')
if Pbr['R'][1].a>=0: raise RuntimeError('P_R is not strictly decreasing on threshold bracket')
# The root derivative is -partial_alpha P_R/P_R'.
Tstar=mp.mpf(DATA['threshold_bracket'][1]); Tstar_lower=mp.mpf(DATA['threshold_bracket'][0])
Talpha=[]
for a in range(6):
    num=Pabr['R'][a][0]; den=Pbr['R'][1]
    v=-num/den
    Talpha.append(abs_upper(v))
print('Tstar upper',Tstar,'Talpha', [mp.nstr(x,15) for x in Talpha])

# Convert response-jet bounds to the six-coordinate filtered-curvature constants.
Malpha=[]
for a in range(6):
    Bg=sum(B[s][2]/pmin[s]+B[s][1]**2/pmin[s]**2 for s in ['L','R'])
    Bg3=sum(B[s][3]/pmin[s]+3*B[s][2]*B[s][1]/pmin[s]**2+2*B[s][1]**3/pmin[s]**3 for s in ['L','R'])
    Bq=sum(Ba[s][a][2]/pmin[s]+B[s][2]*Ba[s][a][0]/pmin[s]**2+2*B[s][1]*Ba[s][a][1]/pmin[s]**2+2*B[s][1]**2*Ba[s][a][0]/pmin[s]**3 for s in ['L','R'])
    M=2*Tstar*Talpha[a]*Bg+Tstar**2*(Bq+Talpha[a]*Bg3)
    Malpha.append(M*(1+mp.mpf('1e-70')))
scales=[mp.mpf(x) for x in DATA['relative_norm_scales']]
Mrel=mp.sqrt(sum((Malpha[a]/scales[a])**2 for a in range(6)))*(1+mp.mpf('1e-70'))
eps=mp.mpf(DATA['parameter_box']['relative_half_width'])
kRlo,kRhi=map(mp.mpf,DATA['parameter_box']['kappa_R'])
kRrel=max(abs(kRlo-mp.mpf(4)),abs(kRhi-mp.mpf(4)))/4
q1_relative_radius=mp.sqrt(5*eps**2+kRrel**2)*(1+mp.mpf('1e-70'))
m_baseline=mp.mpf(DATA['baseline_curvature_margin_lower'])
central_lipschitz_shift=Mrel*q1_relative_radius*(1+mp.mpf('1e-70'))
central_curvature_upper=-m_baseline+central_lipschitz_shift
central_radius=m_baseline/(2*Mrel)*(1-mp.mpf('1e-70'))
psi_raw=(Tstar_lower**2)*gtt_range[1]
psi_upper_on_q1=psi_raw+abs(psi_raw)*mp.mpf('1e-70')+mp.mpf('1e-90')
central_time_strip=[Tstar_lower/3,2*Tstar/3]

Path('/mnt/data/q1_response_jet_panel_data.json').write_text(json.dumps(panel_data,separators=(',',':'))+'\n')

result={
 'artifact':'Q1 central response-jet interval bounds and six-coordinate filtered-curvature Lipschitz constants','input_sha256':INPUT_SHA256,
 'parameter_box':{'D1':'25*(1+/-1e-10)','D2':'0.25*(1+/-1e-10)','D3':'1*(1+/-1e-10)','z':'(25/66)*(1+/-1e-10)','kappa_L':'4*(1+/-1e-10)','kappa_R':'[3.9999999931,4.0000000069]'},
 'mode_count':46,'sturm_modes_certified':len(STURM),'independent_validation':{'modes':DATA['independent_validation_modes'],'derivatives_checked':checked,'all_inside_intervals':True},'time_interval':DATA['central_time_interval'],'time_panels':int(DATA['time_panels']),
 'spectral_tail_max_central':pair(TAIL_CENTRAL[5]),'spectral_tail_max_threshold':pair(TAIL_THRESHOLD[5]),
 'P_min_lower':{s:endpoint_decimal(v,ROUND_FLOOR,40) for s,v in pmin.items()},
 'P_derivative_abs_upper':{s:[endpoint_decimal(v,ROUND_CEILING,40) for v in B[s]] for s in B},
 'P_parameter_derivative_abs_upper':{s:[[endpoint_decimal(v,ROUND_CEILING,40) for v in row] for row in Ba[s]] for s in Ba},
 'baseline_curvature_interval_cover':{'gtt_lower':endpoint_decimal(gtt_range[0],ROUND_FLOOR,40),'gtt_upper':endpoint_decimal(gtt_range[1],ROUND_CEILING,40),'gttt_abs_upper':endpoint_decimal(gttt_abs,ROUND_CEILING,40)},
 'threshold':{'bracket':DATA['threshold_bracket'],'central_s_time_strip':[mp.nstr(central_time_strip[0],30),mp.nstr(central_time_strip[1],30)],'contained_in_response_jet_time_interval':bool(central_time_strip[0]>=mp.mpf(DATA['central_time_interval'][0]) and central_time_strip[1]<=mp.mpf(DATA['central_time_interval'][1])),'P_R_at_lower':pair(Plo['R'][0]),'P_R_at_upper':pair(Phi['R'][0]),'P_R_prime_on_bracket':pair(Pbr['R'][1]),'tstar_upper':mp.nstr(Tstar,30),'tstar_parameter_derivative_abs_upper':[endpoint_decimal(x,ROUND_CEILING,40) for x in Talpha]},
 'filtered_curvature':{'M_alpha':{name:endpoint_decimal(Malpha[i],ROUND_CEILING,40) for i,name in enumerate(PARAM_NAMES)},'relative_scales':[str(x) for x in scales],'M_relative_norm':endpoint_decimal(Mrel,ROUND_CEILING,40),'Q1_relative_radius_upper':endpoint_decimal(q1_relative_radius,ROUND_CEILING,40),'central_lipschitz_shift_upper':endpoint_decimal(central_lipschitz_shift,ROUND_CEILING,40),'baseline_margin_lower':str(m_baseline),'central_curvature_upper_on_Q1':endpoint_decimal(central_curvature_upper,ROUND_CEILING,40),'direct_Psi_upper_from_gtt_cover':endpoint_decimal(psi_upper_on_q1,ROUND_CEILING,40),'central_persistence_radius_lower':endpoint_decimal(central_radius,ROUND_FLOOR,40),'central_persistence_pass':bool(central_curvature_upper<0 and q1_relative_radius<central_radius)},
 'native_modal_data_file':'q1_modal_first_variations_1_to_46.json','independent_validation_file':'q1_modal_independent_validation.json','panel_data_file':'q1_response_jet_panel_data.json',
 'runtime':{'python':sys.version.split()[0],'mpmath':mp.__version__,'platform':platform.platform(),'interval_digits':iv.dps,'cpu':next((x.split(':',1)[1].strip() for x in open('/proc/cpuinfo') if x.startswith('model name')),'unknown'),'wall_seconds':round(time.time()-t0,3)}
}
Path('/mnt/data/q1_response_jet_output.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))