#!/usr/bin/env python3
"""Interval verification of the first two full Robin-Robin eigenvalue brackets."""
import json, hashlib, platform, sys
from pathlib import Path
import mpmath as mp
ROOT=Path(__file__).resolve().parent
mp.mp.dps=100; mp.iv.dps=80
segs=[(mp.mpf(25),mp.mpf(1)/66),(mp.mpf(1)/4,mp.mpf(32)/66),(mp.mpf(1),mp.mpf(1)/2)]
intervals={
 1:{"k":["2.41899445304027659534634319903694416974166926121183333357507051757055935331452199023659523","2.41899445304027659534634319903694416974186926121183333357507051757055935331452199023659523"],"lambda":["5.85153416383962693045868182874097885198924496279841109885863653431570486446655125069306694","5.85153416383962693045868182874297885198924496279841109885863653431570486446655125069306694"],"signs":[1,-1],"zeros":[0,0]},
 2:{"k":["3.97506264914715939438336807080267273245738993639538653606102615753647198842408060654590931","3.97506264914715939438336807080267273245758993639538653606102615753647198842408060654590931"],"lambda":["15.801123064644832825147229497489063318427793343876043791762555970692695695909267724497306389791","15.801123064644832825147229497489063318429383368935702655520309317921016765002250720471864544406"],"signs":[-1,1],"zeros":[1,1]}
}
def char_iv(k):
 u=mp.iv.mpf([1,1]);v=mp.iv.mpf([4,4])
 for m,h in segs:
  q=k*mp.iv.sqrt(m);z=q*h;c=mp.iv.cos(z);s=mp.iv.sin(z)
  u,v=c*u+s/q*v,-q*s*u+c*v
 return v+4*u
def bounds(x):return mp.mpf(x._mpi_[0]),mp.mpf(x._mpi_[1])
def sign(x):
 lo,hi=bounds(x)
 if lo>0:return 1
 if hi<0:return -1
 return 0
def zero_count(kstr):
 k=mp.iv.mpf([kstr,kstr]);L=k*k
 u=mp.iv.mpf([1,1]);v=mp.iv.mpf([4,4]);total=0
 for m,h in segs:
  q=mp.iv.sqrt(L*m);phi=mp.iv.atan2(u,v/q);plo,phi_hi=bounds(phi)
  if phi_hi<0:phi=phi+mp.iv.pi
  elif plo<0<phi_hi:raise RuntimeError("Pruefer branch ambiguity")
  phase=phi+q*h;lo,hi=bounds(phase);pi_lo,pi_hi=bounds(mp.iv.pi)
  nlo=int(mp.floor(lo/pi_hi));nhi=int(mp.floor(hi/pi_lo))
  if nlo!=nhi:raise RuntimeError("Pruefer count ambiguity")
  total+=nlo
  z=q*h;c=mp.iv.cos(z);s=mp.iv.sin(z)
  u,v=c*u+s/q*v,-q*s*u+c*v
 return total
rows=[]
for n,item in intervals.items():
 signs=[];counts=[]
 for k in item["k"]:
  signs.append(sign(char_iv(mp.iv.mpf([k,k]))));counts.append(zero_count(k))
 if signs!=item["signs"] or counts!=item["zeros"]:raise RuntimeError((n,signs,counts))
 llo,lhi=bounds(mp.iv.mpf(item["lambda"]));klo,khi=map(mp.mpf,item["k"])
 if llo>klo*klo or lhi<khi*khi:raise RuntimeError("lambda interval does not enclose k squared")
 rows.append({"mode":n,"k_interval":item["k"],"lambda_interval":item["lambda"],"characteristic_endpoint_signs":signs,"sturm_zero_counts":counts})
out={"status":"first two full Robin-Robin eigenvalue brackets pass interval characteristic and Sturm-Pruefer checks","environment":{"python":sys.version,"platform":platform.platform(),"mpmath":mp.__version__,"mp_dps":mp.mp.dps,"interval_dps":mp.iv.dps},"source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),"modes":rows}
(ROOT/"full_robin_modes_check.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
