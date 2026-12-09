import mpmath as mp
import late_triple as lt
M, I = mp.mp, mp.iv
M.dps = 88
I.dps = 82
eps = M.mpf('1e-58')
v = M.findroot(lambda *a: lt.eq(a, M), (
    '0.204488687014', '7.617134583573',
    '7.184051634522', '26.037661337960'))
arr = [M.mpf(lt.s(a)) for a in v]
X = [I.mpf([lt.s(a-eps), lt.s(a+eps)]) for a in arr]
mid = [I.mpf(lt.s(a)) for a in arr]
J0 = M.matrix(M.jacobian(lambda *a: lt.eq(a, M), arr))
Y0 = M.inverse(J0)
Y = [[I.mpf(lt.s(Y0[i,j])) for j in range(4)] for i in range(4)]
A = []
for i, x in enumerate(X):
    row = [I.mpf(0)] * 4
    row[i] = I.mpf(1)
    A.append(lt.AD(x, row))
J = [a.d for a in lt.eq(A, I)]
F = lt.eq(mid, I)
R, V, K, row_sums = [], [], [], []
for i in range(4):
    ri = [I.mpf(int(i == j)) - sum(Y[i][k] * J[k][j] for k in range(4)) for j in range(4)]
    vi = -sum(Y[i][j] * F[j] for j in range(4))
    ki = mid[i] + vi + sum(ri[j] * (X[j] - mid[j]) for j in range(4))
    R.append(ri); V.append(vi); K.append(ki)
    row_sums.append(sum(abs(r) for r in ri))
    assert row_sums[-1] < I.mpf('1e-3')
    assert abs(vi + sum(ri[j] * (X[j] - mid[j]) for j in range(4))) < I.mpf(M.nstr(eps/2, 85))
def fmt(x):
    return str(x)
print('PRECISION', {'mpmath_point_dps': M.dps, 'mpmath_interval_dps': I.dps})
print('ROOT_CENTER')
for i, x in enumerate(arr): print(i, M.nstr(x, 85))
print('PARAMETER_BOX_X')
for i, x in enumerate(X): print(i, fmt(x))
h_box, k_box = X[0], X[1]
B_box = (I.mpf('.5') - h_box) / (I.mpf('.5') - h_box/4)
RL_box = 1/k_box + h_box/4 + (I.mpf('.5') - h_box)/B_box
RR_box = 1/k_box + I.mpf('.5')
dB_box = (I.mpf('.5') - h_box) / (B_box**2 * (RL_box + RR_box))
print('STATIC_TIE_B_BOX', fmt(B_box))
print('STATIC_TIE_RL_BOX', fmt(RL_box))
print('STATIC_TIE_RR_BOX', fmt(RR_box))
print('D_DINFINITY_D_B_BOX', fmt(dB_box))
assert dB_box.a > 0
print('POINT_JACOBIAN_J0')
for row in J0.tolist(): print([M.nstr(x, 35) for x in row])
print('PRECONDITIONER_Y=INV_J0')
for row in Y0.tolist(): print([M.nstr(x, 35) for x in row])
print('INTERVAL_JACOBIAN_JX')
print('W_LAMBDA_AT_LAMBDA1', fmt(J[0][2]))
print('C_LAMBDA_AT_LAMBDA2', fmt(J[3][3]))
assert J[0][2].b < 0 and J[3][3].b < 0
for row in J: print([fmt(x) for x in row])
print('RESIDUAL_F_M')
for x in F: print(fmt(x))
print('R=I-YJX')
for row in R: print([fmt(x) for x in row])
print('ROW_SUMS')
for x in row_sums: print(fmt(x))
print('NEWTON_CORRECTION_V=-YF')
for x in V: print(fmt(x))
print('KRAWCZYK_IMAGE')
for x in K: print(fmt(x))
print('KRAWCZYK_DISPLACEMENT_FROM_CENTER')
for i, x in enumerate(K): print(i, fmt(x-mid[i]))
print('HALF_RADIUS', M.nstr(eps/2, 20))
print('INCLUSION_COMPONENTS')
for i, x in enumerate(K):
    ok = abs(x-mid[i]) < I.mpf(M.nstr(eps/2, 85))
    print(i, ok)
    assert ok
print('DET_J0', M.nstr(M.det(J0), 60))
print('COND_INF_J0', M.nstr(mp.norm(J0, p=mp.inf) * mp.norm(J0**-1, p=mp.inf), 40))
