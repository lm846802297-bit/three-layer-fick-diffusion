# Robin renewal inequality: exact cross-curvature kernel identity

## 1. Objective

Let \(X_c,Z_c\) be independent nonnegative random variables with densities \(f_X,f_Z\), CDFs \(F_X,F_Z\), and let \(T_c=X_c+Z_c\). Define
\[
h_X(t)=\frac{f_X(t)}{F_X(t)},\qquad
h_T(t)=\frac{f_T(t)}{F_T(t)}.
\]
The target is
\[
\Delta(t):=h_X'(t)-h_T'(t)>0.
\]

The conditional delay variable \(Z_t\) has density
\[
p_t(z)=\frac{F_X(t-z)f_Z(z)}{F_T(t)},\qquad 0<z<t.
\]
For the Robin benchmark, the strict optical gaps imply
\[
f_X(0+)=F_X(0+)=f_Z(0+)=0
\]
with exponential endpoint suppression. In particular, all boundary terms below vanish even when logarithmic derivatives have polynomial endpoint singularities.

Set
\[
q_t(z)=h_X(t-z),\qquad
\ell_Z(z)=(\log f_Z(z))',
\]
\[
A(u)=-h_X'(u),\qquad
C(v)=-(\log f_Z(v))''.
\]

## 2. First exact identity: the renewal derivative is a covariance

The conditional expectation of \(q_t\) is
\[
\mathbb E_{\pi_t}q_t(Z_t)
=\frac1{F_T(t)}\int_0^t f_X(t-z)f_Z(z)\,dz
=h_T(t).
\tag{2.1}
\]
Integration by parts and the vanishing endpoint terms give
\[
\mathbb E_{\pi_t}\ell_Z(Z_t)
=\frac1{F_T(t)}\int_0^t F_X(t-z)f_Z'(z)\,dz
=h_T(t).
\tag{2.2}
\]
Likewise,
\[
\mathbb E_{\pi_t}[q_t(Z_t)\ell_Z(Z_t)]
=\frac1{F_T(t)}\int_0^t f_X(t-z)f_Z'(z)\,dz
=\frac{f_T'(t)}{F_T(t)}.
\tag{2.3}
\]
Since \(h_T'=f_T'/F_T-h_T^2\), equations (2.1)–(2.3) yield
\[
\boxed{
h_T'(t)=
\operatorname{Cov}_{\pi_t}\bigl(q_t(Z_t),\ell_Z(Z_t)\bigr).
}
\tag{2.4}
\]
Consequently,
\[
\boxed{
\Delta(t)=-A(t)-
\operatorname{Cov}_{\pi_t}(q_t(Z_t),\ell_Z(Z_t)).
}
\tag{2.5}
\]

This identity is exact for every \(t>0\); it does not assume log-concavity of \(f_Z\).

## 3. Hoeffding's covariance representation gives the cross-curvature kernel

Let \(P_t(z)=\int_0^z p_t(s)\,ds\), and define
\[
K_t^Z(z,w)=P_t(z\wedge w)\,[1-P_t(z\vee w)].
\]
For absolutely continuous \(g,r\), Hoeffding's identity gives
\[
\operatorname{Cov}_{\pi_t}(g(Z_t),r(Z_t))
=\int_0^t\!\!\int_0^t
g'(z)r'(w)K_t^Z(z,w)\,dz\,dw.
\tag{3.1}
\]
Here
\[
q_t'(z)=A(t-z),\qquad \ell_Z'(w)=-C(w).
\]
Substitution into (2.5) yields
\[
\boxed{
\Delta(t)=
\int_0^t\!\!\int_0^t
K_t^Z(z,w)A(t-z)C(w)\,dz\,dw-A(t).
}
\tag{3.2}
\]

Now let \(U_t=t-Z_t\), and denote its CDF by \(w_t\). Its covariance kernel is
\[
K_t(u,v)=w_t(u\wedge v)[1-w_t(u\vee v)].
\]
The reflection \(u=t-z,\ v=t-w\) preserves the covariance kernel:
\[
K_t^Z(z,w)=K_t(t-z,t-w).
\]
Thus (3.2) becomes the exact Robin cross-curvature identity
\[
\boxed{
\Delta(t)=
\int_0^t\!\!\int_0^t
K_t(u,v)A(u)C(t-v)\,du\,dv-A(t).
}
\tag{3.3}
\]

The variance term has disappeared into a mixed product of the \(X_c\) reverse-hazard curvature and the \(Z_c\) log-density curvature.

## 4. The absorption identity behind (3.3)

The conditional density of \(U_t\) is
\[
p_t^U(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)}=w_t'(u).
\]
Define its potential \(V_t(u)=-\log p_t^U(u)\). Direct differentiation gives
\[
\boxed{
V_t''(u)=A(u)+C(t-u).
}
\tag{4.1}
\]

For fixed \(u\), the covariance kernel is piecewise
\[
K_t(u,v)=
\begin{cases}
w_t(v)[1-w_t(u)],&v\le u,\\
w_t(u)[1-w_t(v)],&v\ge u.
\end{cases}
\]
Its derivative with respect to \(v\) is
\[
\partial_vK_t(u,v)=
\begin{cases}
p_t^U(v)[1-w_t(u)],&v<u,\\
-p_t^U(v)w_t(u),&v>u.
\end{cases}
\]
Using \(V_t''=-(\log p_t^U)''\), integration by parts gives
\[
\begin{aligned}
\int_0^t K_t(u,v)V_t''(v)\,dv
&=\int_0^t \partial_vK_t(u,v)(\log p_t^U)'(v)\,dv\\
&=[1-w_t(u)]\int_0^u (p_t^U)'(v)\,dv\\
&\quad-w_t(u)\int_u^t(p_t^U)'(v)\,dv\\
&=[1-w_t(u)]p_t^U(u)+w_t(u)p_t^U(u).
\end{aligned}
\]
The endpoint terms vanish because \(p_t^U(0+)=p_t^U(t-)=0\). Hence
\[
\boxed{
\int_0^t K_t(u,v)[A(v)+C(t-v)]\,dv=p_t^U(u).
}
\tag{4.2}
\]

Multiplying (4.2) by \(A(u)\) and integrating in \(u\) gives
\[
\mathbb E_{\pi_t}A(U_t)
=\iint K_t(u,v)A(u)[A(v)+C(t-v)]\,du\,dv.
\tag{4.3}
\]
On the other hand, the exact variance kernel identity gives
\[
\operatorname{Var}_{\pi_t}(h_X(U_t))
=\iint K_t(u,v)A(u)A(v)\,du\,dv.
\tag{4.4}
\]
Also,
\[
\int_0^t w_t(u)h_X''(u)\,du
=\mathbb E_{\pi_t}A(U_t)-A(t).
\tag{4.5}
\]
Subtracting (4.4) from (4.5), and using (4.3), reproduces (3.3).

Equations (4.2)–(4.4) are the desired exact absorption: the \(A\times A\) part of the total conditional curvature is exactly the conditional variance, leaving only the \(A\times C\) cross term.

## 5. Symmetric and pairwise-increment forms

Because \(K_t\) is symmetric, (3.3) can be symmetrized:
\[
\boxed{
\Delta(t)+A(t)=
\frac12\iint K_t(u,v)
\bigl[A(u)C(t-v)+A(v)C(t-u)\bigr]\,du\,dv.
}
\tag{5.1}
\]

There is also a two-independent-copies representation. Let \(Z_t,Z_t'\) be independent with density \(p_t\). The elementary identity
\[
-\operatorname{Cov}(Q,L)
=\frac12\mathbb E[(Q-Q')(L'-L)]
\]
gives
\[
\boxed{
\begin{aligned}
\Delta(t)+A(t)
=\frac12\mathbb E\big[&
(h_X(t-Z_t)-h_X(t-Z_t'))\\
&\times(\ell_Z(Z_t')-\ell_Z(Z_t))\big].
\end{aligned}
}
\tag{5.2}
\]
For \(0<t<z_*\), the existing \(Z_c\) curvature result gives \(C(v)>0\) throughout \(0<v<t\), while the DRHR property gives \(A(u)\ge0\). The pairwise integrand in (5.2) is then nonnegative, and is strictly positive away from the diagonal. Thus
\[
\Delta(t)+A(t)>0,\qquad 0<t<z_*.
\tag{5.3}
\]
This is a useful sign statement, while the desired stronger inequality remains \(\Delta(t)>0\).

## 6. Short-time consistency check

The established optical saddle is
\[
\frac{U_t}{t}\longrightarrow\frac7{11},
\qquad
\frac{Z_t}{t}\longrightarrow\frac4{11},
\]
and
\[
\operatorname{Var}(Z_t)\sim\frac{224}{121}t^3.
\]
At the saddle,
\[
q_t'(Z_t)=A(t-Z_t)\sim\frac{11}{56}t^{-3},
\]
\[
\ell_Z'(Z_t)=-C(Z_t)\sim-\frac{11}{32}t^{-3}.
\]
The leading covariance term is therefore
\[
\operatorname{Cov}(q_t,\ell_Z)
\sim
-\frac{11}{56}\frac{11}{32}\frac{224}{121}t^{-3}
=-\frac18t^{-3}.
\]
Since
\[
A(t)\sim\frac{49}{968}t^{-3},
\]
equation (2.5) gives
\[
\boxed{
\Delta(t)\sim
\left(\frac18-\frac{49}{968}\right)t^{-3}
=\frac9{121}t^{-3}.
}
\tag{6.1}
\]
This independently reproduces the previously obtained short-time positive coefficient, now directly from the cross-covariance representation.

## 7. Literature and exact relation to existing methods

The general covariance representation (3.1) is Hoeffding's identity. A useful modern treatment is:

- M. Ernst, G. Reinert and Y. Swan, “First-order covariance inequalities via Stein’s method,” *Bernoulli* **26** (2020), 2051–2081, DOI: [10.3150/19-BEJ1182](https://doi.org/10.3150/19-BEJ1182).

That paper develops general covariance representations and weighted covariance inequalities, including Brascamp–Lieb and weighted Poincaré inequalities as consequences. The model-specific specialization (2.4)–(4.4), which identifies the two derivatives as \(A(u)\) and \(C(t-v)\) and cancels the \(A\times A\) variance contribution exactly, is the present Robin reduction.

## 8. The remaining sign problem

The original target is now exactly
\[
\boxed{
\iint_{[0,t]^2}K_t(u,v)A(u)C(t-v)\,du\,dv>A(t).
}
\tag{8.1}
\]
No arbitrary curvature thresholds occur in (8.1).

For \(0<t<z_*\), both curvature factors are nonnegative, so the double integral has a positive integrand. The unresolved part is to show that its magnitude exceeds the endpoint curvature \(A(t)\). For \(t\ge z_*\), \(C\) changes sign and the same identity remains valid, but the proof must use the signed spectral cancellation in \(C\).

The next analytic step is to insert the Robin spectral-product representations of \(A\) and \(C\) into (8.1), preserve the paired spectral structure, and search for a factorization or a positive comparison kernel. The exact identity itself is complete; the inequality (8.1) is not yet claimed.
