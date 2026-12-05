"""Check the interpolated CDF transfer against the exact right-wall resolvent."""
import json, platform, sys
from pathlib import Path
import mpmath as mp
from mpmath import iv
import robin_threshold_cdf_moment_support as support
mp.mp.dps=70; iv.dps=60
K=mp.mpf(4)
LAYERS=[(mp.mpf(25)/66,mp.mpf(1)/5),(mp.mpf(4)/33,mp.mpf(2))]
LAMBDA1=mp.mpf('5.851534163839626930458681828741978852')
L1=mp.mpf('14.233087227404841478236184691341946772')

def matmul(A,B):
 return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def layer(s,w,u):
 q=mp.sqrt(s);x=w*u*q
 return ((mp.cosh(x),u*mp.sinh(x)/q),(q*mp.sinh(x)/u,mp.cosh(x)))
def left_state(s):
 M=matmul(layer(s,*LAYERS[1]),layer(s,*LAYERS[0]))
 return M[0][0]+K*M[0][1],M[1][0]+K*M[1][1]
def right_state(s):
 q=mp.sqrt(s)
 return mp.cosh(q/2)+K*mp.sinh(q/2)/q,q*mp.sinh(q/2)+K*mp.cosh(q/2)
def exact_transfer(q):
 yL,pL=left_state(q*q);yR,pR=right_state(q*q);W=pL*yR+yL*pR
 return mp.mpf(3)/4*(q*q+LAMBDA1)/(q*q+L1)*q*mp.exp(q/2)*yL/W

def main():
 times=[mp.mpf('0.1046212442726266531681922743688493'),mp.mpf('0.115214316249'),mp.mpf('0.01'),mp.mpf('0.025')]
 rows=[]
 for t in times:
  q=1/(4*t);u=mp.sqrt(mp.mpf(1)/16/t);speed=mp.sqrt(t);decay=u/speed
  p=iv.mpc(iv.mpf(str(u)),0)
  box=support.cdf_factor(1,p,iv.mpf(str(speed)),iv.mpf(str(decay))).real
  lo,hi=[mp.mpf(x.strip()) for x in str(box).strip('[]').split(',')]
  exact=exact_transfer(q)
  assert lo<=exact<=hi,(t,lo,exact,hi)
  rows.append({'t':mp.nstr(t,32),'q':mp.nstr(q,24),'support_lower':mp.nstr(lo,30),'support_upper':mp.nstr(hi,30),'direct_resolvent':mp.nstr(exact,30),'contained':True})
 out={'benchmark':{'kappa':'4','widths':['25/66','4/33','1/2'],'diffusion':['25','1/4','1'],'source':'1/2'},'correction':'replace -log(1-v*e3) by -log(1+v*e3) in levy_log','exact_transfer':'U_T(q)=3/4*(q^2+lambda1)/(q^2+L1)*q*exp(q/2)*Y_L(q^2)/W(q^2)','checks':rows,'all_interval_boxes_contain_direct_resolvent':True,'runtime':{'python':sys.version.split()[0],'platform':platform.platform(),'mpmath':mp.__version__,'mp_dps':mp.mp.dps,'iv_dps':iv.dps,'gpu':'not used'}}
 Path('robin_cdf_transfer_resolvent_check_output.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
