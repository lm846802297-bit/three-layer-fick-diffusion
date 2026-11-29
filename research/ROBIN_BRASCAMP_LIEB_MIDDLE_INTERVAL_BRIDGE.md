# Robin 中间时间 Brascamp–Lieb 桥：无量纲曲率与条件相位

## 1. 目标

沿用
\[
A(t)=-h_X'(t),\qquad C(t)=-(\log f_Z(t))'',
\]
以及条件密度
\[
p_t(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)},\qquad 0<u<t.
\]
在 \(0<t<z_*\) 内，已有证书给出 \(C(t-u)>0\)，而 \(A\ge0\)。Brascamp–Lieb 因而给出
\[
h_X'(t)-h_T'(t)\ge
\mathbb E_{\pi_t}\!\left[
\frac{A(U_t)C(t-U_t)}{A(U_t)+C(t-U_t)}
\right]-A(t).
\]
记
\[
\mathcal H_t(u)=\frac{A(u)C(t-u)}{A(u)+C(t-u)}.
\]
中间时间只需证明
\[
\boxed{\mathbb E_{\pi_t}[\mathcal H_t(U_t)]>A(t).}
\tag{1.1}
\]

## 2. 无量纲化：把积分竞争变成点态比较

定义两个精确无量纲函数
\[
\alpha_X(s)=\frac{s^3A(s)}{a_X},\qquad
\gamma_Z(s)=\frac{s^3C(s)}{a_Z},
\]
其中
\[
a_X=\frac{d_X^2}{2}=\frac{49}{968},\qquad
a_Z=\frac{d_Z^2}{2}=\frac{2}{121},\qquad
\frac{a_X}{a_Z}=\frac{49}{16}.
\]
令 \(x=u/t\)。直接代数整理得到
\[
\boxed{
\frac{\mathcal H_t(xt)}{A(t)}
=
\left\{
\alpha_X(t)\left[
\frac{x^3}{\alpha_X(xt)}
+\frac{49}{16}\frac{(1-x)^3}{\gamma_Z((1-x)t)}
\right]
\right\}^{-1}.
}
\tag{2.1}
\]

这一步很关键：如果能在三个时间层上分别认证 \(\alpha_X\) 的上下界和 \(\gamma_Z\) 的下界，就能得到一个完全显式的点态下界。式 (2.1) 中的方括号是关于 \(x\) 的凸函数，所以在固定区间上的最大值只需检查两个端点。

选取中心区间
\[
\boxed{\mathcal I=[0.48,0.92].}
\]
对 \(t\in[0.0015,z_*]\)，把时间分成三个区间。当前 300 模高精度谱探测给出的保守候选界为：

| 时间层 | \(\alpha_X(t)\) 上界 | \(\alpha_X(xt)\) 下界 | \(\gamma_Z((1-x)t)\) 下界 | 由 (2.1) 得到的中心区间点态下界 |
|---|---:|---:|---:|---:|
| \(0.0015\le t\le0.005\) | 0.99 | 0.95 | 0.75 | 1.229 |
| \(0.005\le t\le0.009\) | 0.96 | 0.90 | 0.61 | 1.200 |
| \(0.009\le t\le0.01103\) | 0.91 | 0.88 | 0.54 | 1.190 |

这里最后一列是把每一行的三个系数代入 (2.1)，并在 \(x=0.48,0.92\) 两端取最小值所得。故待完成的区间验收目标可以固定为
\[
\boxed{
\mathcal H_t(xt)>1.19\,A(t),
\quad x\in[0.48,0.92],\
0.0015\le t\le z_*.
}
\tag{2.2}
\]
表中的系数目前是 15 点浮点探测后的保守候选值，尚不是区间证书；它们是下一轮谱尾认证的固定验收目标。

## 3. 条件分布的主相位具有精确变换

先暂时去掉 Robin 传递矩阵产生的乘法修正，保留两个光学主因子
\[
b_d(s)=\frac{1}{\sqrt{\pi s}}e^{-d^2/(4s)},\qquad
g_d(s)=\frac{d}{2\sqrt\pi}s^{-3/2}e^{-d^2/(4s)}.
\]
则未归一化的条件密度主项为
\[
b_{d_X}(tx)g_{d_Z}(t(1-x))
\propto
x^{-1/2}(1-x)^{-3/2}e^{-\phi(x)/t},
\]
其中
\[
\phi(x)=\frac{a}{x}+\frac{b}{1-x},\qquad
a=\frac{49}{1936},\quad b=\frac1{121}.
\]

令
\[
A_0=\sqrt a=\frac7{44},\qquad
B_0=\sqrt b=\frac1{11},
\qquad
q^2=\frac{B_0x}{A_0(1-x)}
=\frac47\frac{x}{1-x}.
\]
直接计算得到
\[
x=\frac{A_0q^2}{B_0+A_0q^2},
\]
\[
x^{-1/2}(1-x)^{-3/2}\,dx
=2\sqrt{\frac{A_0}{B_0}}\,dq,
\]
以及
\[
\phi(x)
=A_0^2+B_0^2+A_0B_0(q^2+q^{-2}).
\]
因此主相位条件分布在 \(q>0\) 上的密度恰好正比于
\[
\boxed{e^{-\gamma(q^2+q^{-2})},\qquad
\gamma=\frac{A_0B_0}{t}=\frac7{484t}.}
\tag{3.1}
\]
其归一化积分是精确的：
\[
\int_0^\infty e^{-\gamma(q^2+q^{-2})}\,dq
=\frac{\sqrt\pi}{2\sqrt\gamma}e^{-2\gamma}.
\]

中心区间 \(x\in[0.48,0.92]\) 对应
\[
q_-= \sqrt{\frac{48}{91}},\qquad
q_+= \sqrt{\frac{46}{7}}.
\]
令 \(\psi(q)=q^2+q^{-2}\)。左尾 \(q<q_-\) 可用
\[
\psi(q)\ge\psi(q_-)+|\psi'(q_-)|(q_--q)
+\frac{\psi''(q_-)}2(q_--q)^2
\]
控制；右尾 \(q>q_+\) 可用
\[
\psi(q)\ge\psi(q_+)+\psi'(q_+)(q-q_+)+(q-q_+)^2
\]
控制，因为 \(\psi''(q)\ge2\)。

取 \(z_*<0.01103\)，故
\[
\gamma\ge\gamma_0=\frac7{484(0.01103)}>1.3112.
\]
对左、右尾的归一化高斯上界分别记为 \(B_L(\gamma),B_R(\gamma)\)。其一般形式为
\[
B(\gamma)=\frac{2\sqrt\gamma}{\sqrt\pi}
e^{-\gamma\Delta}
\int_0^\infty e^{-\gamma(ay+my^2/2)}\,dy,
\]
其中 \(\Delta=\psi(q_\pm)-2\)。微分后有
\[
B'(\gamma)\le B(\gamma)\left(\frac1{2\gamma}-\Delta\right)<0
\]
（左尾 \(\Delta>0.423\)，右尾更大）。因此最坏情形确实发生在 \(\gamma=\gamma_0\)，无需对时间作扫描。代入上述高斯尾积分，得到主相位分布的解析界
\[
\boxed{
\mathbb P_0(x\notin[0.48,0.92])<0.0933,
\qquad
\mathbb P_0(x\in[0.48,0.92])>0.9067.
}
\tag{3.2}
\]
这是主相位的解析结果，不依赖时间扫描。

## 4. 从主相位传递到真实 Robin 条件分布

定义精确修正因子
\[
\mathcal R_t(x)=
\frac{F_X(tx)}{b_{d_X}(tx)}
\frac{f_Z(t(1-x))}{g_{d_Z}(t(1-x))}.
\]
在移位后的谱乘积分解中，可写成
\[
F_X(u)=K_Xe^{cu}b_{d_X}(u)M_X(u),\qquad
f_Z(v)=K_Ze^{cv}g_{d_Z}(v)M_Z(v).
\]
由于 \(u+v=t\)，乘积中的 \(e^{cu}e^{cv}=e^{ct}\) 与 \(x\) 无关，并在条件归一化时完全消去。因此，真正需要控制的是残余传递矩阵因子
\[
\boxed{\mathcal R_t(x)\propto M_X(tx)M_Z((1-x)t),}
\]
而不是移位指数本身。常数因子在归一化时消去。真实条件概率满足
\[
\pi_t(x\in\mathcal I)
=
\frac{\int_{\mathcal I}\mathcal R_t(x)\,d\mu_{0,t}(x)}
{\int_0^1\mathcal R_t(x)\,d\mu_{0,t}(x)},
\]
其中 \(\mu_{0,t}\) 是 (3.1) 对应的主相位概率测度。

因此，只要通过 Robin 传递矩阵证明
\[
\boxed{
\frac{\sup_{0<x<1}\mathcal R_t(x)}
{\inf_{0<x<1}\mathcal R_t(x)}
\le1.7,
\qquad 0.0015\le t\le z_*,
}
\tag{4.1}
\]
就有
\[
\pi_t(\mathcal I)
\ge
\frac{0.9067}{0.9067+1.7(1-0.9067)}
>0.851.
\tag{4.2}
\]

将 (2.2) 与 (4.2) 合并，
\[
\frac{\mathbb E_{\pi_t}[\mathcal H_t(U_t)]}{A(t)}
\ge1.19\times0.851>1.012.
\]
因此，**只要完成 (2.2) 的区间谱界和 (4.1) 的传递矩阵修正因子界，就能得到中间时间的严格正裕量。**

## 5. 300 模谱探测

对固定 \(\kappa=4\) 基准，使用全谱与右半谱各 300 个模态，计算
\[
\alpha_X(s)=\frac{s^3A(s)}{49/968},\qquad
\gamma_Z(s)=\frac{s^3C(s)}{2/121}.
\]
得到的 15 点探测范围为：

| 时间层 | \(\alpha_X(t)\) | \(\alpha_X(xt)\) | \(\gamma_Z((1-x)t)\) |
|---|---:|---:|---:|
| I1 | [0.9471, 0.9853] | [0.9524, 0.9929] | [0.7672, 0.9892] |
| I2 | [0.8948, 0.9472] | [0.9028, 0.9765] | [0.6287, 0.9637] |
| I3 | [0.8778, 0.8949] | [0.8843, 0.9559] | [0.5591, 0.9346] |

在 \(t=0.0015,0.005,0.009,0.01102\) 四个探测点，中心区间的截断条件质量比分别约为
\[
0.9986,\quad0.9644,\quad0.9335,\quad0.9252.
\]
中心区间上的点态调和曲率与 \(A(t)\) 的最小比值约为
\[
1.28,\quad1.29,\quad1.29,\quad1.28.
\]
这些结果支持上述解析路线，但由于采用有限模浮点探测和截断积分，**不作为定理或认证结果**。

## 6. 下一轮的固定验收标准

只完成以下三项，不重新研究其他概率工具：

1. **曲率系数认证：** 用区间根括区和解析谱尾，认证第 2 节三个时间层的 \(\alpha_X,\gamma_Z\) 保守界。
2. **修正因子认证：** 从已有 \(X_c,Z_c\) 双曲传递矩阵分解出发，证明 \(\sup\mathcal R_t/\inf\mathcal R_t\le1.7\)。
3. **最终合并：** 使用 (3.2)、(4.2) 和 (2.2)，得到严格的中间时间正裕量。

目前 (3.1) 的变量变换和归一化恒等式已解析建立；(3.2) 的尾积分上界公式已解析建立，其 0.9067 数值舍入仍需补一个向外区间核验。第 2 节的系数界和第 4 节的修正因子界也仍待区间认证。短时证书仍独立成立，不受这些待办影响。



## 7. Updated \(Z_c\) curvature status — executed certificate

The archived source robin_gamma_interval_certificate.py has now been executed against its archived input. The native run passed the short-time reflection bound and all 2,118 Taylor mean-value interval boxes. The certified bounds are
\[
\gamma_Z(v)>0.75\quad(0<v\le0.0026),
\]
\[
\gamma_Z(v)>0.62\quad(0<v\le0.00468),
\qquad
\gamma_Z(v)>0.55\quad(0<v\le0.0057356).
\]
The three interval lower endpoints are respectively \(0.76453122795203076147\), \(0.62780550726628488232\), and \(0.55827996692042732741\). The calculation uses the analytic Gaussian right-spectrum tail and does not assume that \(\gamma_Z\) is monotone. Native output and source/input/output hashes are recorded in robin_gamma_interval_certificate_provenance.json.

Thus the \(Z_c\) factor in the pointwise harmonic-curvature formula is rigorously controlled throughout the required middle-time range. The \(X_c\) factors \(\alpha_X(t)\) and \(\alpha_X(xt)\) remain to be certified; the 300-mode ranges in Section 5 remain exploratory and are not used as theorem inputs.
