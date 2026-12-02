import csv,json,mpmath as mp,sys,platform
mp.mp.dps=60
N=int(sys.argv[1]) if len(sys.argv)>1 else 800
base='.'
with open(f'robin_first_edge_q_constants_N{N}.json') as f: const=json.load(f)
with open(f'robin_first_edge_q_spectral_N{N}.csv') as f: rows=list(csv.DictReader(f))
eta=[mp.mpf(r['eta']) for r in rows]
BT=[mp.mpf(r['BT']) for r in rows]
rho2=mp.mpf(const['rho2'])
def q_edge(t):
 ex=[mp.exp(-e*t) for e in eta]
 f=mp.fsum(b*x for b,x in zip(BT,ex))
 fp=mp.fsum(-e*b*x for e,b,x in zip(eta,BT,ex))
 F=1-mp.fsum(b/e*x for b,e,x in zip(BT,eta,ex))
 I=mp.fsum(b*(mp.exp(-e*t)-mp.exp(-rho2*t))/(rho2-e) for b,e in zip(BT,eta))
 Ip=f-rho2*I; Ipp=fp-rho2*Ip
 h=f/F; A=-(fp/F-h*h)
 Q=Ipp/F-2*h*Ip/F+(h*h+A)*(I/F)
 lhs=I/f; rhs=(rho2+h+A/h)/((rho2+h)**2+A)
 return Q,lhs/rhs,h,A
lo=mp.mpf('0.01765'); hi=mp.mpf('0.01770')
qlo=q_edge(lo)[0]; qhi=q_edge(hi)[0]
assert qlo<0<qhi
for _ in range(180):
 mid=(lo+hi)/2
 if q_edge(mid)[0]<0: lo=mid
 else: hi=mid
root=(lo+hi)/2
print('CACHED_MODE_FIRST_EDGE_ROOT_REFINEMENT')
print('N',N,'rho2',mp.nstr(rho2,30))
print('root_bisection_bracket_finite_mode_only',mp.nstr(lo,45),mp.nstr(hi,45))
print('Q_initial_bracket_left',mp.nstr(qlo,25),'Q_initial_bracket_right',mp.nstr(qhi,25))
for ts in ['0.01765','0.01767','0.017672','0.0176721692873908187','0.017675','0.01768','0.01770','0.018']:
 Q,ratio,h,A=q_edge(mp.mpf(ts))
 print(ts,'Q',mp.nstr(Q,22),'Qratio',mp.nstr(ratio,22),'h',mp.nstr(h,18),'A',mp.nstr(A,18))
print('root_Q',mp.nstr(q_edge(root)[0],15),'root_Qratio',mp.nstr(q_edge(root)[1],30))
print('STATUS: FINITE_N_MODE POINT ROOT REFINEMENT ONLY; NOT AN OUTWARD INTERVAL ENCLOSURE; ROOTS/RESIDUES INHERITED FROM CACHED CSV')
