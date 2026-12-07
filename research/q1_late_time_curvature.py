#!/usr/bin/env python3
import json,hashlib,platform,sys,time
from decimal import Decimal,localcontext,ROUND_FLOOR,ROUND_CEILING
from pathlib import Path
import mpmath as mp
mp.mp.dps=100
iv=mp.iv;iv.dps=60;I=iv.mpf
B=Path('/mnt/data')
MODAL_PATH=B/'q1_modal_first_variations_1_to_46.json'
INPUT_PATH=B/'q1_response_jet_input.json'
LATE_INPUT_PATH=B/'q1_late_time_curvature_input.json'
MODAL=json.loads(MODAL_PATH.read_text())
INPUT=json.loads(INPUT_PATH.read_text())
LATE_INPUT=json.loads(LATE_INPUT_PATH.read_text())
INPUT_SHA256=hashlib.sha256(INPUT_PATH.read_bytes()).hexdigest()
LATE_INPUT_SHA256=hashlib.sha256(LATE_INPUT_PATH.read_bytes()).hexdigest()
MODAL_SHA256=hashlib.sha256(MODAL_PATH.read_bytes()).hexdigest()

def endpoint(x,rounding,nd=40):
    with localcontext() as c:
        c.prec=130; d=Decimal(mp.nstr(mp.mpf(x),120))
        q=Decimal(1).scaleb(d.adjusted()-nd+1) if d else Decimal(1).scaleb(-nd)
        return format(d.quantize(q,rounding=rounding),'f')
def pair(x,nd=40): return [endpoint(x.a,ROUND_FLOOR,nd),endpoint(x.b,ROUND_CEILING,nd)]
def lo(x):
    v=mp.mpf(x.a);return v-abs(v)*mp.mpf('1e-80')-mp.mpf('1e-90')
def hi(x):
    v=mp.mpf(x.b);return v+abs(v)*mp.mpf('1e-80')+mp.mpf('1e-90')
def absup(x):return max(abs(lo(x)),abs(hi(x)))

# Exact Q1 physical-coordinate interval enclosure.
eps=I(['-'+INPUT['parameter_box']['relative_half_width'],INPUT['parameter_box']['relative_half_width']])
D1=I(25)*(1+eps);D2=I('.25')*(1+eps);D3=I(1)*(1+eps)
z=I(25)/66*(1+eps);kL=I(4)*(1+eps);kR=I(INPUT['parameter_box']['kappa_R'])
RL=z/D1+(I('.5')-z)/D2+1/kL
RR=I('.5')/D3+1/kR
S=RL+RR
a={'L':RR/S,'R':RL/S}
RLa=[-z/D1**2,-(I('.5')-z)/D2**2,I(0),1/D1-1/D2,-1/kL**2,I(0)]
RRa=[I(0),I(0),-I('.5')/D3**2,I(0),I(0),-1/kR**2]
a_alpha={
 'L':[(RRa[j]*RL-RR*RLa[j])/(S*S) for j in range(6)],
 'R':[(RLa[j]*RR-RL*RRa[j])/(S*S) for j in range(6)]
}

modes=[]
for n in range(1,47):
 d=MODAL[str(n)]
 modes.append({
  'lambda':I(d['lambda']),
  'dlambda':[I(d['dlambda'][name]) for name in ['D1','D2','D3','z','kappa_L','kappa_R']],
  'cL':I(d['c_L']),'cR':I(d['c_R']),
  'dcL':[I(d['dc_L'][name]) for name in ['D1','D2','D3','z','kappa_L','kappa_R']],
  'dcR':[I(d['dc_R'][name]) for name in ['D1','D2','D3','z','kappa_L','kappa_R']]
 })

# Tail envelope on t>=0.025, with t_+=0.12.
tail=[];tc=INPUT['tail_constants'];tmin=I(INPUT['central_time_interval'][0]);ratio=I(tc['geometric_ratio_upper']);tplus=I(INPUT['threshold_tail_time_upper']);aa=I(tc['c_lambda'])*tmin
for k in range(6):
 Ck=I(tc['C_lambda'])**k*I(tc['C_partial_c'])+(I(k)*I(tc['C_lambda'])**(k-1)*I(tc['C_c'])*I(tc['C_partial_lambda']) if k else I(0))+I(tc['C_lambda'])**k*I(tc['C_c'])*I(tc['C_partial_lambda'])
 first=I(47)**(2*k)*iv.exp(-aa*I(47**2))
 tail.append((1+tplus)*Ck*first/(1-ratio))

def response(t):
 A={s:[a[s].copy() if hasattr(a[s],'copy') else a[s] for _ in range(6)] for s in ['L','R']}
 # Reset derivative orders, with static a_i at order zero.
 A={s:[I(0) for _ in range(6)] for s in ['L','R']}
 Aa={s:[[I(0) for _ in range(6)] for _ in range(6)] for s in ['L','R']}
 for side in ['L','R']:
  A[side][0]=a[side]
  for j in range(6):Aa[side][j][0]=a_alpha[side][j]
 for d in modes:
  lam=d['lambda'];la=d['dlambda'];E=iv.exp(-lam*t)
  for side,c,ca in [('L',d['cL'],d['dcL']),('R',d['cR'],d['dcR'])]:
   A[side][0]-=c*E
   for j in range(6):Aa[side][j][0]-=E*(ca[j]-t*c*la[j])
   lp=I(1)
   for k in range(1,6):
    lp*=lam;sgn=1 if k%2 else -1
    A[side][k]+=sgn*c*lp*E
    for j in range(6):
     term=lp*ca[j]+I(k)*c*lam**(k-1)*la[j]-t*c*lp*la[j]
     Aa[side][j][k]+=sgn*E*term
 for side in ['L','R']:
  for k in range(6):
   mag=endpoint(tail[k].b,ROUND_CEILING,80);A[side][k]+=I(['-'+mag,mag])
   for j in range(6):Aa[side][j][k]+=I(['-'+mag,mag])
 F={s:[I(0) for _ in range(6)] for s in ['L','R']}
 Fa={s:[[I(0) for _ in range(6)] for _ in range(6)] for s in ['L','R']}
 for side in ['L','R']:
  av=a[side]
  for k in range(6):
   F[side][k]=A[side][k]/av
   for j in range(6):Fa[side][j][k]=Aa[side][j][k]/av-A[side][k]*a_alpha[side][j]/av**2
 lam1=modes[0]['lambda'];la1=modes[0]['dlambda']
 P={s:[I(0) for _ in range(4)] for s in ['L','R']}
 Pa={s:[[I(0) for _ in range(3)] for _ in range(6)] for s in ['L','R']}
 for side in ['L','R']:
  for j in range(4):P[side][j]=F[side][j+1]+F[side][j+2]/lam1
  for q in range(6):
   for j in range(3):Pa[side][q][j]=Fa[side][q][j+1]+Fa[side][q][j+2]/lam1-F[side][j+2]*la1[q]/lam1**2
 return P,Pa

# Adaptive late compact cover: broad panels first, then finer panels close to t*.
segments=[(x['left'],x['right'],int(x['panels'])) for x in LATE_INPUT['late_compact_segments']]
pmin={'L':mp.inf,'R':mp.inf};glo=mp.inf;ghi=-mp.inf;g3=mp.mpf(0);records=[]
t0=time.time()
for seg,(ls,rs,npan) in enumerate(segments):
 L=mp.mpf(ls);R=mp.mpf(rs)
 for q in range(npan):
  tl=L+(R-L)*q/npan;tr=L+(R-L)*(q+1)/npan
  t=I([mp.nstr(tl,60),mp.nstr(tr,60)])
  P,Pa=response(t)
  for side in ['L','R']:pmin[side]=min(pmin[side],lo(P[side][0]))
  gtt=I(0);gttt=I(0)
  for side,sgn in [('R',1),('L',-1)]:
   p0,p1,p2,p3=P[side]
   gtt+=sgn*(p2/p0-(p1/p0)**2)
   gttt+=sgn*(p3/p0-3*p1*p2/p0**2+2*(p1/p0)**3)
  glo=min(glo,lo(gtt));ghi=max(ghi,hi(gtt));g3=max(g3,absup(gttt))
  records.append({'segment':seg,'panel':q,'t':pair(t),'P_R':pair(P['R'][0]),'gtt':pair(gtt)})
 if pmin['R']<=0:raise RuntimeError(('P_R positivity fails',seg,pmin['R']))
 print('late segment',seg,'P_R min so far',mp.nstr(pmin['R'],20),'gtt upper',mp.nstr(ghi,20),flush=True)

# Threshold-neighbourhood endpoint inequality for P_R.
th=I(LATE_INPUT['threshold_bracket'])
Pth,Path= response(th)
PRp=Pth['R'][1];PRpp=Pth['R'][2]
Amin=-hi(PRp);Amax=-lo(PRp);H2=absup(PRpp)
pLmin=lo(Pth['L'][0]);BL1=absup(Pth['L'][1]);BL2=absup(Pth['L'][2])
BLcurv=BL2/pLmin+BL1**2/pLmin**2
delta=mp.mpf(LATE_INPUT['threshold_bracket'][1])-mp.mpf(LATE_INPUT['threshold_bracket'][0])
r=(Amin/Amax)**2
delta_critical=r*Amin/H2
endpoint_upper=H2/(Amin*delta)-r/delta**2+BLcurv

result={
 'artifact':'Q1 late-time compact curvature and moving-threshold endpoint certificate','main_input_sha256':INPUT_SHA256,'late_input_sha256':LATE_INPUT_SHA256,'modal_data_sha256':MODAL_SHA256,
 'late_compact_interval':['0.070','0.10460'],'segments':[{'interval':x[:2],'panels':x[2]} for x in segments],
 'late_compact_panel_count':len(records),'late_compact_panel_intervals':[[x[0],x[1],x[2]] for x in segments],
 'P_L_lower':endpoint(pmin['L'],ROUND_FLOOR,40),'P_R_lower':endpoint(pmin['R'],ROUND_FLOOR,40),
 'gtt_interval': [endpoint(glo,ROUND_FLOOR,40),endpoint(ghi,ROUND_CEILING,40)],
 'gttt_abs_upper':endpoint(g3,ROUND_CEILING,40),
 'threshold_bracket':LATE_INPUT['threshold_bracket'],
 'threshold_P_R_prime':pair(PRp),'threshold_P_R_second_abs_upper':endpoint(H2,ROUND_CEILING,40),
 'threshold_P_L_lower':endpoint(pLmin,ROUND_FLOOR,40),
 'threshold_P_L_prime_abs_upper':endpoint(BL1,ROUND_CEILING,40),
 'threshold_P_L_second_abs_upper':endpoint(BL2,ROUND_CEILING,40),
 'threshold_P_L_log_curvature_abs_upper':endpoint(BLcurv,ROUND_CEILING,40),
 'threshold_A_min':endpoint(Amin,ROUND_FLOOR,40),'threshold_A_max':endpoint(Amax,ROUND_CEILING,40),
 'threshold_delta_max':str(delta),'threshold_delta_critical_lower':endpoint(delta_critical,ROUND_FLOOR,40),
 'threshold_curvature_upper_for_gtt':endpoint(endpoint_upper,ROUND_CEILING,40),
 'threshold_neighborhood_pass':bool(delta<delta_critical and endpoint_upper<0),
 'panel_data_file':'q1_late_time_curvature_panel_data.json','input_file':'q1_late_time_curvature_input.json',
 'runtime':{'python':sys.version.split()[0],'mpmath':mp.__version__,'platform':platform.platform(),'interval_digits':iv.dps,'cpu':next((x.split(':',1)[1].strip() for x in open('/proc/cpuinfo') if x.startswith('model name')),'unknown'),'gpu':'not used','wall_seconds':round(time.time()-t0,3)}
}
(B/'q1_late_time_curvature_panel_data.json').write_text(json.dumps(records,separators=(',',':'))+'\n')
(B/'q1_late_time_curvature_output.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='panel_data'},indent=2))