# A sharp obstruction for the special one-crossing input class

**Date:** 2026-12-09  
**Status:** exact analytic counterexample  
**Scope:** one zero-inflated exponential smoothing factor

## 1. Question

Consider
\[
(Tf)(t)=a f(t)+(1-a)\lambda\int_0^t e^{-\lambda(t-s)}f(s)\,ds,
\qquad a=\frac{\lambda}{\mu}\in(0,1).
\]
The input class arising in the common-kernel problem has
\[
f(0)>0,\qquad f(\infty)=0,\qquad f'=+,-,+,
\]
and one sign change from positive to negative.

The derivative pattern alone does not guarantee that \(T f\) has at most one sign change.

## 2. Exact counterexample

Choose
\[
\lambda=1,\qquad \mu=2,\qquad a=\frac12,
\]
and define the continuous, piecewise smooth input
\[
f(t)=
\begin{cases}
1+t,&0\le t\le1,\\
6-4t,&1\le t\le2,\\
-2+199(t-2),&2\le t\le2.01,\\
-0.01e^{-(t-2.01)/2},&t\ge2.01.
\end{cases}
\tag{1}
\]
It is strictly increasing, strictly decreasing, and strictly increasing on the three successive open intervals. Its unique zero is \(t=3/2\), and it approaches zero from below.

Set
\[
y(t)=\int_0^t e^{-(t-s)}f(s)\,ds,
\qquad
q(t)=Tf(t)=\frac{f(t)+y(t)}2.
\]

The first two exact values are
\[
y(1)=1,
\qquad
y(2)=e^{-1}+e^{-1}(2e-6)=2-\frac5e.
\]
Since \(f(2)=-2\),
\[
\boxed{q(2)=-\frac5{2e}<0.}
\tag{2}
\]

For \(0\le u\le0.01\), the ramp satisfies \(f(2+u)\ge-2\). Therefore
\[
\begin{aligned}
y(2.01)
&=e^{-0.01}y(2)
 +\int_0^{0.01}e^{-(0.01-u)}f(2+u)\,du\\
&\ge e^{-0.01}\left(2-\frac5e\right)
 -2(1-e^{-0.01}).
\end{aligned}
\]
Using \(e>27/10\) and \(e^{-0.01}>0.99\), we obtain
\[
y(2)>\frac4{27},
\qquad
y(2.01)>\frac{19}{150}.
\]
As \(f(2.01)=-1/100\),
\[
\boxed{q(2.01)>\frac7{120}>0.}
\tag{3}
\]

Finally, put \(\tau=t-2.01\). On the exponential tail,
\[
y(t)=\left(y(2.01)+\frac1{50}\right)e^{-\tau}
 -\frac1{50}e^{-\tau/2}.
\]
Consequently
\[
q(t)=\frac12\left[
\left(y(2.01)+\frac1{50}\right)e^{-\tau}
-\frac3{100}e^{-\tau/2}
\right]<0
\]
for all sufficiently large \(t\).

Since \(q(0)=1/2>0\), equations (2)--(3) and the negative tail show that
\[
\boxed{S^-(Tf)\ge3.}
\tag{4}
\]
Thus a single zero-inflated exponential factor can turn a one-crossing input with derivative pattern \(+,-,+\) into an output with at least three sign changes.

## 3. Smooth inputs

The function in (1) is continuous and piecewise smooth, with strict derivative signs on each open monotonicity interval. Smooth the derivative transitions in arbitrarily small neighborhoods of \(t=1,2,2.01\), preserving the sign sequence \(+,-,+\), and retain the same negative exponential tail.

The signs in (2)--(3) have strict margins. By choosing the smoothing neighborhoods sufficiently small, the corresponding output signs at nearby interior sample points remain unchanged. The initial positive sign and eventual negative tail also persist.

Hence there are smooth inputs with exactly the same qualitative shape and with at least three output sign changes.

## 4. The exact sufficient condition remains useful

Write \(f=-u\) after its unique input crossing, with \(u>0\), and let
\[
r_u(t)=-\frac{u'(t)}{u(t)}.
\]
At an output zero, direct differentiation gives
\[
(Tf)'(t)=a u(t)\,[r_u(t)-\mu].
\]
Therefore the following condition is sufficient:

\[
\boxed{
r_u(t)<\mu
\quad\text{at every zero of }Tf.
}
\tag{5}
\]

Every output zero is then a strict downward crossing. Since the output is negative once the exponential-memory variable becomes nonpositive, there can be at most one crossing.

The counterexample violates (5) during its rapid final rise. It therefore identifies the precise mechanism behind the failure: the direct component \(a f\) responds immediately to the rise of \(f\), while the exponential-memory component retains the earlier positive contribution.

## 5. Consequence for the Robin common-kernel problem

The factorwise strategy cannot be justified from
\[
G(0)>0,\qquad G(\infty)=0,\qquad G'=+,-,+,
\]
and the single-crossing property alone.

For the actual Robin benchmark, the relevant induction is
\[
f_0=G,\qquad f_n=T_n f_{n-1}.
\]
A factor-by-factor proof must verify the threshold condition (5) for each intermediate input, with \(\mu=\mu_n\). The first factor is the critical case; after it, the remaining factors have substantially larger thresholds in the benchmark.

This gives a focused next task: evaluate and certify the logarithmic-decay rate at the zero contacts of the actual successive Robin inputs. The unrestricted preservation conjecture is settled negatively by (4); the benchmark-specific question remains open.

## 6. Verification status

All sign conclusions above follow from exact integral identities and elementary inequalities. No floating-point root search, finite-mode truncation, or external numerical solver is used in this counterexample. The constants \(\lambda=1\), \(\mu=2\), the piecewise input, and the exact sign certificates (2)--(3) fully specify the example.
