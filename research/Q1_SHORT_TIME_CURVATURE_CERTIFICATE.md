# Q1 六维参数盒的短时滤波曲率区间证书

## 1. 定理与参数盒

令 Q1 为六维物理参数盒：

\[
\begin{aligned}
D_1&=25(1\pm10^{-10}),&
D_2&=0.25(1\pm10^{-10}),\\
D_3&=1(1\pm10^{-10}),&
z&=\frac{25}{66}(1\pm10^{-10}),\\
\kappa_L&=4(1\pm10^{-10}),&
\kappa_R&\in[3.9999999931,4.0000000069].
\end{aligned}
\]

对左右吸收通道定义

\[
F_i(t)=\frac{A_i(t)}{a_i},\qquad
P_i(t)=F_i'(t)+\frac{1}{\lambda_1}F_i''(t),\qquad i\in\{L,R\},
\]

以及

\[
g(t,\theta)=\log\frac{P_R(t;\theta)}{P_L(t;\theta)}.
\]

本证书覆盖 Q1 的短时区间

\[
\boxed{g_{tt}(t,\theta)<0\qquad(0<t\leq0.025,\;\theta\in Q1).}
\]

有限模态谱数据和 46 模态导数归档直接沿用；本轮不重新求解谱根或模态系数。

## 2. Q1 光学常数与路径长度

区间 Newton 对半区间特征方程给出：

| 光学常数 | Q1 区间 |
|---|---|
| \(G=\lambda_1\) | \([5.8515341576842639419,\;5.8515341699949899283]\) |
| \(B=R_1\) | \([20.9567971858205644760,\;20.9567972157436325994]\) |
| \(L=L_1\) | \([14.2330872213493004935,\;14.2330872334603824616]\) |
| \(\gamma_L\) | \([0.7999999998800000000,\;0.8000000001200000001]\) |
| \(\gamma_R\) | \([3.9999999929000000003,\;4.0000000071000000004]\) |

三个半区间根均通过统一端点异号、区间导数排零和区间 Newton 像相交检查。对应光学路径长度为

\[
\begin{aligned}
L_1&\in[0.1515151514924242424,\;0.1515151515378787879],\\
L_2&\in[0.4848484846727272727,\;0.4848484850242424243],\\
L_3&\in[0.9999999999500000000,\;1.0000000000500000001],
\end{aligned}
\]

并且

\[
\ell_X\in[0.3181818180825757576,\;0.3181818182810606061],
\qquad
\ell_T\in[0.4999999999750000000,\;0.5000000000250000001].
\]

## 3. 完整反射路径的光学 CDF jet

本轮采用已归档的 Q1 完整路径外包：

\[
\begin{aligned}
W_0&\leq0.066190868764,\\
W_1&\leq0.072336521310,\\
W_2&\leq0.014036661227,\\
W_3&\leq0.006920894178.
\end{aligned}
\]

由精确有理数递推重新计算对数 jet，得到

\[
q_2=0.0210322768259658764166215848252\ldots<0.022,
\]

\[
q_3=0.0118343590511154735395283121183\ldots<0.013.
\]

完整路径外包包含主路径、第一界面反射的全部幂次、第二界面反射、右壁反射以及传递矩阵分母修正。上述 \(W_0,\ldots,W_3\) 是从此前 Q1 光学传递审计继承的冻结区间输入；当前 q1_optical_mainpath.py 对其对数 jet 后果和端点 signed first-log jet 作精确有理数复核。

## 4. 原点光学区间：\(0<t\leq3/2000\)

令 \(t_{\max}=3/2000=0.0015\)。端点 signed first-log jet、\(q_2\) 和 \(q_3\) 均采用与该 \(t_{\max}\) 匹配的最小光学鞍点区间。对 \(\sqrt{3/2000}\) 使用向上有理数包围，以构造 \(u_X,u_T\) 的统一下界。

原点展开给出

\[
g_{tt}(t,\theta)=-\Delta(t,\theta)+\mathcal R(t,\theta),
\]

其中修正后的原生重放结果为

\[
\boxed{\Delta(t,\theta)>\frac{0.0743691697220919589264657952673}{t^3}},
\]

以及

\[
\boxed{\mathcal R(t,\theta)<-60.2563602161869773466472680757.}
\]

因此

\[
\boxed{g_{tt}(t,\theta)<0,\qquad0<t\leq\frac{3}{2000},\qquad\theta\in Q1.}
\]

## 5. 连续区间覆盖：\(3/2000\leq t\leq1/40\)

采用 Q1 CDF 传递因子和 Gaussian 轮廓矩，使用二阶时间 Taylor 区间包络及 \(g_{ttt}\) 的区间均值界。计算参数为：

- mpmath.iv，60 位十进制区间精度；
- Gaussian 梯形步长 \(1/24\)，截断 \(|y|\leq8\)，共 193 个节点；
- 解析条带宽度 \(1/3\)；
- alias 与 Gaussian 尾误差合计小于 \(3.9264673549457468564\times10^{-8}\)；
- 矩区间误差半径 \(10^{-6}\)；
- 169 个等宽有理时间面板，每个面板通过 midpoint interval 加 mean-value enclosure 验收。

每个面板宽度为

\[
\frac{1/40-3/2000}{169}=\frac{47}{338000}.
\]

原生运行结果为：

| 检查量 | 认证结果 |
|---|---:|
| 面板数 | 169 |
| 通过 | 169 |
| 失败 | 0 |
| 未解决 | 0 |
| 所有面板 \(g_{tt}\) 上界的最大值 | \(-4428.2219318039646243\) |
| 所有面板 \(g_{tt}\) 下界的最小值 | \(-26666342.75948407654\) |
| 所有面板 \(\Delta\) 下界的最小值 | \(3591.8244106521615057\) |

全部 169 个面板的有理端点首尾相接，精确覆盖 \([3/2000,1/40]\)，无重叠、无缺口。所有传递分母的区间模长下界均严格为正；两个 CDF 归一化区间 \(J_0\) 的下界均严格为正。面板内的 \(g_{ttt}\) 区间和均值半径用于直接包围 \(g_{tt}\)，所有向外舍入的面板上界均严格小于零。

### 5.1 解析条带与求积误差验收

复轮廓条带宽度为 \(1/3\)，Q1 传递分母在全部面板上保持远离零。169 面板记录的最小分母模长下界均为正，传递因子节点模长上界小于 1.47。Gaussian 梯形 alias 与尾误差之和小于

\[
3.9264673549457468564\times10^{-8},
\]

实际矩区间采用半径 \(10^{-6}\)，包含该误差预算。

## 6. 短时结论

两段在 \(t=3/2000\) 精确接合：

\[
(0,3/2000]\;\cup\;[3/2000,1/40]=(0,1/40].
\]

因此 Q1 六维参数盒上的短时滤波曲率结论为

\[
\boxed{
\frac{d^2}{dt^2}\log\frac{P_R(t;\theta)}{P_L(t;\theta)}<0,
\qquad0<t\leq0.025,\qquad\theta\in Q1.
}
\]

结合已归档的中心、晚时和阈值邻域证书，得到完整 Q1 曲率符号

\[
\boxed{g_{tt}(t,\theta)<0,\qquad0<t<t_*(\theta),\qquad\theta\in Q1.}
\]

## 7. 可复现文件

- q1_optical_constants.py、q1_optical_constants_input.json、q1_optical_constants_output.json、q1_optical_constants_provenance.json；
- q1_optical_mainpath.py、q1_optical_mainpath_input.json、q1_optical_mainpath_output.json、q1_optical_mainpath_provenance.json；
- q1_optical_short_time.py、q1_optical_short_time_input.json、q1_optical_short_time_output.json、q1_optical_short_time_provenance.json；
- q1_short_time_gtt_compact.py、q1_short_time_gtt_input.json、q1_short_time_gtt_output.json、q1_short_time_gtt_provenance.json；
- q1_short_time_gtt_panel_data.json 和无损压缩版 q1_short_time_gtt_panel_data.json.gz；
- 十个 q1_short_time_gtt_panel_slice_*.json 原生面板分片；
- aggregate_q1_short_time.py；
- q1_short_time_reconstruction_provenance.json 和 SHA256SUMS_Q1_SHORT_TIME_2026-12-08.txt。

原点展开使用的 signed first-log jet 取自 optical_endpoint_jet_bounds_t_le_0p0015，与 \(t_{\max}=3/2000\) 的最小光学鞍点一致。完整路径 \(W_0,\ldots,W_3\) 在 q1_optical_mainpath_input.json 中作为此前 Q1 光学审计的冻结区间输入；本轮复核其 \(q_2,q_3\) 后果及匹配端点 jet。

运行环境为 ChatGPT Linux、Python 3.13.5、mpmath 1.3.0、60 位区间算术，CPU 为 AMD EPYC 9V74，面板计算使用 5 个 worker，未使用 GPU。精确有理数主路径序列化使用 PYTHONINTMAXSTRDIGITS=0，该环境参数已写入 provenance。
