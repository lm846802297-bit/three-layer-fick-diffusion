# 三层 Fick 扩散：三个反超可以一起移到任意晚

## 定理（局部结论）

仍用 \(\Delta=A_L-A_R\)、\(\Delta(t)=d-\sum_{n\ge1}c_n e^{-\lambda_nt}\)，其中 \(d=\Delta_\infty\)。在单位区间、中点源、理想界面及等 Robin 壁面条件下，存在另一个临界点：左壁快层 \(D=4\)，厚度 \(h\simeq0.20448868701134\)；左内层 \(D=B\simeq0.6583335027765\)，厚度 \(0.5-h\)；右半层 \(D=1\)；\(\kappa\simeq7.6171345835013\)。这里 \(d=c_1=c_2=0\)，\(c_3<0\)。

临界点附近有开邻域，所有参数均在 \(0<t\le0.3\) 左壁领先，之后至多有三次反超。对任意给定的观测截止时间，邻域中存在参数，使**恰好三次**反超全部发生在该截止之后。此为原晚期双反超临界点之外的第二个结果，不是全族上限。

## 临界参数的认证

在 \(d=0\) 截面，\(B=(0.5-h)/(0.5-h/4)\)。从两壁分别向中点传播状态 \((y,q)=(1,\kappa)\)，每层厚度 \(w\)、阻力 \(r=w/D\)，用矩阵
\[
\begin{pmatrix}
\cos X & r\,\sin X/X\\
-\lambda w\,\sin X/X & \cos X
\end{pmatrix},\quad X=\sqrt{\lambda wr}.
\]
中点两侧为 \((a,b),(c,e)\)，全区间本征条件为 \(W=ae+bc=0\)。用 Krawczyk 夹区和区间雅可比认证以下四个方程：
\[
W(\lambda_1)=0,\qquad a(\lambda_1)-c(\lambda_1)=0,\qquad a(\lambda_2)=c(\lambda_2)=0.
\]
第一模两壁等振幅；第二模在中点有它唯一的节点。谱索引通过分层 Sturm 节点数核对；对第二模使用每个半区间的第一 Robin–Dirichlet 零点，避免把界面节点重复计算。第三模系数 \(c_3\simeq-0.0123902982552\)。

### 局部坐标与满秩证明

写 \(B=D_2\)。模型的两侧阻力为
\[
\mathcal R_L=\frac1\kappa+\frac h4+\frac{1/2-h}{B},
\qquad
\mathcal R_R=\frac1\kappa+\frac12,
\qquad
d_\infty=\frac{\mathcal R_R-\mathcal R_L}
{\mathcal R_R+\mathcal R_L}.
\]
在静态打平面上
\[
B=B_*(h)=\frac{1/2-h}{1/2-h/4},
\qquad
\left.\partial_Bd_\infty\right|_*
=\frac{1/2-h_*}{B_*^2(\mathcal R_L+\mathcal R_R)}>0.
\]
故 \(B\) 给出横向于静态打平面的独立方向。

从左右 Robin 壁面分别归一化传播到源点，记左侧中点值和向内通量为 \(a(\lambda),b(\lambda)\)，右侧为 \(c(\lambda),e(\lambda)\)。全区间特征函数为
\[
W(\lambda)=a(\lambda)e(\lambda)+b(\lambda)c(\lambda).
\]
区间 Krawczyk 系统为
\[
\bigl(W(\lambda_1),\
a(\lambda_1)-c(\lambda_1),\
a(\lambda_2),\
c(\lambda_2)\bigr)=0,
\]
变量为 \((h,\kappa,\lambda_1,\lambda_2)\)。半径 \(10^{-58}\) 的 Krawczyk 包含检验同时认证该系统 Jacobian 非奇异。由于 \(W_\lambda(\lambda_1)\ne0\) 且右半区间根满足 \(c_\lambda(\lambda_2)\ne0\)，消去两个简单谱根后，静态打平面上的两个约化函数
\[
\chi_1=a(\lambda_1)-c(\lambda_1),
\qquad Q=a(\lambda_R),\quad c(\lambda_R)=0,
\]
关于 \((h,\kappa)\) 的 \(2\times2\) Jacobian 仍非奇异。

第一本征函数在源点严格为正；其左右壁值相等恰对应 \(\chi_1=0\)。由
\[
c_1=\frac{\kappa}{\lambda_1}
\phi_1(1/2)[\phi_1(0)-\phi_1(1)]
\]
可知在临界点 \(dc_1\) 与 \(d\chi_1\) 成非零比例。

第二模在源点有节点，且两壁本征函数值异号。为把右半区间根 \(Q\) 与全区间第二模的源点振幅联系起来，令 \(\lambda_R\) 满足 \(c(\lambda_R)=0\)，令 \(\lambda_{\rm eig}\) 为邻近的全区间根 \(W(\lambda_{\rm eig})=0\)。在临界点 \(a=c=0\)，
\[
W_\lambda=a_\lambda e+b c_\lambda.
\]
沿参数微分全区间根条件，得到
\[
\boxed{
d\,a(\lambda_{\rm eig})
=\frac{b\,c_\lambda}{W_\lambda}\,dQ.
}
\]
比例因子非零，因为界面节点处通量 \(b\ne0\)，半区间根简单 \(c_\lambda\ne0\)，全区间本征值简单 \(W_\lambda\ne0\)。而 \(c_2\) 是源点振幅乘以非零壁值差的谱系数，所以 \(dc_2\) 与 \(dQ\) 成非零比例。由此 \(dc_1,dc_2\) 在静态打平面上的限制线性独立。

结合 \(\partial_Bd_\infty\ne0\)，得到
\[
\boxed{
\operatorname{rank}D_{(B,h,\kappa)}
(d_\infty,c_1,c_2)=3.
}
\]
因此 \((d_\infty,c_1,c_2)\) 构成临界点附近的 \(C^1\) 局部坐标。

## 晚期下限：构造恰好三个指定的渐近交叉时刻

设 \(T\) 足够大，用局部坐标取 \(d=\alpha_0 e^{-\lambda_3 T}\) 和 \(c_j=\alpha_j e^{-(\lambda_3-\lambda_j)T}\)（\(j=1,2\)），右端本征值取临界值。对有界的 \(\tau\)，
\[
e^{\lambda_3 T}\Delta(T+\tau)
\longrightarrow \alpha_0-\alpha_1 e^{-\lambda_1\tau}
-\alpha_2 e^{-\lambda_2\tau}-c_3 e^{-\lambda_3\tau}.
\]
参数偏差指数小，本征值移位乘以 \(T\) 仍趋零，高阶谱尾也一致趋零。用前三项插值，使极限函数在任意三个预先确定的不同 \(\tau\) 处为零；不同指数构成 Chebyshev 系统（反复除以最慢指数并用 Rolle 定理），保证这三个零点简单且两侧异号，故三次过零继承到足够大的有限 \(T\)。

## 早期及晚期上限

短时反射余项严格给出 \(0<t\le0.001\) 的正号；用 140 个有编号的模态、区间 Taylor 包络与统一谱尾界，核验 \(0.000999\le t\le0.3\) 始终严格正。证书在临界点上运行，严格裕量和参数连续性给出开邻域；未给显式最大邻域。

令 \(G=e^{\lambda_3t}\Delta\)。依次对 \(G\) 施加
\[
(\partial_t-(\lambda_3-\lambda_2))(\partial_t-(\lambda_3-\lambda_1))(\partial_t-\lambda_3).
\]
三次加权微分恰好消去 \(d,c_1,c_2\)，只留下第三模与更高模。用区间认证对 \(t\ge0.3\) 有
\[
\sum_{n\ge4}|c_n|\lambda_n(\lambda_n-\lambda_1)(\lambda_n-\lambda_2)
 e^{-(\lambda_n-\lambda_3)t}
<|c_3|\lambda_3(\lambda_3-\lambda_1)(\lambda_3-\lambda_2).
\]
只需在 \(t=0.3\) 认证，因为左端递减；高阶和的误差界在参数邻域一致有效。结果是三次加权微分后的函数没有零点。每次加权微分可写成乘正指数、求导、再乘正指数，应用 Rolle 定理三遍给出晚期至多三个零点（含相切也不超过三个不同零点）。与早期正号及上述下限构造合并，得到恰好三个任意晚的反超。

运行：`OPENBLAS_NUM_THREADS=1 python late_triple.py`（Python、NumPy、SciPy、mpmath）；`fold.py` 仅用于定位根。短时估计推导沿用附带 EXACTLY_THREE.md。
