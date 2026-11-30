"""Independent outward-interval recheck of the optical endpoint and compact bridge."""
from robin_Dprime_origin_certificate_replay import *
import time, csv

def c2(t):
    S=zS(t,5); m=[None]+[S[k]/S[0] for k in range(1,5)]
    return -m[4]+4*m[1]*m[3]+3*m[2]**2-12*m[1]**2*m[2]+6*m[1]**4
def c3(t):
    S=zS(t,6); m=[None]+[S[k]/S[0] for k in range(1,6)]
    return m[5]-5*m[1]*m[4]-10*m[2]*m[3]+20*m[1]**2*m[3]+30*m[1]*m[2]**2-60*m[1]**3*m[2]+24*m[1]**5
def c4(t):
    S=zS(t,7); m=[None]+[S[k]/S[0] for k in range(1,7)]
    return (120*m[1]**6-360*m[1]**4*m[2]+120*m[1]**3*m[3]+270*m[1]**2*m[2]**2-30*m[1]**2*m[4]-120*m[1]*m[2]*m[3]+6*m[1]*m[5]-30*m[2]**3+15*m[2]*m[4]+10*m[3]**2-m[6])
def h3(t):
    fs,F=xfs(t,4); r=[v/F for v in fs]; x,y,z,w=r
    return w-4*x*z-3*y**2+12*x**2*y-6*x**4
def h4(t):
    fs,F=xfs(t,5); r=[v/F for v in fs]; x,y,z,w,v=r
    return v-5*x*w-10*y*z+20*x*x*z+30*x*y*y-60*x**3*y+24*x**5
def h5(t):
    fs,F=xfs(t,6); r=[v/F for v in fs]; x,y,z,w,v,u=r
    # Correct fifth derivative, independently checked by SymPy.
    return u-6*x*v-15*y*w-10*z*z+30*x*x*w+120*x*y*z+30*y**3-120*x**3*z-270*x*x*y*y+360*x**4*y-120*x**6
def absup(v): return max(abs(lo(v)),abs(hi(v)))
def Ccurv(t):
    S=zS(t,3); s0,s1,s2=S
    return (s1/s0)**2-s2/s0
def hprime(t):
    fs,F=xfs(t,2); f,fp=fs; h=f/F
    return fp/F-h**2
def Dfun(r):
    return Ccurv(zI-r)-Ccurv(zI+r)-(hprime(aI+r)-hprime(aI-r))
def D2box(box):
    c=(lo(box)+hi(box))/2; rad=(hi(box)-lo(box))/2; H=I([-rad,rad])
    zm=zI-I(mp.nstr(c,70)); zp=zI+I(mp.nstr(c,70))
    xp=aI+I(mp.nstr(c,70)); xm=aI-I(mp.nstr(c,70))
    val=c2(zm)-c3(zm)*H-c2(zp)-c3(zp)*H-h3(xp)-h4(xp)*H+h3(xm)-h4(xm)*H
    rem=(absup(c4(zm+H))+absup(c4(zp+H))+absup(h5(xp+H))+absup(h5(xm+H)))*rad**2/2
    return val+I([-rem,rem])

start=time.time(); delta=mp.mpf(2)/11
logH4=mp.mpf('3631397340.24589142289108734849')
logref4=mp.mpf('24279155390910.0911180505203539')
smax=mp.mpf('0.00145'); N=290; rows=[]
for j in range(N):
    sl=smax*j/N; sh=smax*(j+1)/N
    sb=I([mp.nstr(sl,60),mp.nstr(sh,60)])
    terms=[c2(2*zI-sb),h3(aI+zI-sb),h3(aI-zI+sb)]
    term_uppers=[absup(v) for v in terms]
    reg=sum(term_uppers)
    opt=6*delta**2/sh**5-9/sh**4-logH4-logref4
    margin=opt-reg
    rows.append((j,sl,sh,opt,*term_uppers,reg,margin))
assert min(x[8] for x in rows)>0
with open('robin_Dsecond_endpoint_boxes.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['box','s_lo','s_hi','optical_lower','CZ_regular_abs_upper','h3_plus_abs_upper','h3_minus_abs_upper','regular_sum_upper','boxwise_margin'])
    for row in rows:
        w.writerow([row[0]]+[mp.nstr(x,50) for x in row[1:]])
print('ENDPOINT_BOXES',N)
print('MIN_CZ_OPTICAL_LOWER',mp.nstr(min(x[3] for x in rows),40))
print('MAX_REGULAR_SUM_UPPER',mp.nstr(max(x[7] for x in rows),40))
print('MIN_BOXWISE_MARGIN',mp.nstr(min(x[8] for x in rows),40))
print('WORST_BOX',min(rows,key=lambda x:x[8]))
print('MAX_REGULAR_BOX',max(rows,key=lambda x:x[7]))
print('MIN_OPTICAL_BOX',min(rows,key=lambda x:x[3]))

left=mp.mpf('0.01102314243079731249215264219098275217230901540200485973')-mp.mpf('0.0015')
right=hi(zI)-mp.mpf('0.00145'); width=mp.mpf('0.000005')
nb=int(mp.ceil((right-left)/width)); bridge=[]
for j in range(nb):
    l=left+(right-left)*j/nb; u=left+(right-left)*(j+1)/nb
    v=D2box(I([mp.nstr(l,55),mp.nstr(u,55)]))
    assert lo(v)>0,(j,l,u,v)
    bridge.append((j,l,u,lo(v)))
with open('robin_Dsecond_bridge_boxes.csv','w') as f:
    w=csv.writer(f); w.writerow(['box','r_lo','r_hi','Dsecond_lower'])
    for row in bridge:
        w.writerow([row[0],mp.nstr(row[1],50),mp.nstr(row[2],50),mp.nstr(row[3],50)])
print('BRIDGE_BOXES',nb,'MIN_LOWER',mp.nstr(min(x[3] for x in bridge),40))

rl=mp.mpf('0.005'); ru=mp.mpf('0.007')
dl=Dfun(I('0.005')); du=Dfun(I('0.007'))
assert dl.b<0 and du.a>0
for _ in range(80):
    mid=(rl+ru)/2; v=Dfun(I(mp.nstr(mid,75)))
    if v.b<0: rl=mid
    elif v.a>0: ru=mid
    else: break
vl=Dfun(I(mp.nstr(rl,75))); vu=Dfun(I(mp.nstr(ru,75)))
assert vl.b<0 and vu.a>0
print('ROOT_BRACKET',mp.nstr(rl,45),mp.nstr(ru,45))
print('D_LEFT',vl,'D_RIGHT',vu)
print('RUNTIME',time.time()-start)
print('STATUS PASS')
