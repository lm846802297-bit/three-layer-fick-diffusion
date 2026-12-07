# Q1 完整响应 jet 与六维曲率常数认证

## 1. 认证对象与结论

参数盒采用已归档的 Q1 物理坐标外包盒：

$$
\begin{aligned}
D_1&=25(1\pm10^{-10}), &D_2&=0.25(1\pm10^{-10}),\\
D_3&=1(1\pm10^{-10}), &z&=\frac{25}{66}(1\pm10^{-10}),\\
\kappa_L&=4(1\pm10^{-10}), &
\kappa_R&\in[3.9999999931,4.0000000069].
\end{aligned}
$$

有限模态块包含 \(1,\ldots,46\) 阶模态；无限谱尾使用配套的统一谱尾定理控制。响应 jet 计算覆盖
$$
t\in[0.025,0.070],\qquad k=0,1,\ldots,5,
$$
采用 64 个向外舍入的时间区间面板与 60 位区间算术。

中心紧致区域为
$$
\frac13\le s\le\frac23,\qquad t=s\,t_*(\theta).
$$
下文的 Q1 阈值区间给出
$$
0.0348666666666\ldots\le s\,t_*(\theta)\le0.06976,
$$
该区间包含于响应 jet 的时间计算区间。

**主要结果：** Q1 上直至五阶时间导数的完整响应 jet 已得到区间包络；左右滤波率严格为正；移动阈值为唯一简单根；六维滤波曲率常数满足
$$
\boxed{M_{1/3}(Q1)<542786.1336644482.}
$$


## 2. 模态数据与独立验证

对每个模态 \(n=1,\ldots,46\)，区间 Newton 方法给出连续 Q1 特征根包围区间，区间 Sturm 相位计数严格等于 \(n-1\)。传递矩阵计算包围以下量：
$$
\lambda_n,\quad c_{Ln},\quad c_{Rn},\quad
\partial_\alpha\lambda_n,\quad
\partial_\alpha c_{Ln},\quad
\partial_\alpha c_{Rn},
$$
对全部六个物理坐标
$$
\alpha\in\{D_1,D_2,D_3,z,\kappa_L,\kappa_R\}.
$$

认证数量：

| 计算对象 | 数量 |
|---|---:|
| Q1 特征根分支与 Sturm 编号 | 46 |
| 模态系数导数区间 | 552 |
| 特征值导数区间 | 276 |
| 独立 90 位基准点导数检查 | 126 |

126 个独立检查覆盖模态 \(1,2,3,4,5,23,46\)，分别检查左右模态系数及特征值对全部六个物理坐标的导数。所有基准点导数均落入相应的 Q1 区间。

前四模态的系数与特征值区间同时与此前归档的前四模态证书相容。

## 3. 响应 jet 公式

捕获响应写为
$$
A_i(t;\theta)=a_i(\theta)-\sum_{n=1}^{46}
 c_{in}(\theta)e^{-\lambda_n(\theta)t}+R_{i,46}(t;\theta),
\qquad i=L,R.
$$
对于 \(k\ge1\)，
$$
A_i^{(k)}=(-1)^{k+1}\sum_{n=1}^{46}
 c_{in}\lambda_n^k e^{-\lambda_nt}+R_{i,46}^{(k)}.
$$
对参数 \(\alpha\) 求导得
$$
\begin{aligned}
\partial_\alpha A_i^{(k)}
={}&(-1)^{k+1}\sum_{n=1}^{46}e^{-\lambda_nt}
\bigg[
\lambda_n^k\partial_\alpha c_{in}
+k c_{in}\lambda_n^{k-1}\partial_\alpha\lambda_n\\
&\hspace{38mm}
-tc_{in}\lambda_n^k\partial_\alpha\lambda_n
\bigg]
+\partial_\alpha R_{i,46}^{(k)}.
\end{aligned}
$$
零阶参数导数为
$$
\partial_\alpha A_i
=\partial_\alpha a_i-
\sum_{n=1}^{46}e^{-\lambda_nt}
\left(\partial_\alpha c_{in}
-tc_{in}\partial_\alpha\lambda_n\right)
+\partial_\alpha R_{i,46}.
$$

静态项使用精确阻力公式
$$
\mathcal R_L=\frac z{D_1}+\frac{1/2-z}{D_2}+\frac1{\kappa_L},
\qquad
\mathcal R_R=\frac1{2D_3}+\frac1{\kappa_R},
$$
$$
a_L=\frac{\mathcal R_R}{\mathcal R_L+\mathcal R_R},
\qquad
 a_R=\frac{\mathcal R_L}{\mathcal R_L+\mathcal R_R}.
$$

归一化响应与滤波率定义为
$$
F_i=\frac{A_i}{a_i},\qquad
P_i=F_i'+\frac{F_i''}{\lambda_1}.
$$
因此，直至 \(A_i^{(5)}\) 的响应 jet 可给出 \(P_i,P_i',P_i'',P_i'''\) 及所需的参数导数。

## 4. 统一响应 jet 区间

第 46 模态之后的无限谱尾满足
$$
\max_{i,\alpha,\,0\le k\le5}
\sup_{\theta\in Q1,\,t\in[0.025,0.070]}
\left|\partial_t^k\partial_\alpha R_{i,46}\right|
<2.918\times10^{-16}.
$$
对于阈值区间，使用同一 Gaussian 谱尾主控并取 \(t_+=0.12\)，对应最大误差为
$$
<3.054\times10^{-16}.
$$
两个谱尾上界均低于预先固定的 \(10^{-12}\) 验收阈值。

滤波率严格正的统一下界为
$$
\boxed{P_L>2.9442039352643726,\qquad
P_R>2.7492034775798521.}
$$
时间导数绝对值的统一上界为：

| 上界 | 左侧 | 右侧 |
|---|---:|---:|
| \(\sup|P_i|\) | 17.014306 | 31.257837 |
| \(\sup|P_i'|\) | 875.258198 | 1056.643678 |
| \(\sup|P_i''|\) | 55580.637095 | 117506.340604 |
| \(\sup|P_i'''|\) | 3265931.636482 | 28860726.258473 |

直至 \(P_i''\) 的完整六维参数导数上界保存在原生 JSON 输出及 64 面板归档中。

## 5. 曲率与移动阈值证书

定义
$$
g(t,\theta)=\log\frac{P_R(t;\theta)}{P_L(t;\theta)},
\qquad
\Psi(s,\theta)=t_*(\theta)^2g_{tt}(s t_*(\theta),\theta).
$$
64 个时间区间面板的向外舍入覆盖给出
$$
\boxed{-6384.6638358387<g_{tt}(t,\theta)<-48.8045005362}
$$
对全部 \(\theta\in Q1\) 及 \(t\in[0.025,0.070]\) 成立；同时有
$$
\sup|g_{ttt}|<1.002534\times10^6.
$$

移动阈值在整个 Q1 上被包围于
$$
\boxed{0.10460<t_*(\theta)<0.10464.}
$$
在区间两端，
$$
P_R(0.10460;Q1)\subset[4.9007977,4.9043011]\times10^{-4},
$$
$$
P_R(0.10464;Q1)\subset[-4.3240540,-4.3205520]\times10^{-4}.
$$
在整个阈值区间内，
$$
\boxed{-23.117540<P_R'(t;Q1)<-23.006746.}
$$
因此阈值在整个 Q1 上是唯一简单根。其参数导数满足
$$
\begin{aligned}
|\partial_{D_1}t_*|&<2.784\times10^{-5},\\
|\partial_{D_2}t_*|&<0.057276,\\
|\partial_{D_3}t_*|&<0.105400,\\
|\partial_z t_*|&<0.288544,\\
|\partial_{\kappa_L}t_*|&<0.014010,\\
|\partial_{\kappa_R}t_*|&<0.010542.
\end{aligned}
$$

特别地，对 \(s\in[1/3,2/3]\)，
$$
s t_*(Q1)\subset[0.0348666666\ldots,0.06976]\subset[0.025,0.070].
$$
因此，直接的 Q1 曲率区间证书给出
$$
\boxed{\sup_{s\in[1/3,2/3],\,\theta\in Q1}\Psi(s,\theta)<-0.5339778490.}
$$

## 6. 六维 Lipschitz 常数

固定使用以下无量纲相对坐标范数
$$
\|\delta\theta\|_{\rm rel}^2=
\left(\frac{\delta D_1}{25}\right)^2+
\left(\frac{\delta D_2}{0.25}\right)^2+
(\delta D_3)^2+
\left(\frac{66\delta z}{25}\right)^2+
\left(\frac{\delta\kappa_L}{4}\right)^2+
\left(\frac{\delta\kappa_R}{4}\right)^2.
$$
对应于引理中的尺度向量
$$
(s_{D_1},s_{D_2},s_{D_3},s_z,s_{\kappa_L},s_{\kappa_R})
=(0.04,4,1,2.64,0.25,0.25).
$$
对应的代数上界为
$$
M_{1/3,\alpha}
=2T_*T_\alpha B_g
+T_*^2(B_{q,\alpha}+T_\alpha B_{g,3}),
$$
$$
M_{1/3}
=\left(\sum_\alpha\frac{M_{1/3,\alpha}^2}{s_\alpha^2}\right)^{1/2}.
$$
其中 \(B_g\)、\(B_{g,3}\) 与 \(B_{q,\alpha}\) 按六参数滤波曲率引理第 3 节定义，所有输入均采用本轮区间上界。

将响应 jet 上界、简单阈值导数上界代入六参数滤波曲率引理的代数估计，得到
$$
\begin{aligned}
M_{D_1}&<116.034232,\\
M_{D_2}&<205400.508005,\\
M_{D_3}&<326015.909178,\\
M_z&<990681.413039,\\
M_{\kappa_L}&<41990.796198,\\
M_{\kappa_R}&<32263.448784.
\end{aligned}
$$
因此
$$
\boxed{M_{1/3}(Q1)<542786.133665.}
$$

Q1 物理参数盒在相对坐标范数下的半径满足
$$
\sup_{\theta\in Q1}\|\theta-\theta_0\|_{\rm rel}
<1.739433\times10^{-9}.
$$
中心持续性半径满足
$$
\boxed{\rho_{\rm central}
=\frac{1.4306}{2M_{1/3}(Q1)}
>1.317830\times10^{-6}.}
$$
Q1 的相对半径比中心持续性半径小 757.6 倍以上。Lipschitz 位移上界小于 \(9.442\times10^{-4}\)，结合基准中心裕量 \(m_{1/3}>1.4306\)，得到
$$
\boxed{\sup_{s\in[1/3,2/3],\,\theta\in Q1}\Psi(s,\theta)<-1.4296558602.}
$$

## 7. 可复现性与归档

- 源码： `q1_response_jet.py`
- 输入： `q1_response_jet_input.json`
- 汇总输出： `q1_response_jet_output.json`
- 模态一阶灵敏度： `q1_modal_first_variations_1_to_46.json`
- 独立基准检查： `q1_modal_independent_validation.json`
- 原生 64 面板响应 jet 输出： `q1_response_jet_panel_data.json`
- Provenance： `q1_response_jet_provenance.json`

运行环境：ChatGPT Linux 容器，Python 3.13.5，mpmath 1.3.0，60 位区间算术；独立基准微分采用 90 位精度；CPU 为 Intel Xeon Platinum 8573C，未使用 GPU。

源码、输入、全部原生输出及 provenance 均保存 SHA-256 指纹。中心响应 jet 与 M_{1/3}(Q1) 已完成认证。短时证书现已补齐；结合中心、晚时和阈值端点证书，Q1 全时间域曲率符号 g_{tt}<0（0<t<t_*(theta)）现已完成。下一阶段集中于全局穿越数论证。