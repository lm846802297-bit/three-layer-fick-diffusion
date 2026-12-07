# Q1 晚时曲率与移动阈值端点证书

## 1. 认证区间

本轮使用已经归档的 Q1 前 46 模态一阶灵敏度数据、统一谱尾定理及 60 位向外舍入区间算术，完成晚时紧致区间与阈值邻域的曲率认证。

晚时紧致区间分成三个子区间：

$$
[0.070,0.100],\qquad [0.100,0.1040],\qquad [0.1040,0.10460],
$$
每个子区间分别采用 64 个区间面板，总计 192 个面板。

## 2. 晚时紧致区间的直接曲率证书

在整个 Q1 与 \(t\in[0.070,0.10460]\) 上，得到

$$
\boxed{P_L>0,\qquad P_R>0.}
$$

并且

$$
\boxed{
-4.1373\times10^7
<g_{tt}(t,\theta)<-63.6508
}
$$
其中

$$
g(t,\theta)=\log\frac{P_R(t;\theta)}{P_L(t;\theta)}.
$$
因此晚时紧致区间上的 \(g_{tt}\) 严格为负。

谱尾使用 \(t_+=0.12\) 的 Gaussian 主控，截断第 46 模态之后的六维参数导数误差仍小于

$$
3.054\times10^{-16}<10^{-12}.
$$

## 3. 移动阈值邻域的端点恒等式

阈值区间为

$$
0.10460<t_*(\theta)<0.10464.
$$
在整个区间上，

$$
-23.117540<P_R'(t;\theta)<-23.006746.
$$
令

$$
A(t,\theta)=-P_R'(t,\theta),\qquad
\delta=t_*(\theta)-t.
$$
由 \(P_R(t_*)=0\)，有精确恒等式

$$
P_R(t,\theta)=\int_t^{t_*}A(s,\theta)\,ds.
$$
区间计算给出统一的 \(A_{\min},A_{\max}\)、\(P_R''\) 上界，以及左侧滤波率 \(P_L\) 的正下界和前两阶导数上界。由此得到

$$
(\log P_R)''
\leq
\frac{H_{2,\max}}{A_{\min}\delta}
-\frac{(A_{\min}/A_{\max})^2}{\delta^2}.
$$
加上 \(- (\log P_L)''\) 的统一绝对值上界后，得到阈值邻域的完整曲率上界。认证结果为

$$
\delta_{\max}=4.0\times10^{-5}<\delta_{\mathrm{crit}},
$$
并且

$$
\boxed{g_{tt}(t,\theta)<0,
\qquad 0.10460\leq t<t_*(\theta),\quad\theta\in Q1.}
$$

## 4. 与中心响应 jet 的组合

此前中心响应 jet 证书给出

$$
g_{tt}(t,\theta)<-48.8045005362,
\qquad t\in[0.025,0.070],\quad\theta\in Q1.
$$
本轮晚时证书覆盖 \([0.070,0.10460]\)，端点恒等式覆盖 \([0.10460,t_*(\theta))\)。因此组合得到

$$
\boxed{
g_{tt}(t,\theta)<0,
\qquad 0.025\leq t<t_*(\theta),\quad\theta\in Q1.
}
$$
也就是说，Q1 上从中心响应时间一直到移动阈值的对数曲率已经连续认证。

## 5. 可复现文件

- `q1_late_time_curvature.py`：晚时区间与阈值端点计算驱动。
- `q1_late_time_curvature_input.json`：子区间划分、面板数和验收条件。
- `q1_late_time_curvature_output.json`：曲率、正性、阈值端点上界。
- `q1_late_time_curvature_panel_data.json`：192 个原生区间面板结果。
- `q1_late_time_curvature_provenance.json`：源码、输入、模态数据、输出及运行环境指纹。

运行环境为 ChatGPT Linux、Python 3.13.5、mpmath 1.3.0、60 位区间算术，CPU 为 Intel Xeon Platinum 8573C，未使用 GPU。

## 6. 全时间域曲率状态

短时 Q1 证书现已补齐 \\(0<t\\leq0.025\\)，并与本证书的中心、晚时及阈值邻域连续接合。因此

\\[
\\boxed{g_{tt}(t,\\theta)<0,\\qquad 0<t<t_*(\\theta),\\qquad\\theta\\in Q1.}
\\]

全时间域 Q1 曲率符号现已完成认证。下一阶段为全局穿越数论证与 PR 最终验收。
