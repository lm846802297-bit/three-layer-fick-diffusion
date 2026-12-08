# 三层 Fick 扩散基准：恰好三次反超

## 模型与结论

单位区间，源位于中点；两壁 Robin 反应系数均为 6.5。由左至右，层厚度为 0.0868、0.4132、0.5，扩散系数为 625、100/121、1。定义 \(\Delta=A_L-A_R\)。本基准有恰好三个正时间零点，全部为严格穿越，依次包含在

\[
(0.013569414,0.013569416),\quad
(0.083737507,0.083737510),\quad
(0.596764946,0.596764949).
\]

证明为解析估计加区间计算，不把采样或浮点反演作为证据。严格不等式也给出基准附近某个参数邻域中的恰好三次结论，但不量化邻域，也不主张所有参数至多三次。

## 1. 共同公式

见 README.md 的传递矩阵。下面设 \(s=q^2\)，取 \(\Re q>0\)，令 \(Z_j=\sqrt{D_j}\)，\(d_j=h_j/Z_j\)。短时证明对左、右分别使用累计变换 \(\widehat A_L=\kappa y_R/(q^2 W)\)、\(\widehat A_R=\kappa y_L/(q^2 W)\)。

## 2. 短时：\(0<t\le 0.001\)

令 \(d_L=d_1+d_2=0.457992\)、\(d_R=d_3=0.5\)。全区间从左墙传播，则 \(W/q=(\kappa/q,\,1) M_3 M_2 M_1(1,\kappa/q)^\mathsf T\)。把每层矩阵写成
\[
M_j=e^{d_jq}P_j^++e^{-d_jq}P_j^-,
\quad P_j^\sigma=\tfrac12(1,\sigma Z_j)^\mathsf T(1,\sigma/Z_j).
\]
全正项的系数为 \(\Gamma(1+\kappa/(q Z_1))(1+\kappa/q)\)，其中 \(\Gamma=(1+Z_1/Z_2)(1+Z_2/Z_3)/8\)，并用了 \(Z_3=1\)。其余每项和全正项相比，各界面因子的模比不超过 1，两端模比同样不超过 1（\(\Re q>0\)）。因此若 \(z=\Re q\)，\(W/q\) 相对于全正项的误差不超过
\[
E_W=\prod_j(1+e^{-2d_jz})-1.
\]
同理 \(y_R\) 相对其正指数项的误差不超过 \(E_R=e^{-2d_R z}\)。以 \(C=\kappa/(2\Gamma)\)、\(c=\kappa/Z_1\) 记
\[
\widehat A_L(q^2)=\frac{C e^{-d_L q}}{q^3(1+c/q)}(1+\eta(q)),\qquad
|\eta|\le (E_R+E_W)/(1-E_W).
\]

在 Bromwich 反演中，把轮廓移到 \(q=z+iy\)，\(z=d_L/(2t)\)，即 \(s=(z+iy)^2\)。与原竖线之间无极点：轮廓右侧 \(\Re\sqrt{s}\ge z\)，上述误差界小于 1。截断于固定 \(\Im s\) 的水平连线贡献趋零：在其上 \(|\widehat A_L|\) 受常数乘 \(|s|^{-3/2}\) 控制，且对 \(\Re s\) 积分的 \(e^{t\Re s}\) 有界。Jacobian 为 \(ds=2q\,dq\)，指数在新轮廓上化为 \(e^{-d_L^2/(4t)}e^{-ty^2}\)。把 \(z^2/[q(q+c)]\) 用 1 近似，绝对误差至多 \(2|y|/z+c/z\)（拆成两个模不超过 1 的因子）；归一化高斯积分的平均 \(|y|=1/\sqrt{\pi t}\)。加上 \(\eta\) 的误差，总相对误差不超过
\[
(E_R+E_W)/(1-E_W)+2/(z\sqrt{\pi t})+c/z<1/2.
\]
最后的不等式在 \(t=0.001\) 用有理数界检查，且各误差界随 \(t\) 增大。因此
\[
A_L(t)>\frac{C}{2z^2\sqrt{\pi t}}e^{-d_L^2/(4t)}.
\]
另一方面对右壁捕获时间用 Chernoff 界，选 \(q_R=d_R/(2t)\)，利用 \(W\ge y_L p_R^{\rm aux}\)、\(p_R^{\rm aux}\ge q_R\sinh(d_Rq_R)\)，得
\[
A_R(t)\le \frac{3\kappa}{q_R}e^{-d_R^2/(4t)}.
\]
故右左比小于 \(3\kappa d_L^2\sqrt{\pi}/(Cd_R)\cdot t^{-1/2}e^{-(d_R^2-d_L^2)/(4t)}\)。该界在短时窗内递增，其最大值严格小于 0.06，因而 \(\Delta>0\)。代码中此处用正项指数 Taylor 和有理数检查常数。

## 3. 中时：谱区间证书

令 \(H=-\partial_x(D\partial_x)\) 取原 Robin 条件，令 \(\phi_n\) 是单位 \(L^2\) 范数的实本征函数，\(H\phi_n=\lambda_n\phi_n\)，顺序从 \(n=1\) 起。由半群核及 Robin 通量，有
\[
\Delta(t)=\Delta_\infty-\sum_{n\ge1}c_n e^{-\lambda_n t},
\quad c_n=\frac{\kappa}{\lambda_n}\phi_n(1/2)[\phi_n(0)-\phi_n(1)],
\quad \Delta_\infty=-9009/106259009.
\]
将传递矩阵作 \(s=-k^2\) 延拓，实状态用 \((y,Dy'/k)\)，每层内 \(y\) 是 \(a\cos(ku x)+b\sin(ku x)\)，可直接积分归一化。用区间检查左右端 Robin 残差异号以及本征函数节点数恰为 \(n-1\)，据此确认前 120 模，没有靠浮点寻根声称没有漏根。[Sturm 振荡理论参见 Teschl](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode)。

尾项绝对值上界同时适用于 \(\Delta\) 和 \(\Delta'\)：Neumann 二次型及最小扩散系数给出 \(\lambda_n\ge D_{\min}\pi^2(n-1)^2>8(n-1)^2\)（\(n\ge2\)）。归一化后 \(|\phi_n(x)|^2\le1+2\sqrt{\lambda_n/D_{\min}}\)：从某个 \(|\phi_n|^2\le1\) 的点积分导数，再对二次型用 Cauchy–Schwarz。于是当 \(j=n-1\ge120\) 且 \(t\ge0.000999\) 时，单项尾界不超过 \(100 j\,e^{-8j^2t}\)；应用 \(\sqrt{\lambda}\,e^{-\lambda t}\) 在该尾部单调递减，以及 \(1/\lambda\le1\)。相邻项比小于 \(1/2\)，总尾界是 \(200\cdot120\,e^{-8\cdot120^2t}\)。

把各次指数在充满区间的中点作 11 阶 Taylor 展开，给整个小区间上的 12 阶余项上界；把谱尾纳入后，用外向舍入区间算术认证：

| 时间区间 | 认证量 | 符号 |
|---|---|---|
| [0.000999, 0.012] | \(\Delta\) | + |
| [0.012, 0.015] | \(\Delta'\) | − |
| [0.015, 0.08] | \(\Delta\) | − |
| [0.08, 0.09] | \(\Delta'\) | + |
| [0.09, 0.55] | \(\Delta\) | + |
| [0.55, 0.65] | \(\Delta'\) | − |
| [0.65, 1] | \(\Delta\) | − |

三个单调区间的端点都分别认证异号，故每段恰有一根；区间端点的输入精度只影响最后的有限位小数，不影响相邻区间覆盖或与解析早、晚界的交叠。脚本使用精确的内部二进制端点；0.000999 与 0.001 有重叠，1 可精确表示。

## 4. 晚时和适用范围

在 \(t\ge1\)，有限谱修正项绝对值上界和尾项上界都随 \(t\) 减小，故其和不超过 \(t=1\) 的上界 \(6.627\times10^{-6}\)，小于 \(|\Delta_\infty|>8.478\times10^{-5}\)，从而晚时严格为负。三个时间段合起来覆盖所有 \(t>0\)。

有限谱隔离、连续的系数、严格的一致时间区间估计与早晚段的严格裕量都可在参数的小邻域内保持，这证明局部结论。全族的困难在于这些裕量随参数可能消失，特别是在形成重零或 \(\Delta_\infty=0\) 的集合周围，不能用本证书推出统一上界。

## 5. 复算

- python verify.py：上次的有理区间下界证明，与本轮证书相互核对。
- python upper.py：本轮全时间上界和三个根的隔离区间。依赖 NumPy 2.3.5、SciPy 1.17.0（只用于提出本征值括区）、mpmath 1.3.0（区间和高精度计算）。
- python times.py：可选的时间域数值核对，不参与证明。


## 6. Reproducibility replay (2026-12-08)

The original executable package is retained in the repository:
- \`verify.py\`: exact-rational short-time and real Laplace-transform sign certificate;
- \`upper.py\`: 120 Sturm-indexed modes, interval Taylor slabs, refined roots, and infinite-tail bound;
- \`spectral.py\`: candidate eigenvalue bracket generation used by the interval driver;
- \`times.py\`: optional inverse-Laplace cross-check using de Hoog and Cohen.

All four source files were replayed locally with Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, and mpmath 1.3.0 on Linux 6.18.64 x86_64, Intel Xeon Platinum 8573C, 5 logical CPUs, and 5.8 GiB memory.

The replay passed:
- all four exact-rational transform sign checks in \`verify.py\`;
- isolation and Sturm ordering of all 120 modes in \`upper.py\`;
- the short-time optical/Chernoff estimate;
- all seven interval slabs and all three refined root brackets;
- the late-time spectral tail bound \(6.6260030693\times10^{-6}<|d_\infty|\);
- eight inverse-Laplace evaluations in \`times.py\), with de Hoog and Cohen agreeing within \(10^{-29}\).

The three brackets are unchanged:
\[
\begin{aligned}
0.013569414&<t_1<0.013569416,\\
0.083737507&<t_2<0.083737510,\\
0.596764946&<t_3<0.596764949.
\end{aligned}
\]

Exact Git blob IDs, SHA-256 source fingerprints, input hash, native replay outputs, and environment data are recorded in \`EXACTLY_THREE_PROVENANCE_2026-12-08.json\`. The adjacent \`verify_replay_output_2026-12-08.txt\`, \`upper_replay_output_2026-12-08.txt\`, \`times_replay_output_2026-12-08.txt\`, and \`replay_environment_2026-12-08.json\` preserve the local native outputs and runtime record.
