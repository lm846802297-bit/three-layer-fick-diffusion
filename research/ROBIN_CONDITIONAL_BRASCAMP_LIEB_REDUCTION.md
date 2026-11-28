# Robin 条件方差的 Brascamp–Lieb 归约与短时正裕量

## 1. 目标与精确条件方差恒等式

令 \(X_c,Z_c\) 独立，\(T_c=X_c+Z_c\)，并定义
\[
h_X(t)=\frac{f_X(t)}{F_X(t)},\qquad
h_T(t)=\frac{f_T(t)}{F_T(t)}.
\]
在条件 \(X_c+Z_c\le t\) 下，令 \(U_t=t-Z_c\)。其密度为
\[
p_t(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)},\qquad 0<u<t.
\]
已有精确恒等式
\[
h_X'(t)-h_T'(t)
=\int_0^t w_t(u)h_X''(u)\,du
-\operatorname{Var}_{\pi_t}(h_X(U_t)).
\]
分部积分给出
\[
\int_0^t w_t(u)h_X''(u)\,du
=h_X'(t)-\mathbb E_{\pi_t}[h_X'(U_t)].
\]
令
\[
A(u)=-h_X'(u),\qquad C(v)=-(\log f_Z(v))''.
\]
在已有 DRHR 结论 \(h_X'\le0\) 下，\(A\ge0\)，且
\[
\boxed{
\mathcal C(t):=\int_0^t w_t h_X''
=\mathbb E_{\pi_t}[A(U_t)]-A(t).
}
\tag{1.1}
\]
因此目标等价于
\[
\mathbb E_{\pi_t}[A(U_t)]-A(t)
>
\operatorname{Var}_{\pi_t}(h_X(U_t)).
\tag{1.2}
\]

## 2. 条件密度的曲率与 Brascamp–Lieb 方差界

条件密度的对数二阶导数为
\[
(\log p_t)''(u)
=h_X'(u)+(\log f_Z)''(t-u).
\]
所以
\[
\boxed{
-(\log p_t)''(u)=A(u)+C(t-u).
}
\tag{2.1}
\]

当前 Robin 基准已经证明
\[
(\log f_Z)''(z)<0,\qquad 0<z<z_*,
\]
其中
\[
z_*\in(0.01102,0.01103)
\]
是唯一曲率零点。因此，对 \(0<t<z_*\)，有 \(C(t-u)>0\)，进而 \(p_t\) 是严格对数凹密度。

对区间 \((0,t)\) 上的对数凹测度应用经典 Brascamp–Lieb 方差不等式：
\[
\operatorname{Var}_{\pi_t}(g(U_t))
\le
\mathbb E_{\pi_t}
\left[
\frac{g'(U_t)^2}{-(\log p_t)''(U_t)}
\right].
\]
取 \(g=h_X\)，利用 \(h_X'=-A\)，得到
\[
\boxed{
\operatorname{Var}_{\pi_t}(h_X(U_t))
\le
\mathbb E_{\pi_t}
\left[
\frac{A(U_t)^2}{A(U_t)+C(t-U_t)}
\right].
}
\tag{2.2}
\]
结合 (1.1)，得到新的严格下界
\[
\boxed{
h_X'(t)-h_T'(t)
\ge
\mathbb E_{\pi_t}
\left[
\frac{A(U_t)C(t-U_t)}
{A(U_t)+C(t-U_t)}
\right]-A(t),
\quad 0<t<z_*.
}
\tag{2.3}
\]

故在该时间区间内，一个充分条件是
\[
\boxed{
\mathbb E_{\pi_t}
\left[
\frac{A(U_t)C(t-U_t)}
{A(U_t)+C(t-U_t)}
\right]>A(t).
}
\tag{2.4}
\]
这是条件调和曲率判据。它不要求 \(h_X''\ge0\)，也不需要对协方差核的行和作 Schur 估计。

## 3. Robin 光学距离给出的短时鞍点

当前静态打平基准的光学长度为
\[
d_X=\ell_L=\frac7{22},\qquad
d_Z=\ell_R-\ell_L=\frac2{11}.
\]
短时传递矩阵渐近给出
\[
F_X(u)\sim C_Xu^{-1/2}e^{-a/u},
\qquad
f_Z(v)\sim C_Zv^{-3/2}e^{-b/v},
\]
其中
\[
a=\frac{d_X^2}{4}=\frac{49}{1936},
\qquad
b=\frac{d_Z^2}{4}=\frac1{121}.
\]
令 \(x=u/t\)。条件密度在比例变量下具有形式
\[
p_t(tx)\,t
\ \propto\
x^{-1/2}(1-x)^{-3/2}
\exp\left[-\frac{\Phi(x)}{t}\right](1+O(t)),
\]
其中
\[
\Phi(x)=\frac ax+\frac b{1-x}.
\]
其唯一极小点为
\[
\boxed{x_*=\frac{\sqrt a}{\sqrt a+\sqrt b}=\frac7{11}.}
\tag{3.1}
\]
并且
\[
\boxed{\Phi''(x_*)=\frac{121}{224}.}
\tag{3.2}
\]
标准 Laplace 展开于是给出
\[
\mathbb E_{\pi_t}[U_t]
=\frac7{11}t+O(t^2),
\qquad
\boxed{
\operatorname{Var}_{\pi_t}(U_t)
=\frac{224}{121}t^3+O(t^4).
}
\tag{3.3}
\]

## 4. 条件曲率与方差的领先系数

由
\[
h_X(u)=\frac a{u^2}+O(u^{-1})
\]
及其可微渐近，
\[
h_X'(u)=-\frac{2a}{u^3}+O(u^{-2}).
\]
在鞍点 \(u=x_*t=7t/11\) 处，
\[
\boxed{
A(x_*t)=\frac{11}{56}t^{-3}+O(t^{-2}).
}
\tag{4.1}
\]
而在终点 \(t\)，
\[
\boxed{
A(t)=\frac{49}{968}t^{-3}+O(t^{-2}).
}
\tag{4.2}
\]

利用 (3.3) 和 Laplace 展开的矩控制，
\[
\begin{aligned}
\mathcal C(t)
&=A\text{ 的条件平均增量}\\
&=\mathbb E[A(U_t)]-A(t)\\
&=\left(\frac{11}{56}-\frac{49}{968}\right)t^{-3}
+O(t^{-2})\\
&=\boxed{\frac{247}{1694}t^{-3}+O(t^{-2}).}
\end{aligned}
\tag{4.3}
\]

另一方面，Delta 方法给出
\[
\begin{aligned}
\mathcal V(t)
&=\operatorname{Var}_{\pi_t}(h_X(U_t))\\
&=h_X'(x_*t)^2\operatorname{Var}(U_t)+O(t^{-2})\\
&=\left(\frac{11}{56}\right)^2
\frac{224}{121}t^{-3}+O(t^{-2})\\
&=\boxed{\frac1{14}t^{-3}+O(t^{-2}).}
\end{aligned}
\tag{4.4}
\]
因此真实的条件方差差具有严格正的领先系数：
\[
\boxed{
\mathcal C(t)-\mathcal V(t)
=\frac9{121}t^{-3}+O(t^{-2})>0
}
\qquad(t\downarrow0).
\tag{4.5}
\]

## 5. Brascamp–Lieb 下界同样具有锐利的领先系数

由
\[
C(v)=-(\log f_Z(v))''
=\frac{2b}{v^3}+O(v^{-2}),
\]
在 \(v=(1-x_*)t=4t/11\) 处，
\[
\boxed{
C((1-x_*)t)=\frac{11}{32}t^{-3}+O(t^{-2}).
}
\tag{5.1}
\]
故鞍点处的调和曲率为
\[
\begin{aligned}
\frac{AC}{A+C}
&=
\frac{(11/56)(11/32)}
{11/56+11/32}t^{-3}+O(t^{-2})\\
&=\boxed{\frac18t^{-3}+O(t^{-2}).}
\end{aligned}
\tag{5.2}
\]
由条件分布的 Laplace 集中，
\[
\mathbb E_{\pi_t}\left[\frac{AC}{A+C}\right]
=\frac18t^{-3}+O(t^{-2}).
\]
结合 (4.2)，式 (2.3) 给出的下界为
\[
\boxed{
\frac18-\frac{49}{968}
=\frac9{121}.
}
\tag{5.3}
\]
所以 Brascamp–Lieb 方差界在短时间主阶上是渐近锐的，并且给出与直接计算完全相同的正裕量系数。

## 6. 文献位置

使用的方差工具是经典 Brascamp–Lieb 方差不等式：

- H. J. Brascamp and E. H. Lieb, “On extensions of the Brunn–Minkowski and Prékopa–Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation,” *Journal of Functional Analysis* 22 (1976), 366–389.
- A. Saumard and J. A. Wellner, “Log-concavity and strong log-concavity: A review,” *Statistics Surveys* 8 (2014), 45–114, DOI: 10.1214/14-SS107.

这些结果提供通用方差不等式；式 (2.3) 的 Robin 曲率组合以及 \(9/121\) 的系数是本模型中的具体推导，不是上述文献中的现成结论。

## 7. 结论与剩余工作

本轮已严格建立：

1. 条件方差竞争的 Brascamp–Lieb 归约 (2.3)；
2. 该归约在 \(0<t<z_*\) 有效，因为现有 Robin 证书已经证明 \(f_Z\) 在此区间对数凹；
3. 短时条件分布的鞍点为 \(U_t/t\to7/11\)；
4. 原始曲率差与 Brascamp–Lieb 下界具有相同的严格正领先系数 \(9/121\)。

尚未完成的验收只有：

- 将短时渐近余项改写为显式不等式，给出具体的 \(t_s>0\) 和非零认证裕量；
- 在紧区间 \([t_s,z_*]\) 认证式 (2.4)；
- 对 \(t\ge z_*\)，由于 \(f_Z\) 的对数凹性不再成立，继续使用精确条件方差核或此前的 \(\psi_X\) 加权恒等式，不把 Brascamp–Lieb 结论不恰当地外推。

没有重新计算谱根，没有进行时间网格扫描，也没有将尚未证明的全时间结论写成定理。
