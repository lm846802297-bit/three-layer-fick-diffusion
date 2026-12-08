# 三层 Fick 扩散：晚期一对反超出现时，早期还能反超几次？

## 结论及适用范围

在原有“晚期一对反超”临界点的某个开邻域内，\(0<t\le 0.5\) 恰有一次反超。其后至多两次。所以该局部机制只能产生总计三次，不能让四次或五次反超出现。若晚期两次都实际发生，总数恰好是三次，领先次序为左、右、左、右。此处“反超”只计严格变号，不计相切。结论不外推到整个三层模型族；邻域存在但没有给出其最大或显式宽度。

模型：\(p_t=(Dp_x)_x\)，单位区间、中点初始条件、理想界面、等 Robin 壁面反应性 \(\kappa>0\)。三层厚度从左向右为 \(1/2-z,z,1/2\)，扩散系数 \(625,100/121,1\)。\(\Delta=A_L-A_R\)。记 \(d=\Delta_\infty\)。打平厚度 \(z_0=(1-0.04^2)/[2(1.1^2-0.04^2)]\)。临界 \(\kappa_*\simeq5.6973105367406523\) 在此厚度上满足 \(c_1=0,\ c_2>0\)，其中 \(\Delta(t)=d-\sum_{n\ge1}c_n e^{-\lambda_n t}\)，\(\lambda_n\) 为升序 Robin 谱。

## 早期：只有一次

区间转移矩阵以 Sturm 节点数认证前 120 个模态，并把 \(\kappa_*\) 夹在宽约 \(2\times10^{-48}\) 的区间内；临界点上 \(c_1=0\) 被当作精确等式，而不是浮点近似。沿用上一轮的短时反射展开/Bromwich 与 Chernoff 界；系数和端点均改为临界截面重新核验。它给出 \(0<t\le0.001\) 有 \(A_R/A_L<0.06\)。\(0.000999\) 至 \(0.5\) 采用有限谱的十二阶 Taylor 包络及统一谱尾界，结果为：

- \(0.000999\le t\le0.012\)：\(\Delta>0\)；
- \(0.012\le t\le0.013\)：\(\partial_t\Delta<0\)；
- \(0.013\le t\le0.5\)：\(\Delta<0\)。

唯一零点夹在 \(0.01266184\) 与 \(0.01266185\) 之间。上述紧时间段的严格界与短时估计的严格参数裕量，使同一计数在临界点附近保持。谱数据对参数的连续性可直接从 transfer matrices 和简单本征根得到；采用 Neumann min–max 比较 \(\lambda_n\ge D_{\min}\pi^2(n-1)^2\) 可为高阶谱给出一致的指数控制。短时推导详见前次 Fick_Three_Layer_Exact_Three.zip 的 EXACTLY_THREE.md，本包同时附该记录供复核。

## 晚期：二阶过滤给出统一两零点上界

令
\[
T_0=0.5,\qquad g_n=\lambda_n-\lambda_1\quad(n\ge2),
\]
并记
\[
\Delta(t)=d_\infty-\sum_{n\ge1}c_ne^{-\lambda_nt}.
\]
120 模区间证书给出
\[
\sum_{n\ge3}|c_n|g_n^2e^{-(\lambda_n-\lambda_2)T_0}
<1.590\times10^{-5}
<3.9664
<c_2g_2^2.
\tag{1}
\]
其中 \(c_2>0\)。有限谱数据关于参数连续，高阶尾由统一 Gaussian 谱界控制，因此严格不等式 (1) 在临界点的某个开邻域内保持。

考虑物理信号的二阶过滤
\[
\mathcal P_2\Delta=(\partial_t+\lambda_1)\partial_t\Delta.
\]
谱展开给出
\[
\mathcal P_2\Delta(t)
=-\sum_{n\ge2}c_n\lambda_ng_ne^{-\lambda_nt}.
\]
对 \(n\ge3\)，
\[
\frac{\lambda_ng_n}{\lambda_2g_2}
=
\frac{g_n^2}{g_2^2}
\frac{1+\lambda_1/g_n}{1+\lambda_1/g_2}
\le\frac{g_n^2}{g_2^2}.
\]
于是由 (1)，对所有 \(t\ge T_0\)，
\[
\begin{aligned}
\sum_{n\ge3}|c_n|\lambda_ng_ne^{-\lambda_nt}
&\le
\frac{\lambda_2}{g_2}e^{-\lambda_2t}
\sum_{n\ge3}|c_n|g_n^2e^{-(\lambda_n-\lambda_2)t}\\
&<c_2\lambda_2g_2e^{-\lambda_2t}.
\end{aligned}
\]
第二模严格支配全部高模，故
\[
\boxed{\mathcal P_2\Delta(t)<0\qquad(t\ge T_0).}
\tag{2}
\]
若 \(\Delta\) 在 \([T_0,\infty)\) 有三个不同零点，则 \(\Delta'\) 有两个不同零点；函数 \(e^{\lambda_1t}\Delta'(t)\) 也有两个零点，其导数
\(e^{\lambda_1t}\mathcal P_2\Delta(t)\) 必须再有一个零点，与 (2) 矛盾。因此整个临界点邻域内，晚期物理累计差至多有两个不同零点，且这一上界不依赖 \(d_\infty\) 的符号。

## 两个晚期零点的显式构造

在打平路径 \(z=z_*\) 上，区间端点检查证明 \(c_1\) 随 \(\kappa\) 穿过 \(\kappa_*\) 改变符号，故可取任意小的 \(c_1=-\varepsilon_0<0\)。慢层宽度方向满足
\[
\left.\partial_{z_{\rm slow}}d_\infty\right|_{d_\infty=0}
=-\frac{D_2^{-1}-D_1^{-1}}{\mathcal R_L+\mathcal R_R}\ne0.
\]
再沿该横向作足够小的位移，可令 \(d_\infty=-\delta<0\)，同时保持 \(c_1<0,c_2>0\)。

记
\[
R(t)=\sum_{n\ge3}c_ne^{-g_nt},\qquad
R_0=\sum_{n\ge3}|c_n|e^{-(g_n-g_2)T_0}.
\]
由 (1)，
\[
R_0\le\frac1{g_2^2}
\sum_{n\ge3}|c_n|g_n^2e^{-(g_n-g_2)T_0}
<4.01\times10^{-6}c_2.
\]
缩小邻域后，可统一选取
\(0<c_2^{\min}\le c_2\le c_2^{\max}\) 和
\(R_0^{\max}<c_2^{\min}\)，使 \(R_0\le R_0^{\max}\)。此时
\[
G(t)=e^{\lambda_1t}\Delta(t)
=-\delta e^{\lambda_1t}+\varepsilon-c_2e^{-g_2t}-R(t),
\]
且
\[
|R(t)|\le R_0^{\max}e^{-g_2t}\qquad(t\ge T_0).
\]

给定任意截止时间 \(T\)，取 \(T_1>\max\{T,T_0\}\)。先选打平路径上的
\(c_1=-\varepsilon_0<0\)，使
\[
2\varepsilon_0<(c_2^{\min}-R_0^{\max})e^{-g_2T_1}.
\]
再取 \(L>0\)，使
\[
(c_2^{\max}+R_0^{\max})e^{-g_2(T_1+L)}
<\varepsilon_0/8.
\]
最后作足够小的横向位移，使
\[
\varepsilon=-c_1\in[\varepsilon_0/2,2\varepsilon_0],
\qquad
\delta e^{\lambda_1(T_1+L)}<\varepsilon_0/8.
\]
于是
\[
G(T_1)<0,\qquad G(T_1+L)>0,\qquad
\lim_{t\to\infty}G(t)=-\infty.
\]
这给出两个位于 \(T_1\) 之后的严格变号零点。

此外，令 \(Z(t)=e^{\lambda_1t}\Delta'(t)\)。由 (2)，
\[
Z'(t)=e^{\lambda_1t}\mathcal P_2\Delta(t)<0.
\]
因此 \(Z\) 严格递减。两次变号及最终负极限保证 \(Z\) 取到正值和负值，故它恰有一个零点；\(\Delta\) 先严格递增、再严格递减。构造出的两个晚期零点均为简单零点，且是全部晚期零点。结合 \(0<t\le0.5\) 上持续存在的唯一早期零点，得到恰好一次早期反超和两次任意晚的反超。

## 扩展筛查（不是证明）

在打平线上，用 \(u=D_{\rm slow}^{-1/2}>1>v=D_{\rm fast}^{-1/2}\) 改变两层对比度，同时尝试两个层序。55 模浮点筛查得到 429 个 \(c_1=0\) 候选；其中 \(c_2>10^{-7}\) 的 154 个没有出现第三个早期交叉的符号见证。没有穷尽所有临界根，没有证明微弱的交叉不存在，也没有覆盖其他有限时间分岔。浮点筛查不参与任何认证结论。

## 运行

- 依赖 Python、numpy、scipy、mpmath。
- 严格夹区检查：OPENBLAS_NUM_THREADS=1 python certify_late_pair.py
- 浮点筛查：OPENBLAS_NUM_THREADS=1 python scan_critical.py
- 相关模型背景：[Bressloff (2023)](https://doi.org/10.1137/23M1545835)；本处采用理想界面，过零结论为独立推导。
