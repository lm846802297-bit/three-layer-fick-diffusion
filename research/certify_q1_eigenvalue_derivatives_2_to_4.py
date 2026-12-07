#!/usr/bin/env python3
"""Continuous-Q1 six-coordinate eigenvalue-gradient intervals for modes 2--4."""
import hashlib, json, platform, sys, time
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from pathlib import Path
import mpmath as mp
HERE=Path(__file__).resolve().parent
INPUT=HERE/'certify_q1_eigenvalue_derivatives_2_to_4_input.json'
OUT=HERE/'certify_q1_eigenvalue_derivatives_2_to_4_output.json'
PROV=HERE/'certify_q1_eigenvalue_derivatives_2_to_4_provenance.json'
iv=mp.iv; iv.dps=60; mp.mp.dps=100; I=iv.mpf
class Dual:
    def __init__(self,v,g=None): self.v=v; self.g=list(g if g is not None else [I(0) for _ in range(7)])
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

def coerce(x): return x if isinstance(x,Dual) else Dual(I(x))
def dsin(x): return Dual(iv.sin(x.v),[iv.cos(x.v)*q for q in x.g])
def dcos(x): return Dual(iv.cos(x.v),[-iv.sin(x.v)*q for q in x.g])
def dsqrt(x):
    r=iv.sqrt(x.v); return Dual(r,[q/(2*r) for q in x.g])
def layer(k,h,d):
    sd=dsqrt(d); q=k*h/sd; s=dsin(q); c=dcos(q)
    return [[c,s/(sd*k)],[-sd*k*s,c]]
def matvec(A,v): return [sum((A[i][q]*v[q] for q in range(2)),Dual(I(0))) for i in range(2)]
raw=INPUT.read_bytes(); DATA=json.loads(raw); input_sha=hashlib.sha256(raw).hexdigest()
EPS=I(['-1e-10','1e-10'])
physical=[I(25)*(1+EPS),I('.25')*(1+EPS),I(1)*(1+EPS),I(25)/66*(1+EPS),I(4)*(1+EPS),I(['3.9999999931','4.0000000069'])]
pars=[Dual(v,[I(1) if j==i else I(0) for j in range(6)]+[I(0)]) for i,v in enumerate(physical)]
D1,D2,D3,z,kL,kR=pars; hs=[z,Dual(I('.5'))-z,Dual(I('.5'))]; Ds=[D1,D2,D3]
def residual(k):
    state=[Dual(I(1)),kL]
    for j in range(3): state=matvec(layer(k,hs[j],Ds[j]),state)
    return kR*state[0]+state[1]
def outward(x,rounding,places=34):
    with localcontext() as ctx:
        ctx.prec=120; quantum=Decimal(1).scaleb(-places)
        return format(Decimal(str(mp.mpf(x))).quantize(quantum,rounding=rounding),'f')
def pair(x): return [outward(x.a,ROUND_FLOOR),outward(x.b,ROUND_CEILING)]

def mp_residual(k, p):
    D1m,D2m,D3m,zm,kLm,kRm=p; y=mp.mpf(1); flux=kLm
    for hj,d in [(zm,D1m),(mp.mpf('.5')-zm,D2m),(mp.mpf('.5'),D3m)]:
        sd=mp.sqrt(d); q=k*hj/sd; s=mp.sin(q); c=mp.cos(q)
        y,flux=y*c+flux/(sd*k)*s,-sd*k*y*s+flux*c
    return kRm*y+flux

def mp_lambda(p,center):
    c=mp.mpf(center)
    k=mp.findroot(lambda x:mp_residual(x,p),(c-mp.mpf('1e-4'),c+mp.mpf('1e-4')),solver='secant',tol=mp.mpf('1e-75'),verify=True,maxsteps=40)
    return k*k

def main():
    t0=time.time(); results={}; validation={}; checked=0
    base=[mp.mpf(25),mp.mpf('.25'),mp.mpf(1),mp.mpf(25)/66,mp.mpf(4),mp.mpf(4)]
    for ns in ['2','3','4']:
        K=I(DATA['root_intervals_k'][ns]);
        Fp=residual(Dual(K)); Fk=residual(Dual(K,[I(0)]*6+[I(1)])).g[6]
        assert not (Fk.a<=0<=Fk.b),(ns,'Fk contains zero')
        dk=[-q/Fk for q in Fp.g[:6]]
        dl=[2*K*q for q in dk]
        names=['D1','D2','D3','z','kappa_L','kappa_R']
        results[ns]={'root_k':pair(K),'root_lambda':pair(K*K),'F_k':pair(Fk),
                     'dlambda':{name:pair(v) for name,v in zip(names,dl)}}
        validation[ns]={}
        center=str((mp.mpf(DATA['root_intervals_k'][ns][0])+mp.mpf(DATA['root_intervals_k'][ns][1]))/2)
        for a,name in enumerate(names):
            def f(x,a=a):
                p=list(base); p[a]=x; return mp_lambda(p,center)
            val=mp.diff(f,base[a],method='step',addprec=35)
            lo,hi=map(mp.mpf,results[ns]['dlambda'][name])
            assert lo<=val<=hi,(ns,name,mp.nstr(val,50),mp.nstr(lo,50),mp.nstr(hi,50))
            validation[ns][name]=mp.nstr(val,55); checked+=1
    result={'artifact':'Q1 continuous-box six-coordinate eigenvalue derivative intervals for modes 2--4',
      'arithmetic':'60-digit mpmath.iv outward interval arithmetic with seven-slot forward-mode interval duals',
      'parameter_box':DATA['parameter_box'],'mode_range':[2,4],'modes':results,
      'benchmark_point_cross_check':{'method':'Independent 90-digit mpmath.diff of the complete root-solving eigenvalue pipeline.',
       'checked_derivative_count':checked,'all_reference_values_inside_Q1_intervals':True,'reference_values':validation},
      'scope':'Six-coordinate eigenvalue-gradient enclosures for modes 2--4. Mode 1 is covered by the archived Q1 lambda1 gradient certificate; modes 5--46 are covered by the companion 5--46 modal derivative certificate.',
      'runtime':{'python':sys.version.split()[0],'mpmath':mp.__version__,'platform':platform.platform(),
       'execution':'ChatGPT Linux container','interval_precision_decimal_digits':60,'independent_precision_decimal_digits':90,
       'cpu':next((line.split(':',1)[1].strip() for line in open('/proc/cpuinfo') if line.startswith('model name')),'unknown'),
       'gpu':'not used','wall_seconds':round(time.time()-t0,6)}}
    OUT.write_text(json.dumps(result,separators=(',',':'))+'\n')
    source_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(); output_sha=hashlib.sha256(OUT.read_bytes()).hexdigest()
    prov={'artifact':result['artifact'],'repository':'lm846802297-bit/three-layer-fick-diffusion',
      'source_sha256':source_sha,'input_sha256':input_sha,'native_output_sha256':output_sha,
      'checked_derivative_count':checked,'status':'PASS' if checked==18 else 'FAIL','runtime':result['runtime'],'scope':result['scope']}
    PROV.write_text(json.dumps(prov,indent=2)+'\n')
    print('SOURCE_SHA256',source_sha); print('INPUT_SHA256',input_sha); print('OUTPUT_SHA256',output_sha)
    print('VALIDATION',checked,'all enclosed')
if __name__=='__main__': main()
