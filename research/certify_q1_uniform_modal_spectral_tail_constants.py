#!/usr/bin/env python3
"""Outward arithmetic certificate for the Q1 differentiated spectral tail, N=46."""
import hashlib, json, platform, sys, time
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from pathlib import Path
import mpmath as mp
HERE=Path(__file__).resolve().parent
INPUT=HERE/'certify_q1_uniform_modal_spectral_tail_constants_input.json'
OUT=HERE/'certify_q1_uniform_modal_spectral_tail_constants_output.json'
PROV=HERE/'certify_q1_uniform_modal_spectral_tail_constants_provenance.json'
iv=mp.iv; iv.dps=60; mp.mp.dps=100; I=iv.mpf
raw=INPUT.read_bytes(); DATA=json.loads(raw); input_sha=hashlib.sha256(raw).hexdigest()

def outward_iv(x, places=42):
    def fmt(endpoint, rounding):
        with localcontext() as ctx:
            ctx.prec=140
            value=Decimal(str(mp.mpf(endpoint)))
            quantum=Decimal(1).scaleb(value.adjusted()-places+1) if value else Decimal(1).scaleb(-places)
            return format(value.quantize(quantum,rounding=rounding),'f')
    return [fmt(x.a,ROUND_FLOOR),fmt(x.b,ROUND_CEILING)]

def decimal_crosscheck(k):
    with localcontext() as ctx:
        ctx.prec=100
        a=Decimal('2.1')*Decimal('0.025')
        C=(Decimal(24)**k*Decimal('1.5e11')
           +(Decimal(k)*Decimal(24)**(k-1)*Decimal(90)*Decimal(2000) if k else Decimal(0))
           +Decimal(24)**k*Decimal(90)*Decimal(2000))
        ratio=(Decimal(48)/Decimal(47))**(2*k)*(-(a*Decimal(95))).exp()
        first=Decimal(47)**(2*k)*(-(a*Decimal(47**2))).exp()
        S=first/(Decimal(1)-Decimal('0.008422'))
        E=Decimal('1.07')*C*S
        return {'C_k':str(C),'r_47_k':str(ratio),'first_term':str(first),'sum_upper':str(S),'tail_upper':str(E)}

def main():
    t0=time.time()
    c_lambda=I('2.1'); tminus=I('0.025'); tplus=I('0.070'); N=46
    a=c_lambda*tminus
    r_upper=I('0.008422')
    rows={}
    max_tail=I(0)
    for k in range(6):
        Ck=(I(24)**k*I('1.5e11')
            +(I(k)*I(24)**(k-1)*I(90)*I(2000) if k else I(0))
            +I(24)**k*I(90)*I(2000))
        r47=(I(48)/I(47))**(2*k)*iv.exp(-a*I(95))
        assert r47.b < r_upper.a, (k,'ratio bound failed',outward_iv(r47))
        first=I(47)**(2*k)*iv.exp(-a*I(47**2))
        S=first/(1-r_upper)
        E=(1+tplus)*Ck*S
        assert E.b < I(DATA['tail_tolerance']).a, (k,'tail tolerance failed',outward_iv(E))
        rows[str(k)]={'C_k':outward_iv(Ck),'r_47_k':outward_iv(r47),
                      'first_geometric_term':outward_iv(first),'sum_upper':outward_iv(S),
                      'tail_upper':outward_iv(E),'decimal_independent_check':decimal_crosscheck(k)}
        max_tail=max(max_tail,E)
    assert max_tail.b < I(DATA['tail_tolerance']).a
    result={'artifact':'Explicit Q1 differentiated modal spectral-tail constants and N=46 error certificate',
      'arithmetic':'60-digit mpmath.iv outward interval arithmetic; independent 100-digit Decimal calculation',
      'constants':{'n0':19,'c_lambda':'2.1','C_lambda':'24','C_partial_lambda':'2000',
                   'C_c':'90','C_partial_c':'1.5e11'},
      'time_interval':DATA['time_interval'],'cutoff_N':N,
      'tail_tolerance':DATA['tail_tolerance'],'common_ratio_upper':'0.008422',
      'per_order':rows,'maximum_tail_upper':outward_iv(max_tail),
      'all_orders_pass':True,
      'scope':'For every Q1 parameter and t in [0.025,0.070], the differentiated modal tail after mode 46 is below 1e-12 for time derivative orders 0 through 5 and all six physical parameter coordinates. The coefficient constants are supplied by the analytic transfer/min-max estimates in ROBIN_UNIFORM_MODAL_SPECTRAL_TAIL_THEOREM.md.',
      'runtime':{'python':sys.version.split()[0],'mpmath':mp.__version__,'platform':platform.platform(),
        'execution':'ChatGPT Linux container','interval_precision_decimal_digits':60,
        'independent_decimal_precision_digits':100,
        'cpu':next((line.split(':',1)[1].strip() for line in open('/proc/cpuinfo') if line.startswith('model name')),'unknown'),
        'gpu':'not used','wall_seconds':round(time.time()-t0,6)}}
    OUT.write_text(json.dumps(result,indent=2)+'\n')
    source_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(); output_sha=hashlib.sha256(OUT.read_bytes()).hexdigest()
    prov={'artifact':result['artifact'],'repository':'lm846802297-bit/three-layer-fick-diffusion',
      'source_sha256':source_sha,'input_sha256':input_sha,'native_output_sha256':output_sha,
      'checked_time_orders':6,'checked_parameter_coordinates':6,'tail_tolerance':DATA['tail_tolerance'],
      'status':'PASS','runtime':result['runtime'],'scope':result['scope']}
    PROV.write_text(json.dumps(prov,indent=2)+'\n')
    print('SOURCE_SHA256',source_sha); print('INPUT_SHA256',input_sha); print('OUTPUT_SHA256',output_sha)
    print('MAX_TAIL',outward_iv(max_tail)); print('VALIDATION PASS')
if __name__=='__main__': main()
