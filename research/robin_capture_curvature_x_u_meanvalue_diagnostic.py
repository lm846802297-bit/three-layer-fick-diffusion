"""Single-box test of a centered u-parameter mean-value enclosure for X."""
from fractions import Fraction as F
import importlib.util, json, platform, sys, time, hashlib
from pathlib import Path
base=Path(__file__).with_name('robin_capture_curvature_mean_value.py')
spec=importlib.util.spec_from_file_location('curvature_moments',base)
c=importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
c.ERR=c.iv.mpf('1.3e-10'); c.ERROR=c.iv.mpf([-c.ERR,c.ERR])
def moments_u(theta,u):
    d=c.DX+theta*c.DELTA; speed=d/(2*u); decay=u.a/speed.b
    J=[sum((coef*u**p for p,coef in c.POLYS[k]),c.ZERO) for k in range(5)]
    for y,w in c.NODES:
        p=c.iv.mpc(u,y); inc=w*(c.cdf_factor(theta,p,speed,decay)-1); H=c.iv.mpc(-y*y,2*u*y)
        for k in range(5): J[k]+=inc.real; inc*=H
    return [v+c.ERROR for v in J]
def phi_and_du(theta,u,lam):
    d=c.DX+theta*c.DELTA; beta=d*d/4; t=beta/(u*u)
    J=moments_u(theta,u); m=[v/J[0] for v in J]
    k2=m[2]-m[1]**2; k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    k4=m[4]-4*m[1]*m[3]-3*m[2]**2+12*m[1]**2*m[2]-6*m[1]**4
    a=m[1]+c.iv.mpf('.5'); b=k2+2*u*u-c.iv.mpf('.5')
    cc=k3-6*u*u+1; dd=k4+24*u*u-3
    z=-t/(2*beta)+lam*t*t/beta+t*a/beta
    zp=-1/(2*beta)+2*lam*t/beta+(2*a+b)/beta
    zpp=2*lam/beta+(2*a+4*b+cc)/(beta*t)
    zppp=(6*b+6*cc+dd)/(beta*t*t)
    phi=zpp/(1+z)-(zp/(1+z))**2
    phit=zppp/(1+z)-3*zp*zpp/(1+z)**2+2*zp**3/(1+z)**3
    return phi,phit*(-2*beta/u**3)
u0=F(28,11); width=F(1,1000); u1=u0+width
ua=c.rat(u0); ub=c.rat(u1); um=c.rat(u0+width/2)
pm,_=phi_and_du(0,um,c.R1)
_,dp=phi_and_du(0,c.iv.mpf([ua,ub]),c.R1)
M=max(abs(dp.a),abs(dp.b)); radius=M*c.rat(width/2)
upper=pm.b+radius.b
result={'status':'SINGLE_BOX_DIAGNOSTIC_ONLY','component':'X; theta=0',
 'u_interval':[str(u0),str(u1)],'time_relation':'t=beta_X/u_X^2',
 'quadrature':{'step':'1/32','cutoff':8,'nodes':257,'outward_raw_moment_radius':'1.3e-10','validity':'u_X<=4'},
 'phi_mid_interval':[str(pm.a),str(pm.b)],'dphi_du_interval':[str(dp.a),str(dp.b)],
 'mean_value_radius':str(radius),'phi_upper_from_mean_value':str(upper),
 'runtime':{'python':sys.version.split()[0],'platform':platform.platform(),
 'mpmath':__import__('mpmath').__version__,'interval_digits':c.iv.dps,'gpu':'not used'},
 'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
print(json.dumps(result,indent=2))
