# Conditional Green factor: a positive-interior sufficient theorem

## 1. Fixed conditional law

Fix \(t>0\) and \(\theta>0\). Let
\[
p_{t,\theta}(u)=\frac{f_X(u)f_{Z_\theta}(t-u)}{f_\theta(t)},
\qquad 0<u<t,
\]
and write
\[
R(u)=q_{Z_\theta}(t-u),\qquad
\mu=q_\theta(t)=\mathbb E_{\pi^0_{t,\theta}}R(U).
\]
The conditional Green factor is
\[
H_{t,\theta}(u)=\int_u^t p_{t,\theta}(v)[R(v)-\mu]\,dv.
\]
The exact derivative identity is
\[
\boxed{H_{t,\theta}'(u)=p_{t,\theta}(u)[\mu-R(u)].}
\tag{1.1}
\]
The Robin optical endpoint gives \(H(0)=H(t)=0\) and
\(R(t-)=q_{Z_\theta}(0+)=+\infty\).

## 2. U-shaped score theorem

Assume that \(C_\theta(s)=-(\log f_{Z_\theta}(s))''\) has exactly one zero \(z_\theta\), with
\[
C_\theta(s)<0\quad(s>z_\theta),\qquad
C_\theta(s)>0\quad(0<s<z_\theta).
\]
Then
\[
R'(u)=C_\theta(t-u)
\]
is negative for \(u<t-z_\theta\) and positive for \(u>t-z_\theta\). Thus \(R\) has a unique strict minimum at
\[
u_*=t-z_\theta
\]
when \(0<z_\theta<t\). The same argument, with the minimum at the left endpoint, covers \(t\le z_\theta\).

### Theorem (positive Green factor from the left-endpoint score gap)

Suppose
\[
\boxed{q_{Z_\theta}(t)<q_\theta(t).}
\tag{2.1}
\]
Then
\[
\boxed{H_{t,\theta}(u)>0\qquad(0<u<t).}
\tag{2.2}
\]

**Proof.** By (2.1), \(R(0+)<\mu\). Since \(R\) first decreases and then strictly increases, its unique minimum is also below \(\mu\). Since \(R(t-)=+\infty\), there is exactly one \(u_+\in(0,t)\) such that \(R(u_+)=\mu\). Hence (1.1) gives
\[
H'(u)>0\quad(0<u<u_+),\qquad
H'(u)<0\quad(u_+<u<t).
\]
Starting from \(H(0)=0\), \(H\) strictly increases up to \(u_+\), then strictly decreases to \(H(t)=0\). It is therefore strictly positive in the open interval. \(\square\)

This is stronger than a one-zero theorem for \(H\): under the endpoint score gap, \(H\) has no interior zero.

## 3. A base-score sufficient condition

On \(0<t\le t_c\), the already established base score is strictly decreasing:
\[
q_X'(u)<0,\qquad 0<u<t.
\]
The conditional score identity also gives
\[
q_\theta(t)=\mathbb E_{\pi^0_{t,\theta}}q_X(U).
\]
Consequently,
\[
q_\theta(t)>q_X(t).
\]
Therefore the simpler, base-density-only inequality
\[
\boxed{q_X(t)>q_{Z_\theta}(t)}
\tag{3.1}
\]
implies (2.1), and hence \(H_{t,\theta}>0\) throughout \((0,t)\).

This isolates a particularly economical route: establish the endpoint score ordering \(q_X(t)>q_{Z_\theta}(t)\) uniformly in \(\theta\) on the interval of interest.

## 4. Consequence for the conditional Stein integral

The already established \(D\)-factor theorem gives one negative-to-positive zero \(u_D\) for \(0<t\le t_c\). If (3.1) and the one-minimum property of \(q_{Z_\theta}\) hold, then \(H>0\) everywhere. Thus
\[
q_\theta''(t)=\int_0^tH_{t,\theta}(u)D_{t,\theta}(u)\,du
\]
reduces to a single signed-area comparison at \(u_D\):
\[
\boxed{
q_\theta''(t)>0
\iff
\int_{u_D}^tH_{t,\theta}(u)D_{t,\theta}(u)\,du
>
\int_0^{u_D}H_{t,\theta}(u)|D_{t,\theta}(u)|\,du.
}
\tag{4.1}
\]
There is no longer a second Green-zero location to determine.

## 5. What is proved and what remains

Established exactly:
- the derivative identity (1.1);
- the U-shape of \(R\) conditional on the one-zero curvature property of \(C_\theta\);
- the positive-interior theorem (2.2) conditional on the endpoint score gap (2.1);
- the reduction (3.1), using the already established strict decrease of \(q_X\) on \((0,t_c)\).

Still requiring proof:
1. \(C_\theta\) has exactly one zero for the full interpolation family;
2. \(q_X(t)>q_{Z_\theta}(t)\) uniformly for \(0<t\le t_c\);
3. the one signed-area inequality (4.1).

The archived \(\theta=1\) Green-cut theorem uses the different density proportional to \(F_X(u)f_Z(t-u)\). It is not used as a proof of (2.2), whose conditional law is proportional to \(f_X(u)f_{Z_\theta}(t-u)\).

No numerical scan or new spectrum computation is claimed in this note.
