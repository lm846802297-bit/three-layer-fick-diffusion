> **Audit status (2026-12-04): SUPERSEDED PENDING CORRECTED ARB RERUN.** The transfer multiplier used in the computation below does not match the exact Laplace ratio for the documented kernel (e^{-\rho_2(t-s)}). Preserve this file as a historical record only; see [ROBIN_FIRST_EDGE_TRANSFER_FACTOR_AUDIT.md](ROBIN_FIRST_EDGE_TRANSFER_FACTOR_AUDIT.md) for the exact identity, source correction, and independent direct-convolution sign check.

# Robin 首谱边缘辅助量的全插值唯一穿越证书

## 1. 结果与范围

考虑静态打平的三层 Robin 基准，\(\kappa=4\)，层宽为
\[
(25/66,\;4/33,\;1/2),
\]
扩散系数为 \((25,\;1/4,\;1)\)。令 \(Y_\theta=X+Z_\theta\)，其中 \(X\) 是固定层贡献，\(Z_\theta\) 是 Robin 延迟 Lévy 插值，\(0\leq\theta\leq1\)。记 \(f_\theta,F_\theta\) 为 \(Y_\theta\) 的密度和分布函数，\(c\) 为基准的第一内部谱参数。

令 \(k_2\) 是
\[
\frac{k_2}{2}-\arctan(4/k_2)=\frac{3\pi}{2}
\]
的正根，并置 \(\rho_2=k_2^2-c\)。这里用的向外括区间是
\[
10.17397018820454088<k_2<10.17397018820454089,\qquad
15.80112306464483282<c<15.80112306464483284.
\]
定义
\[
R_{\theta}(t)=
\frac{\displaystyle\int_0^t e^{-\rho_2(t-s)}f_\theta(s)\,ds}
{F_\theta(t)},\qquad Q_\theta(t)=R_\theta''(t).
\]

**定理。** 对每个 \(\theta\in[0,1]\)，\(Q_\theta\) 在 \(t>0\) 恰有一个零点 \(t_{\rm e}(\theta)\)。它是简单向上穿越，即
\[
Q_\theta(t)<0\quad(t<t_{\rm e}(\theta)),\qquad
Q_\theta(t)>0\quad(t>t_{\rm e}(\theta)),
\]
并且
\[
\partial_tQ_\theta(t_{\rm e}(\theta))>0,\qquad
\partial_\theta Q_\theta(t_{\rm e}(\theta))<0.
\]
故隐函数定理给出 \(t_{\rm e}'(\theta)>0\)。端点的有理括区间为
\[
t_{\rm e}(0)\in(0.010687,0.010689),\qquad
t_{\rm e}(1)\in(0.017690,0.017692).
\]

这是**首谱边缘辅助量** \(R_{\rho_2,\theta}''\) 的全参数、全时间结果。它本身没有证明原问题中的连续谱积分或最终 Green–Stein 正性。此前只对 \(\theta=1\) 的首边缘投影作数值探索；本证书补上了该辅助零点沿整个插值区间的存在、唯一性和移动方向。

## 2. 可复算的传递函数和区间计算

代码没有重算谱根，而使用现有根区间及分层传递矩阵。置
\[
d_\theta=\frac7{22}+\theta\frac2{11},\qquad
u=\frac{d_\theta}{2\sqrt t}.
\]
在 \(q=(u+iy)/\sqrt t\) 的 Gaussian 鞍点积分线上，先精确消去 Gaussian 多项式矩，再对剩余传递因子作 outward Arb 积分。源码 certify_interpolation.py 提供公共的三层传递因子、谱参数区间、光学反射展开及高斯积分网格；certify_first_edge_continuation.py 形成 \(F_\theta\) 与 \(F_\theta-\int_0^t e^{-\rho_2(t-s)}f_\theta(s)\,ds\) 的归一化矩，并计算 \(Q,\partial_tQ,\partial_\theta Q\) 的区间。

沿用实现中的归一化矩记号 \(j_k,m_k\)，令
\[
r_1=m_1-j_1m_0,\quad
r_2=m_2-2j_1r_1-j_2m_0,\quad
r_3=m_3-3j_1r_2-3j_2r_1-j_3m_0.
\]
去除处处为正的尺度因子后，\(Q\) 的符号是 \(-r_2\)，在 \(r_2=0\) 处 \(\partial_tQ\) 的符号是 \(-r_3\)，而 \(\partial_\theta Q\) 的符号是 \(-\partial_\theta r_2\)。参数微分在固定轮廓上计算，插入因子为
\[
\log Z(q)-\frac{2}{11}\frac{iy}{\sqrt t};
\]
归一化时公共质量导数相消。程序对每个参数—时间盒直接作区间验号，不从网格点的点值外推。

求积使用 100 bit Arb，步长 \(1/24\)，截断 \(|y|\leq8\)。脚本显式把被消去的 Gaussian 矩加回，并对解析条带上的求积误差与两侧 Gaussian 尾作界，公共误差半径小于 \(10^{-6}\)。中间区间改用固定轮廓的二阶参数 Taylor 包络，逐节点界住三阶余项，连同求积误差的总半径小于 \(10^{-8}\)。接受盒使用二分细化；因此下面的盒数是覆盖计数，不是随机采样数。

## 3. 全时间覆盖

短时光学区 \(u\geq9\) 从 \(F_\theta-\rho_2\)-指数卷积的比值中提出显式 \(t^2\) 主项。传递因子的光学扰动给出相对误差上界 \(0.062193559041940\ldots\)，从而得到严格短时负号，缩放后的负 \(Q\) 裕量大于 \(0.8805159372451\)。

其余时间被分成互相衔接的区间：

| 区域 | 认证结论 | 接受区间盒数 |
|---|---|---:|
| \(1.96\leq u\leq9\) | \(Q_\theta<0\) | 12,402 |
| \(1.45\leq u\leq1.96\) | 每个零点满足 \(\partial_tQ_\theta>0,\ \partial_\theta Q_\theta<0\) | 129,020 |
| \(1.35\leq u\leq1.45\) | \(Q_\theta>0\) | 14,321 |
| \(u\leq1.35,\ t\leq0.14\) | \(Q_\theta>0\)，固定轮廓 Taylor 覆盖 | 5,367 |
| \(t\geq0.14\) | 首极点留数加移位轮廓余项，证明 \(Q_\theta>0\) | 解析尾界 |

\(u\) 随 \(t\) 下降；上述各带在 \((\theta,t)\) 平面覆盖短时、中间和晚时，没有未覆盖的接缝。交叉带内如果区间已排除 \(r_2=0\)，只需验号；可能含零的盒则同时认证 \(r_3<0\) 和 \(\partial_\theta r_2>0\)。因此所有零点均为向上穿越，且零点随 \(\theta\) 右移。结合短时负号、晚时正号，便得到存在性与唯一性。

晚时部分把 Laplace 轮廓移到 \(\Re s=-83\)，并单独取出第一未抵消留数。第一留数衰减率为
\[
\eta_2=\lambda_3-c\in[37.4274499520,\;37.4274499522].
\]
在 \(t=0.14\) 的累计质量下界大于 \(1.126742066\)，留数幅度落在 \((85.12844646,146.26688419)\)。轮廓导数范数 \(K_0,K_1,K_2\) 分别小于 \(269.872311,\;64986.49519,\;44606701.821\)。代入零点处的 ODE 导数式后，晚时向上穿越裕量除以危险率仍大于 \(42515.16960\)，故晚时不存在向下零点或额外零点。

## 4. 端点与邻近投影证书

端点脚本以同一 outward 积分分别括住 \(\theta=0,1\) 的零点：

~~~text
Endpoint root bracket: 0 .010687 .010689
Endpoint root bracket: 1.0000000000000000000000000000 .017690 .017692
~~~

固定八次多项式投影的伴随证书现已从探索性有限模点算升级为 Arb 向外积分：使用完整传递因子、\(\epsilon=0.0015\) 的紧区间和首边缘根的向外括区，得到全首边缘投影裕量
\[
[891.2183801315446496\ldots,\;1753.5379220626969934\ldots]>0.
\]
详见 [五矩投影原理与范围](ROBIN_FIRST_EDGE_POLYNOMIAL_VARIANCE_PROJECTION.md)、[执行脚本](certify_edge_projection.py) 和 [原生输出](certify_edge_projection_output.txt)。这项投影结果与本节的 \(\theta\)-延拓证明是相邻但不同的证书。

## 5. 文件、运行和开放问题

- [连续参数和有限时间区间证书源码](certify_first_edge_continuation.py)
- [短时及晚时解析尾证书源码](certify_first_edge_endpoints.py)
- [端点零点及分区输出](certify_first_edge_continuation_output.txt)
- [短时、晚时边界输出](certify_first_edge_endpoints_output.txt)
- [五矩投影完整传递因子输出](certify_edge_projection_output.txt)
- [输入根区间和算法依赖](certify_interpolation.py)
- [来源与哈希记录](robin_first_edge_continuation_provenance.json)

在安装 python-flint 0.9.0 的 Python 环境内，从 research 目录运行：

~~~console
python certify_first_edge_continuation.py
python certify_first_edge_endpoints.py
python certify_edge_projection.py
~~~

下一步仍需证明首边缘之外的连续谱项具有所需符号，或完成可将首边缘判据传递到整段谱的条件单穿越论证；本证书不声称完整曲率唯一变号定理或最终 Green–Stein 正性已经完成。
