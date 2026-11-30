import math, platform, sys, time
start=time.time()
# Certified growth envelopes inherited from the kappa=4 certificates.
sz=0.01102-0.0001
tx=0.0144-0.0001
zrows=[]
for k in range(6):
    j=51
    logterm=(math.log(265.424329828643)+(2*k+1)*math.log(j)
             +k*math.log(4*math.pi**2)-math.pi**2*sz*j*j)
    ratio=(1+1/j)**(2*k+1)*math.exp(-math.pi**2*sz*(2*j+1))
    logbound=logterm-math.log1p(-ratio)
    zrows.append((k,logbound/math.log(10),ratio))
xrows=[]
for k in range(7):
    j=101
    logterm=(math.log(3e7)+(2*k+2)*math.log(j)
             +k*math.log(100*math.pi**2)-2.4*tx*j*j)
    ratio=(1+1/j)**(2*k+2)*math.exp(-2.4*tx*(2*j+1))
    logbound=logterm-math.log1p(-ratio)
    xrows.append((k,logbound/math.log(10),ratio))
print('Z_ARGUMENT_LOWER',format(sz,'.8f'))
print('X_ARGUMENT_LOWER',format(tx,'.8f'))
for k,lg,q in zrows: print(f'Z_S{k}_TAIL log10_upper={lg:.12f} ratio={q:.12g}')
for k,lg,q in xrows: print(f'X_f{k}_TAIL log10_upper={lg:.12f} ratio={q:.12g}')
print('RUNTIME_SECONDS',time.time()-start)
print('PLATFORM',platform.platform())
print('PYTHON',sys.version.split()[0])
print('STATUS analytic Gaussian majorants from previously certified coefficient/rate envelopes; no root or residue recalculation')
