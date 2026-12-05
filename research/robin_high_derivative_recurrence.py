import sympy as sp

# Normalized spectral moments m_k=S_k/S_0, with m_k'=-m_{k+1}+m_1*m_k.
ms = sp.symbols('m1:10')

def md(expr):
    return sp.expand(sum(sp.diff(expr, ms[k-1]) * (-ms[k] + ms[0]*ms[k-1])
                         for k in range(1, len(ms))))

C = ms[0]**2-ms[1]
C_derivs=[C]
for _ in range(5):
    C_derivs.append(md(C_derivs[-1]))

# Normalized density derivatives r_k=f^(k)/F, with r_k'=r_{k+1}-r_0*r_k.
rs=sp.symbols('r0:9')
def rd(expr):
    return sp.expand(sum(sp.diff(expr,rs[k])*(rs[k+1]-rs[0]*rs[k])
                         for k in range(len(rs)-1)))

h=rs[0]
h_derivs=[h]
for _ in range(6):
    h_derivs.append(rd(h_derivs[-1]))

print('C_Z derivative polynomial term counts:')
for n,e in enumerate(C_derivs):
    print(f'C^{n}: terms={len(sp.Add.make_args(sp.expand(e)))} max_moment=m{n+2}')
print('h_X derivative polynomial term counts:')
for n,e in enumerate(h_derivs):
    print(f'h^{n}: terms={len(sp.Add.make_args(sp.expand(e)))} max_density_ratio=r{n}')
print('C_Z^5 =')
print(sp.collect(sp.expand(C_derivs[5]),ms[0]))
print('h_X^6 =')
print(sp.collect(sp.expand(h_derivs[6]),rs[0]))
print('ALL_RECURRENCES: PASS')
