# Second spectral factor T2: benchmark single-crossing theorem

<badge color="success">Analytic theorem completed for the fixed three-layer Robin benchmark</badge>

The first factor \(f_1=T_1G\) has already been proved to have exactly one positive-to-negative crossing. This package proves that the second factor
\[
f_2=T_2f_1
\]
also has exactly one positive-to-negative crossing.

The key result is a global logarithmic-decay bound:
\[
\boxed{
-\frac{d}{dt}\log[-f_1(t)]<77.2198396056
<\mu_2=103.5096693904\ldots,\qquad t>c_1,
}
\tag{1}
\]
where \(c_1\) is the unique zero of \(f_1\).

## 1. Exact single-factor crossing identity

For a general input \(f\), define
\[
T_2f(t)=a_2f(t)+(1-a_2)y_2(t),\qquad
y_2(t)=\lambda_2\int_0^t e^{-\lambda_2(t-s)}f(s)\,ds,
\]
with \(a_2=\lambda_2/\mu_2\). Then
\[
(T_2f)' +\lambda_2T_2f=\lambda_2f+a_2f'.
\]
At any zero \(t_*\) of \(T_2f_1\), put \(v=-f_1>0\) and
\[
\rho_1(t)=-\frac{d}{dt}\log v(t)=\frac{f_1'(t)}{-f_1(t)}.
\]
The zero-contact derivative is exactly
\[
\boxed{
f_2'(t_*)=\lambda_2 f_1(t_*)
\left(1-\frac{\rho_1(t_*)}{\mu_2}\right).
}
\tag{2}
\]
Thus the global bound (1) makes every zero of \(f_2\) a strict downward crossing.

## 2. Derivation of the global decay-rate bound

Write
\[
a_1=\frac{\lambda_1}{\ell_1},\qquad
w_1=1-\frac{\ell_1}{r_1},\qquad
y_1(t)=\lambda_1\int_0^t e^{-\lambda_1(t-s)}G(s)\,ds,
\]
\[
f_1(t)=a_1G(t)+(1-a_1)y_1(t).
\]
The exact ODE identity is
\[
f_1'+\lambda_1f_1=\lambda_1G+a_1G'.
\]
For \(t>c_1\), let \(u=-G>0\) and \(v=-f_1>0\). It follows that
\[
\boxed{
\rho_1(t)=\lambda_1+
\frac{a_1G'(t)-\lambda_1u(t)}{v(t)}
\le \lambda_1+\frac{a_1(G'(t))_+}{v(t)}.
}
\tag{3}
\]

The first-factor CDF certificate gives
\[
G(0.025)<-0.1458945177421,
\]
\[
G(0.03)-G(0.025)<-0.0123618584828.
\]
The first inequality, together with the first-factor theorem, implies \(c_1<0.025\). The second and the established \(G'=+,-,+\) pattern put the second zero of \(G'\) after \(0.025\). Hence \(G'<0\) on \((c_1,0.025)\), and (3) gives
\[
\rho_1(t)<\lambda_1,\qquad c_1<t<0.025.
\]

For \(0.025\le t\le0.08\), the derivative pattern implies that \(u=-G\) first increases and then decreases. Since
\[
u(0.025)>0.1458945,\qquad u(0.08)>0.09546645355,
\]
we have
\[
u(t)\ge u(0.08)>0.09546645355.
\]
Also \(y_1'(t)=\lambda_1(G-y_1)<0\) whenever \(y_1\ge0\), so
\[
y_1(t)\le y_1(0.025)<0.0353533378.
\]
Consequently
\[
v(t)=a_1u(t)-(1-a_1)y_1(t)
>v_*:=a_1u(0.08)-(1-a_1)y_1(0.025)
>0.01842954613710.
\]
Since \(G'=f_L-f_R\), with \(f_R\ge0\), and
\[
f_L(t)=w_1\ell_1e^{-\ell_1t}
\le f_L(0.025)<3.199258931288,
\]
equation (3) gives the outward-interval bound
\[
\boxed{
\rho_1(t)<77.219839605580,\qquad 0.025\le t\le0.08.
}
\tag{4}
\]

For \(t\ge0.08\), define
\[
I_1(t)=\int_0^t e^{\lambda_1s}G(s)\,ds.
\]
The first-factor moment certificate gives
\[
I_1(0.08)<-0.00447239017746634.
\]
Because \(G<0\) after \(c_1\), \(I_1(t)\le I_1(0.08)\) for all \(t\ge0.08\). Therefore
\[
-y_1(t)\ge\lambda_1D_0e^{-\lambda_1t},
\qquad D_0=0.00447239017746634,
\]
and
\[
v(t)\ge(1-a_1)\lambda_1D_0e^{-\lambda_1t}.
\]
Using \(G'_+\le f_L=w_1\ell_1e^{-\ell_1t}\) in (3),
\[
\rho_1(t)\le
\lambda_1+
\frac{a_1}{1-a_1}
\frac{w_1\ell_1}{\lambda_1D_0}
e^{-(\ell_1-\lambda_1)t}.
\]
The right-hand side decreases for \(t\ge0.08\), and the interval calculation gives
\[
\boxed{
\rho_1(t)<68.155258548317,\qquad t\ge0.08.
}
\tag{5}
\]

Combining the three intervals proves
\[
\boxed{
\sup_{t>c_1}\rho_1(t)<77.219839605580
<103.5096693904745<\mu_2.
}
\tag{6}
\]

The interval calculation is reproducible with \`verify_T2_decay_bound.py\`; its complete input and output are \`decay_bound_input.json\` and \`decay_bound_results.json\`.

## 3. Proof that T2 has exactly one crossing

Before \(c_1\), \(f_1\) is positive, and its exponential-memory average \(y_2\) is positive. Hence \(f_2>0\).

After \(c_1\), \(f_1<0\). At any zero of \(f_2\), equations (2) and (6) give
\[
f_2'(t_*)<0.
\]
Thus every zero is a strict downward crossing.

It remains to establish a negative late-time sign. The first-factor moment bound gives
\[
D=-\int_0^\infty e^{\lambda_1s}G(s)\,ds>0.
\]
The Chernoff bound \(S_R(t)\le M_R(90)e^{-90t}\), with \(90>\ell_1>\lambda_1\), gives
\[
G(t)\sim-w_1e^{-\ell_1t}.
\]
Since
\[
y_1(t)=\lambda_1e^{-\lambda_1t}I_1(t),
\qquad I_1(t)\longrightarrow-D,
\]
we obtain
\[
f_1(t)\sim-(1-a_1)\lambda_1D\,e^{-\lambda_1t}.
\]
Because \(\lambda_2>\lambda_1\),
\[
y_2(t)=\lambda_2e^{-\lambda_2t}
\int_0^t e^{\lambda_2s}f_1(s)\,ds
\sim
-\frac{\lambda_2}{\lambda_2-\lambda_1}
(1-a_1)\lambda_1D\,e^{-\lambda_1t}<0.
\]
Therefore \(f_2(t)<0\) for all sufficiently large \(t\).

The output starts positive, ends negative, and every zero is a strict downward crossing. Consequently
\[
\boxed{S^-(T_2T_1G)=1.}
\]

This completes the second-factor theorem for the specified three-layer Robin benchmark.

## 4. Independent numerical verification

The finite-mode convergence study gives
\[
t_2\simeq0.03198849.
\]
At the last resolution,
\[
f_1(t_2)\simeq-0.06251476,\qquad
f_1'(t_2)\simeq-0.96280696,
\]
and the computed output slope is approximately \(-1.1348\).

Independent Simpson quadrature reproduces the sequential ODE recurrence at the T2 zero and at the diagnostic minimum \(d_1\), with absolute differences below \(2.2\times10^{-13}\). These diagnostics are preserved in \`results.json\` and \`independent_check.json\`.

## 5. Reproduction and next stage

Run the first-factor certificate package to generate the conditional spectral intervals, then run:
\`./run_all.sh\`.

The next mathematical task is the third factor \(T_3\). The proof strategy is now clear: establish a global upper bound on the logarithmic decay rate of the current negative input and compare it with \(\mu_3\), rather than requiring the entire intermediate derivative to have a prescribed sign pattern.
