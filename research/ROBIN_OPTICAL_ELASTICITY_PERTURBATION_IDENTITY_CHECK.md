# Independent algebra check of the optical elasticity perturbation bound

## 1. Exact perturbation

Set
\[
h_1=h_0'+a,\quad h_2=h_0''+b,\quad h_3=h_0'''+c,
\]
where \(a=\ell''\), \(b=\ell'''\), \(c=\ell''''\), and
\[
h_0'=-2\beta t^{-3}+\frac12t^{-2},\quad
h_0''=6\beta t^{-4}-t^{-3},\quad
h_0'''=-24\beta t^{-5}+3t^{-4}.
\]
For
\[
\mathcal K=t h_2^2-t h_1h_3-h_1h_2,
\]
direct exact expansion gives
\[
\mathcal K_0=\beta t^{-6},
\]
and
\[
\begin{aligned}
\mathcal K-\mathcal K_0
={}&2t h_0''b+tb^2-th_0'c-th_0'''a-tac\\
&-h_0'b-ah_0''-ab.
\end{aligned}
\tag{1.1}
\]
This is exactly the perturbation identity used in the fourth-moment reduction.

## 2. Dimensionless form

Let
\[
r=\frac{\beta}{t},\qquad q_2=t^2|a|,\quad
q_3=t^3|b|,\quad q_4=t^4|c|.
\]
For the leading optical tail \(u\ge4\), \(r=u^2\ge16\). Substituting the signed dimensionless corrections before taking absolute values yields the coefficient structure
\[
\frac{\mathcal K-\mathcal K_0}{\mathcal K_0}
=
q_2\left(18-\frac2r-\frac{q_3+q_4}{r}\right)
+q_3\left(14-\frac{5}{2r}\right)
+q_4\left(2-\frac1{2r}\right)
+\frac{q_3^2}{r},
\]
when \(a,b,c\) are replaced by nonnegative dimensionless variables. For arbitrary signs, applying the triangle inequality term by term and using \(r^{-1}\le1/16\) gives
\[
\boxed{
\frac{|\mathcal K-\mathcal K_0|}{\mathcal K_0}
\le
30q_2+14q_3+2q_4+
\frac{q_2q_3+q_2q_4+q_3^2}{16}.
}
\tag{2.1}
\]
The coefficient 30 is a safe overestimate of the linear \(q_2\) coefficient after separating the two mixed terms. The coefficients 14 and 2 are the corresponding sharp simple upper bounds for the linear \(q_3,q_4\) terms.

## 3. Exact leading-path uniform margin

For \(d_\theta\in[7/22,1/2]\),
\[
\beta_\theta=d_\theta^2/4\in[49/1936,1/16].
\]
Since \(t=\beta_\theta/u^2\),
\[
\mathcal K_{\theta,0}=\frac{u^{12}}{\beta_\theta^5}
\ge4^{12}16^5=2^{44},
\]
and
\[
e_{\theta,0}'=\frac{4}{\beta_\theta(4-u^{-2})^2}\ge4
\qquad (u\ge4).
\]
These are exact uniform leading-path bounds. The full transfer correction still requires independent bounds on \(q_2,q_3,q_4\) from the \(\theta\)-dependent combined X+Z transfer factor.

## 4. Verification status

The algebra in (1.1) and the coefficient bound (2.1) were independently expanded and checked with SymPy exact rational arithmetic. This check does not establish the required transfer-factor bounds on \(q_2,q_3,q_4\), and therefore does not certify full Robin positivity on the optical tail.
