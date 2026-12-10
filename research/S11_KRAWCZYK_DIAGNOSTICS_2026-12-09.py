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
    assert abs(ki-mid[i]) < I.mpf(M.nstr(eps/2, 85))

def ivs(x):
    return '[' + M.nstr(M.mpf(x.a), 78) + ', ' + M.nstr(M.mpf(x.b), 78) + ']'
def mtx(name, mat):
    print('\n' + name)
    for row in mat:
        print('[' + ', '.join(ivs(x) if hasattr(x, 'a') else M.nstr(x, 40) for x in row) + ']')
print('ROOT_CENTER')
for name,x in zip(['h','kappa','lambda1','lambda2'],arr): print(name, M.nstr(x,80))
print('\nPARAMETER_BOX')
for name,x in zip(['h','kappa','lambda1','lambda2'],X): print(name, ivs(x))
mtx('POINT_JACOBIAN',J0.tolist())
mtx('PRECONDITIONER_INVERSE_POINT_JACOBIAN',Y0.tolist())
mtx('INTERVAL_JACOBIAN',J)
mtx('R=I-YJ(X)',R)
print('\nROW_SUMS')
for x in row_sums: print(ivs(x))
print('\nRESIDUAL_F_M')
for x in F: print(ivs(x))
print('\nNEWTON_CORRECTION')
for x in V: print(ivs(x))
print('\nKRAWCZYK_IMAGE')
for x in K: print(ivs(x))
print('\nKRAWCZYK_DISPLACEMENT')
for x,m in zip(K,mid): print(ivs(x-m))
print('\nDET_J0', M.nstr(M.det(J0),70))
print('COND_2', M.nstr(mp.norm(J0,2)*mp.norm(J0**-1,2),50))
print('COND_INF', M.nstr(mp.norm(J0,p=mp.inf)*mp.norm(J0**-1,p=mp.inf),50))
H,KAP=X[0],X[1]
B=(I.mpf('.5')-H)/(I.mpf('.5')-H/4)
RL=1/KAP+H/4+(I.mpf('.5')-H)/B
RR=1/KAP+I.mpf('.5')
dB=(I.mpf('.5')-H)/(B**2*(RL+RR))
print('\nSTATIC_TIE_B',ivs(B))
print('STATIC_TIE_RL',ivs(RL))
print('STATIC_TIE_RR',ivs(RR))
print('D_DINFINITY_D_B',ivs(dB))
assert dB.a > 0
