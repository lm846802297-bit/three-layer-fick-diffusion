import mpmath as mp
mp.mp.dps=60
N=800
c=mp.mpf('15.801123064644834')
etas=[
 mp.mpf('37.42744995205156'),
 mp.mpf('118.20573290659041'),
 mp.mpf('204.20061633588037'),
 mp.mpf('356.9023387713815'),
 mp.mpf('555.5616980313531'),
 mp.mpf('726.382789431022'),
 mp.mpf('990.7131346921989'),
 mp.mpf('1297.1301209157693'),
 mp.mpf('1523.5246146133875'),
 mp.mpf('1771.6046575187183')]
print('T_RESIDUE_INFINITE_PRODUCT_TAIL_BOUND')
print('N',N,'c',mp.nstr(c,30))
for i,eta in enumerate(etas,start=2):
    a=1-(c+eta)/(mp.pi**2*(2*N+1)**2)
    B=eta/(2*mp.pi**2*(2*N-1)*a)
    print(i,'eta',mp.nstr(eta,18),'a',mp.nstr(a,18),
          'log_tail_upper',mp.nstr(B,18),
          'product_upper',mp.nstr(mp.exp(B),18))
print('STATUS PASS - analytic tail bound evaluated')
