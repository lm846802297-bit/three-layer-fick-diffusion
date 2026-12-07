#!/usr/bin/env python3
"""Interval proof that P_R is negative for t>=1/4 on the full Q1 box."""
import json,hashlib,platform,sys
from pathlib import Path
import mpmath as mp
iv=mp.iv;iv.dps=70;I=iv.mpf
R=Path(__file__).resolve().parent
D=json.loads((R/"q1_postthreshold_modal_edge_input.json").read_text())
PB=json.loads((R/"q1_optical_constants_input.json").read_text())["parameter_box"]
IDX=json.loads((R/"q1_response_jet_modal_archive_index.json").read_text())
SRC=D["source"]
PART=next(x for x in IDX["parts"] if x["part_index"]==1)
assert SRC["github_blob_sha1"]=="3c01bbfaa0bc8fcf152b39aaf9cfd5a21a3104eb"
assert SRC["wrapper_sha256"]==PART["wrapper_sha256"]
assert SRC["compressed_fragment_sha256"]==PART["fragment_sha256"]
assert SRC["native_modal_file_sha256"]==IDX["original_sha256"]
assert SRC["archive_index_blob_sha1"]=="992dad5724cc90cc3f1778298faa4bad1aa510e1"
def box(x):return I([str(x[0]),str(x[1])])
l1=box(D["modal_intervals"]["lambda_1"]);l2=box(D["modal_intervals"]["lambda_2"])
c2=box(D["modal_intervals"]["c_R2"]);l3=box(D["modal_intervals"]["lambda_3"])
dmin=I(PB["D2"][0]);kmax=I(PB["kappa_R"][1]);t=I("0.25")
assert c2.a>0 and l2.a>l1.b and l3.a>l2.b
M2=c2.a*l2.a*(l2.a/l1.b-1)*iv.exp(-l2.b*t)
def B(x):return kmax*(1+2*iv.sqrt(x/dmin))*(x/l1.a-1)*iv.exp(-x*t)
B3=B(l3.a);a=dmin*iv.pi**2;B6=B(a*25)
logder=1/l3.a+1/(l3.a-l1.b)
assert logder.b<t.a
m=5;b=l1.b/a
ratio=((m+1)/m)*(((m+1)**2-b)/(m*m-b))*iv.exp(-a*(2*m+1)/4)
assert ratio.b<1
tail=3*B3+B6/(1-ratio);margin=M2-tail
assert margin.a>0
out={"status":"PASS_Q1_P_R_NEGATIVE_FOR_ALL_T_GE_1_OVER_4",
"time_threshold":"1/4",
"leading_mode_2_magnitude_lower":str(M2),
"tail_n3_to_n5_upper":str(3*B3),
"tail_n6_on_upper":str(B6/(1-ratio)),
"tail_total_upper":str(tail),
"strict_margin_lower":str(margin),
"tail_ratio_upper_from_m5":str(ratio),
"log_B_derivative_upper":str(logder),
"source_payload":SRC,
"source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
"archive_index_sha256":hashlib.sha256((R/"q1_response_jet_modal_archive_index.json").read_bytes()).hexdigest(),
"input_sha256":hashlib.sha256((R/"q1_postthreshold_modal_edge_input.json").read_bytes()).hexdigest(),
"parameter_input_sha256":hashlib.sha256((R/"q1_optical_constants_input.json").read_bytes()).hexdigest(),
"runtime":{"python":sys.version.split()[0],"mpmath":mp.__version__,"interval_digits":iv.dps,
"platform":platform.platform(),"gpu":"not used"}}
(R/"q1_postthreshold_modal_edge_sign_output.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))