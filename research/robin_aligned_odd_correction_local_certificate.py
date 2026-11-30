from robin_Dprime_origin_certificate_replay import *
fs,F=xfs(aI,5)
r=[v/F for v in fs]
r0,r1,r2,r3,r4=r
psi3=r4-3*r0*r3-4*r1*r2+6*r0**2*r2+6*r0*r1**2-6*r0**3*r1
S=zS(zI,5)
m=[None]+[S[k]/S[0] for k in range(1,5)]
CZ2=-m[4]+4*m[1]*m[3]+3*m[2]**2-12*m[1]**2*m[2]+6*m[1]**4
product=psi3*CZ2
assert psi3.b<0 and CZ2.a>0 and product.b<0
print('ALIGNED_ODD_CORRECTION_LOCAL_INTERVAL_CERTIFICATE')
print('psi_X_third_at_a',psi3)
print('C_Z_second_at_zstar',CZ2)
print('product',product)
print('coefficient_product_over_36',product/36)
print('STATUS PASS - local conditional odd correction is strictly negative')
