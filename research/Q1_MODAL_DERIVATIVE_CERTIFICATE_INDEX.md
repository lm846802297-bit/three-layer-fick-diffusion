# Q1 有限模态一阶灵敏度与中心响应 jet 证书索引

## 1. 认证范围

Q1 的物理坐标外包盒覆盖此前固定的精确 normal-chart 参数盒。统一计算使用 60 位 mpmath.iv 向外舍入区间算术，独立基准点微分使用 90 位 mpmath.diff。

对每个模态 \(n=1,\ldots,46\)，计算并保存：
\[
\lambda_n,\quad c_{Ln},\quad c_{Rn},\quad
\partial_\alpha\lambda_n,\quad
\partial_\alpha c_{Ln},\quad
\partial_\alpha c_{Rn},
\]
其中
\[
\alpha\in\{D_1,D_2,D_3,z,\kappa_L,\kappa_R\}.
\]

认证数量：

| 计算对象 | 数量 |
|---|---:|
| 连续 Q1 特征根分支 | 46 |
| Sturm 模态编号 | 46 |
| 左右模态系数参数导数区间 | 552 |
| 特征值参数导数区间 | 276 |
| 独立 90 位基准点导数检查 | 126 |

126 个独立检查覆盖模态 \(1,2,3,4,5,23,46\)，分别检查左右模态系数和特征值对六个物理坐标的导数。全部 126 个基准点导数均落入相应区间。其余模态的连续 Q1 区间由统一区间自动微分与根包围计算给出。

## 2. 模态区间计算

主驱动为 q1_response_jet.py，输入为 q1_response_jet_input.json。每个模态采用：

1. 特征方程端点残差的 Q1 严格异号检查；
2. \(F_k\) 在初始根区间及收缩区间内排除零；
3. 区间 Newton 收缩，得到连续 Q1 特征根包围；
4. 独立第七个自动微分槽计算 \(F_k\)，并使用
   \[
   \partial_\alpha k_n=-\frac{F_\alpha}{F_k};
   \]
5. 三层精确三角积分计算 \(L^2\) 归一化；
6. 区间相位传播，验证每个根分支恰有 \(n-1\) 个内部零点。

模态一阶灵敏度原生结果以无损压缩片段保存。索引文件为：
- q1_response_jet_modal_archive_index.json

恢复所有原生模态 JSON 的工具为：
- restore_q1_response_jet_outputs.py

## 3. 无限谱尾

统一谱尾定理对 \(n\ge19\) 给出
\[
2.1n^2\le\lambda_n\le24n^2,
\qquad
|\partial_\alpha\lambda_n|\le2000n^2,
\]
\[
|c_{in}|\le90n^{-2},
\qquad
|\partial_\alpha c_{in}|\le1.5\times10^{11}n^{-1}.
\]

在中心响应 jet 时间区间 \([0.025,0.070]\) 上，截断 \(N=46\) 后的六维参数导数谱尾满足
\[
\max_{i,\alpha,0\le k\le5}
\sup_{\theta\in Q1,\ t\in[0.025,0.070]}
\left|\partial_t^k\partial_\alpha R_{i,46}\right|
<2.918\times10^{-16}.
\]

阈值区间计算取 \(t_+=0.12\)，相同尾项主控给出
\[
\max_{i,\alpha,0\le k\le5}
\sup_{\theta\in Q1,\ t\in[0.10460,0.10464]}
\left|\partial_t^k\partial_\alpha R_{i,46}\right|
<3.054\times10^{-16}.
\]

两者均低于预先固定的 \(10^{-12}\) 误差阈值。

## 4. 完整响应 jet

捕获响应写为
\[
A_i(t;\theta)=a_i(\theta)
-\sum_{n=1}^{46}c_{in}(\theta)e^{-\lambda_n(\theta)t}
+R_{i,46}(t;\theta).
\]

对于 \(k\ge1\)，
\[
A_i^{(k)}
=(-1)^{k+1}\sum_{n=1}^{46}
c_{in}\lambda_n^k e^{-\lambda_nt}
+R_{i,46}^{(k)}.
\]

参数导数为
\[
\begin{aligned}
\partial_\alpha A_i^{(k)}
={}&(-1)^{k+1}\sum_{n=1}^{46}e^{-\lambda_nt}
\big[
\lambda_n^k\partial_\alpha c_{in}
+k c_{in}\lambda_n^{k-1}\partial_\alpha\lambda_n\\
&\hspace{35mm}
-tc_{in}\lambda_n^k\partial_\alpha\lambda_n
\big]
+\partial_\alpha R_{i,46}^{(k)}.
\end{aligned}
\]

静态项使用精确阻力表达式：
\[
\mathcal R_L=\frac z{D_1}+\frac{1/2-z}{D_2}+\frac1{\kappa_L},
\qquad
\mathcal R_R=\frac1{2D_3}+\frac1{\kappa_R},
\]
\[
a_L=\frac{\mathcal R_R}{\mathcal R_L+\mathcal R_R},
\qquad
a_R=\frac{\mathcal R_L}{\mathcal R_L+\mathcal R_R}.
\]

定义
\[
F_i=\frac{A_i}{a_i},
\qquad
P_i=F_i'+\frac{F_i''}{\lambda_1}.
\]

64 个时间面板的 Q1 区间计算给出
\[
\boxed{P_L>2.9442039352643726,\qquad
P_R>2.7492034775798521.}
\]

同时得到
\[
\boxed{
-6384.6638358387
<g_{tt}(t,\theta)
<-48.8045005362
}
\]
对所有 \(\theta\in Q1\)、\(t\in[0.025,0.070]\) 成立，其中
\[
g(t,\theta)=\log\frac{P_R(t;\theta)}{P_L(t;\theta)}.
\]

原生 64 面板响应 jet 数据以无损压缩片段保存，索引文件为：
- q1_response_jet_panel_archive_index.json

## 5. Q1 移动阈值

区间端点符号与整个区间上的导数界给出唯一简单根：
\[
\boxed{0.10460<t_*(\theta)<0.10464,\qquad \theta\in Q1.}
\]

并且
\[
-23.117540<P_R'(t;Q1)<-23.006746
\]
在整个阈值区间内成立。

移动阈值参数导数由
\[
\partial_\alpha t_*
=-\frac{\partial_\alpha P_R(t_*;\theta)}
{P_R'(t_*;\theta)}
\]
计算并得到严格区间上界。

对 \(s\in[1/3,2/3]\)，
\[
s\,t_*(Q1)
\subset[0.0348666666\ldots,0.06976]
\subset[0.025,0.070].
\]

因此中心紧致区域的响应 jet 完全落在已认证时间区间内。

## 6. 六维曲率常数

固定无量纲相对坐标范数
\[
\|\delta\theta\|_{\rm rel}^2
=\left(\frac{\delta D_1}{25}\right)^2
+\left(\frac{\delta D_2}{0.25}\right)^2
+(\delta D_3)^2
+\left(\frac{66\delta z}{25}\right)^2
+\left(\frac{\delta\kappa_L}{4}\right)^2
+\left(\frac{\delta\kappa_R}{4}\right)^2.
\]

相应尺度向量为
\[
(s_{D_1},s_{D_2},s_{D_3},s_z,s_{\kappa_L},s_{\kappa_R})
=(0.04,4,1,2.64,0.25,0.25).
\]

使用六参数滤波曲率引理中的代数上界，得到
\[
\boxed{M_{1/3}(Q1)<542786.133665.}
\]

Q1 在该范数下的相对半径满足
\[
\sup_{\theta\in Q1}\|\theta-\theta_0\|_{\rm rel}
<1.739433\times10^{-9}.
\]

中心持续性半径为
\[
\rho_{\rm central}
=\frac{1.4306}{2M_{1/3}(Q1)}
>1.317830\times10^{-6}.
\]

因此 Q1 半径小于中心持续性半径 757.6 倍以上。并且直接的 Q1 曲率区间还给出
\[
\boxed{
\sup_{s\in[1/3,2/3],\,\theta\in Q1}
t_*^2g_{tt}(s t_*,\theta)<-0.5339778490.
}
\]

## 7. 可复现文件

| 文件 | 内容 |
|---|---|
| q1_response_jet.py | 完整区间响应 jet 与 \(M_{1/3}\) 计算驱动 |
| q1_response_jet_input.json | Q1 参数盒、根基准、时间面板、误差阈值 |
| q1_response_jet_output.json | 响应 jet、滤波率、阈值、曲率与 \(M_{1/3}\) 汇总 |
| q1_modal_independent_validation.json | 126 个独立 90 位基准点导数检查 |
| q1_response_jet_provenance.json | 环境、硬件、源码/输入/输出 SHA-256 |
| Q1_RESPONSE_JET_AND_M_1_3_CERTIFICATE.md | 完整数学与数值证书 |
| q1_response_jet_modal_archive_index.json | 模态原生输出恢复索引 |
| q1_response_jet_panel_archive_index.json | 64 面板原生输出恢复索引 |
| restore_q1_response_jet_outputs.py | 无损恢复工具 |

源码、输入、汇总输出、独立验证、64 面板原生数据及模态原生数据均已归档，并在 provenance 中记录 SHA-256。

## 8. 全时间域 Q1 曲率

短时证书现已覆盖 \\(0,0.025]\\)，中心响应 jet 覆盖 \\([0.025,0.070]\\)，晚时证书覆盖 \\([0.070,0.10460]\\)，阈值端点恒等式覆盖 \\([0.10460,t_*(\\theta))\\)。各区间在端点连续接合，因此

\\[
\\boxed{g_{tt}(t,\\theta)<0,\\qquad 0<t<t_*(\\theta),\\qquad\\theta\\in Q1.}
\\]

Q1 全时间域曲率符号现已完成认证。下一阶段集中于全局穿越数论证与 PR 最终验收。短时原生数据、169 面板 ledger 和 provenance 见 Q1_SHORT_TIME_CURVATURE_CERTIFICATE.md 与 Q1_SHORT_TIME_RECONSTRUCTION_RECORD.md。

## 9. 晚时紧致区间与阈值邻域

在中心响应 jet 证书之后，进一步完成了 Q1 晚时曲率认证：
\[
[0.070,0.100],\quad[0.100,0.1040],\quad[0.1040,0.10460],
\]
每段 64 个向外舍入区间面板，共 192 个面板。结果为
\[
P_L>0,\qquad P_R>0,\qquad
g_{tt}(t,\theta)<-63.6508
\]
在整个晚时紧致区间成立。

阈值邻域采用精确端点恒等式
\[
P_R(t,\theta)=\int_t^{t_*(\theta)}-P_R'(s,\theta)\,ds.
\]
区间计算给出 \(A_{\min}\)、\(A_{\max}\)、\(P_R''\) 上界及左侧 \(\log P_L\) 曲率上界。以
\[
\delta_{\max}=0.10464-0.10460=4\times10^{-5}
\]
代入端点不等式后，得到
\[
g_{tt}(t,\theta)<0,\qquad
0.10460\le t<t_*(\theta),\quad\theta\in Q1.
\]

因此，结合中心响应 jet，已经完成
\[
\boxed{
g_{tt}(t,\theta)<0,\qquad
0.025\le t<t_*(\theta),\quad\theta\in Q1.
}
\]

对应文件：
- q1_late_time_curvature.py
- q1_late_time_curvature_input.json
- q1_late_time_curvature_output.json
- q1_late_time_curvature_provenance.json
- Q1_LATE_TIME_CURVATURE_AND_THRESHOLD_CERTIFICATE.md
- q1_late_time_panel_archive_index.json
- restore_q1_late_time_panel.py

晚时 192 面板原生数据以两段无损压缩 payload 保存，恢复工具会校验原始 JSON SHA-256。
