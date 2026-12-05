from fractions import Fraction as F
import json,platform,sys,hashlib,time
from pathlib import Path
from mpmath import iv
import robin_threshold_cdf_moment_support as c
iv.dps=60
TLO=F('0.10462124');THI=F('0.10462125')
def fbox(a,b=None):
    if b is None:return iv.mpf(a.numerator)/a.denominator
    return iv.mpf([iv.mpf(a.numerator)/a.denominator,iv.mpf(b.numerator)/b.denominator])
def jets(t):
    u=1/(4*iv.sqrt(t));J=c.moments_u(1,u);m=[v/J[0] for v in J]
    k2=m[2]-m[1]**2;k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    g=c.L1+(u*u+m[1])/t;hp=k2/t**2;hpp=k3/t**3
    return g,hp,hpp,u
def main():
    start=time.time();lo=fbox(TLO);hi=fbox(THI);gl=jets(lo);gh=jets(hi)
    gaplo=gl[0];gaphi=gh[0]
    assert gaplo.a>0 and gaphi.b<0,(gaplo,gaphi)
    Alo=-gl[1];Ahi=-gh[1]
    assert Alo.a>0 and Ahi.a>0,(Alo,Ahi)
    out={'status':'PASS_CORRECTED_THRESHOLD_BRACKET',
      't_star_bracket':[str(TLO),str(THI)],
      'gap_at_lower':[str(gaplo.a),str(gaplo.b)],
      'gap_at_upper':[str(gaphi.a),str(gaphi.b)],
      'A_at_lower':str(Alo),'A_at_upper':str(Ahi),
      'u_T_at_bracket':[str(gl[3].a),str(gh[3].a)],
      'quadrature':{'nodes':len(c.NODES),'step':'1/32','cutoff':8,'raw_moment_outward_radius':'1.3e-10','validity':'0.65<=u_T<=4'},
      'runtime':{'environment':'ChatGPT Linux container','python':sys.version.split()[0],'platform':platform.platform(),'mpmath':__import__('mpmath').__version__,'iv_digits':iv.dps,'cpu':next((x.split(':',1)[1].strip() for x in open('/proc/cpuinfo') if x.startswith('model name')),'unknown'),'gpu':'not used','wall_seconds':time.time()-start},
      'support_sha256':hashlib.sha256(Path(c.__file__).read_bytes()).hexdigest()}
    Path('robin_corrected_threshold_bracket_check_output.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
