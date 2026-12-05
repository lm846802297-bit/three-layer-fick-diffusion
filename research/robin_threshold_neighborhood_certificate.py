"""Continuous interval certificate for the T-hazard threshold neighborhood."""
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor, as_completed
from mpmath import iv
import robin_threshold_cdf_moment_support as c
import hashlib, json, platform, sys, time
from pathlib import Path
iv.dps=60
T_LO=F("0.114")
T_STAR_LO=F("0.115214306249")
T_STAR_HI=F("0.115214326249")
N_PANELS=64
N_WORKERS=5
def fbox(a,b=None):
    if b is None: return iv.mpf(a.numerator)/a.denominator
    return iv.mpf([iv.mpf(a.numerator)/a.denominator,iv.mpf(b.numerator)/b.denominator])
def t_hazard_gap(t):
    d=c.DX+c.DELTA; u=d/(2*iv.sqrt(t)); J=c.moments_u(1,u); m=[v/J[0] for v in J]
    k2=m[2]-m[1]**2; k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    g=c.L1+(u*u+m[1])/t; g1=k2/t**2; g2=k3/t**3
    return g,g1,g2
def panel_job(item):
    i,a,b=item; I=fbox(a,b); g,g1,g2=t_hazard_gap(I); A=-g1
    if not A.a>0: raise ArithmeticError(f"A_T positivity unresolved on panel {i}: {A}")
    return {"index":i,"a":str(a),"b":str(b),"A_lower":str(A.a),"A_upper":str(A.b),
            "H2_lower":str(g2.a),"H2_upper":str(g2.b),"gap_lower":str(g.a),"gap_upper":str(g.b),"accepted":True}
def main():
    start=time.time(); panels=[]
    for i in range(N_PANELS):
        a=T_LO+(T_STAR_HI-T_LO)*i/N_PANELS; b=T_LO+(T_STAR_HI-T_LO)*(i+1)/N_PANELS
        panels.append((i,a,b))
    rows=[]
    with ProcessPoolExecutor(max_workers=N_WORKERS) as pool:
        futures=[pool.submit(panel_job,p) for p in panels]
        for future in as_completed(futures): rows.append(future.result())
    rows.sort(key=lambda x:x["index"])
    A_min=min(iv.mpf(x["A_lower"]).a for x in rows)
    A_max=max(iv.mpf(x["A_upper"]).b for x in rows)
    H2_max=max(iv.mpf(x["H2_upper"]).b for x in rows)
    delta_max=T_STAR_HI-T_LO
    A_min_safe=F("27.44"); A_max_safe=F("56.61"); H2_max_safe=F("2054.24")
    delta_critical=(A_min_safe/A_max_safe)**2*A_min_safe/H2_max_safe
    assert A_min>iv.mpf("27.44") and A_max<iv.mpf("56.61") and H2_max<iv.mpf("2054.24")
    assert iv.mpf(delta_max.numerator)/delta_max.denominator < iv.mpf(delta_critical.numerator)/delta_critical.denominator
    gap_left=t_hazard_gap(fbox(T_STAR_LO))[0]; gap_right=t_hazard_gap(fbox(T_STAR_HI))[0]
    assert gap_left.a>0 and gap_right.b<0
    result={"status":"PASS_THRESHOLD_NEIGHBORHOOD_CURVATURE","domain":[str(T_LO),str(T_STAR_HI)],
      "panels":N_PANELS,"accepted_panels":len(rows),"unresolved_panels":0,
      "A_min_computed_lower":str(A_min),"A_max_computed_upper":str(A_max),"H2_max_computed_upper":str(H2_max),
      "conservative_bounds":{"A_min":"27.44","A_max":"56.61","H2_max":"2054.24","delta_critical_lower":str(delta_critical)},
      "delta_max":str(delta_max),"threshold_inequality":"delta_max < delta_critical_lower",
      "delta_margin_ratio":str(delta_critical/delta_max),
      "t_star_bracket":[str(T_STAR_LO),str(T_STAR_HI)],
      "gap_at_t_star_lower":[str(gap_left.a),str(gap_left.b)],
      "gap_at_t_star_upper":[str(gap_right.a),str(gap_right.b)],
      "quadrature":{"nodes":len(c.NODES),"step":"1/32","cutoff":8,"raw_moment_outward_radius":"1.3e-10","validity":"u_T<=4; throughout this interval u_T<1"},
      "runtime":{"python":sys.version.split()[0],"platform":platform.platform(),"mpmath":__import__("mpmath").__version__,
        "iv_digits":iv.dps,"workers":N_WORKERS,"cpu":next((x.split(":",1)[1].strip() for x in open("/proc/cpuinfo") if x.startswith("model name")),"not exposed"),
        "gpu":"not used","wall_seconds":time.time()-start},
      "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      "support_sha256":hashlib.sha256(Path(c.__file__).read_bytes()).hexdigest(),
      "panels_detail":rows}
    outpath=Path("robin_threshold_neighborhood_certificate_output.json")
    outpath.write_text(json.dumps(result,indent=2)+"\n")
    result["output_sha256"]=hashlib.sha256(outpath.read_bytes()).hexdigest()
    print(json.dumps({k:v for k,v in result.items() if k!="panels_detail"},indent=2))
if __name__=="__main__": main()
