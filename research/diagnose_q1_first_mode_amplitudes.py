import mpmath as mp
mp.mp.dps=60
D10=mp.mpf(25); D20=mp.mpf(1)/4; D30=mp.mpf(1); z0=mp.mpf(25)/66; kL0=kR0=mp.mpf(4)

def T(k,h,D):
    q=k*h/mp.sqrt(D); c=mp.cos(q); s=mp.sin(q)
    return ((c,s/(mp.sqrt(D)*k)),(-mp.sqrt(D)*k*s,c))
def mm(A,B): return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def mv(A,v): return tuple(sum(A[i][r]*v[r] for r in range(2)) for i in range(2))
def params(**kw):
    d={'D1':D10,'D2':D20,'D3':D30,'z':z0,'kL':kL0,'kR':kR0}; d.update(kw); return d
def state_transfer(k,p):
    T1=T(k,p['z'],p['D1']); T2=T(k,mp.mpf('.5')-p['z'],p['D2']); T3=T(k,mp.mpf('.5'),p['D3'])
    v0=(mp.mpf(1),p['kL']); v1=mv(T1,v0); v2=mv(T2,v1); v3=mv(T3,v2)
    return T1,T2,T3,v0,v1,v2,v3
def F(k,p):
    *_,v3=state_transfer(k,p)
    return v3[1]+p['kR']*v3[0]
def root(p): return mp.findroot(lambda k:F(k,p),(mp.mpf('2.418'),mp.mpf('2.420')))
def norm_layer(k,h,D,y,pflux):
    alpha=k/mp.sqrt(D); q=alpha*h; b=pflux/(mp.sqrt(D)*k)
    return (y*y*(h/2+mp.sin(2*q)/(4*alpha)) + b*b*(h/2-mp.sin(2*q)/(4*alpha)) + y*b*mp.sin(q)**2/alpha)
def coeffs(**kw):
    p=params(**kw); k=root(p); T1,T2,T3,v0,v1,v2,v3=state_transfer(k,p)
    N=(norm_layer(k,p['z'],p['D1'],v0[0],v0[1])+
       norm_layer(k,mp.mpf('.5')-p['z'],p['D2'],v1[0],v1[1])+
       norm_layer(k,mp.mpf('.5'),p['D3'],v2[0],v2[1]))
    u0=v2[0]; u1=v3[0]; lam=k*k
    cL=p['kL']*u0/(N*lam)
    cR=p['kR']*u1*u0/(N*lam)
    return k,lam,N,u0,u1,cL,cR
base=coeffs()
print('k1',mp.nstr(base[0],50)); print('lambda1',mp.nstr(base[1],50)); print('norm',mp.nstr(base[2],50)); print('u0',mp.nstr(base[3],50)); print('u1',mp.nstr(base[4],50)); print('cL',mp.nstr(base[5],50)); print('cR',mp.nstr(base[6],50))
for name in ['D1','D2','D3','z','kL','kR']:
    dcL=mp.diff(lambda x: coeffs(**{name:x})[5], params()[name])
    dcR=mp.diff(lambda x: coeffs(**{name:x})[6], params()[name])
    dl=mp.diff(lambda x: coeffs(**{name:x})[1], params()[name])
    print(name,'dlam',mp.nstr(dl,35),'dcL',mp.nstr(dcL,35),'dcR',mp.nstr(dcR,35))
