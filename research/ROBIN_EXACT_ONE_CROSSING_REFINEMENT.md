# Exact one-crossing theorem for the equal-resistance benchmark

## Statement

For
[
kappa=4,qquad
(w_1,w_2,w_3)=left(rac{25}{66},rac4{33},rac12ight),
qquad
(D_1,D_2,D_3)=left(25,rac14,1ight),
]
with a source at (x_0=1/2), the physical cumulative-capture difference
[
Delta_{m cap}(t)=A_L(t)-A_R(t)
]
has exactly one positive-time zero, and that zero is simple. Its certified bracket is
[
oxed{0.06411105444155<t_{m cross}<0.06411105444156.}
]

The current strict-log-concavity certificate gives
[
(log r)''<0quad(0<t<t_star),qquad
r(0+)=r(t_star)=0,qquad r(t)<0quad(t>t_star),
]
where (r=G_R'/G_L') and
[
0.10462124<t_star<0.10462125.
]
Consequently, (r) has a unique strict maximum at some (t_min(0,t_star)), with (r'>0) before (t_m) and (r'<0) after it on the positive domain.

## Equal-resistance normalization

The two total branch resistances, including the Robin wall resistance, are
[
mathcal Q_L=rac1kappa+rac{w_1}{D_1}+rac{w_2}{D_2}
=rac14+rac1{66}+rac{32}{66}=rac34,
]
[
mathcal Q_R=rac1kappa+rac{w_3}{D_3}
=rac14+rac12=rac34.
]
The zero-frequency Green resolvent therefore gives
[
A_L(infty)=rac{mathcal Q_R}{mathcal Q_L+mathcal Q_R}
=rac12,qquad
A_R(infty)=rac{mathcal Q_L}{mathcal Q_L+mathcal Q_R}
=rac12.
]
Thus (gamma=A_L(infty)/A_R(infty)=1) and (Delta_{m cap}(infty)=0).

## Weighted-average argument

Set
[
S(t)=rac{G_R(t)}{G_L(t)},qquad t>0.
]
Since (G_L'>0), (G_L(0)=G_R(0)=0), and (G_R'=rG_L'),
[
S(t)=rac{int_0^t r(u)G_L'(u),du}
{int_0^t G_L'(u),du},
qquad
S'(t)=rac{G_L'(t)}{G_L(t)}[r(t)-S(t)].
]
In particular, (S(0+)=0), while (S(infty)=1) because (G_L,G_R	o1).

Define
[
B(t)=G_L(t)[r(t)-S(t)]=G_L(t)r(t)-G_R(t).
]
Then
[
B'(t)=G_L(t)r'(t).
]
The strict log-concavity and zero endpoint limits of (r) imply that (r) strictly increases up to (t_m), then strictly decreases to zero at (t_star). Hence (B(0+)=0), (B) strictly increases on ((0,t_m)), and strictly decreases on ((t_m,t_star)). Moreover,
[
B(t_star)=-G_L(t_star)S(t_star)<0.
]
It follows that (B) has exactly one zero (t_Sin(t_m,t_star)). For (tge t_star), (r(t)<0<S(t)), so (S'(t)<0) there as well. Therefore (S) strictly increases up to (t_S) and strictly decreases thereafter.

Since (S(0+)=0), (S(infty)=1), and (S) decreases strictly to (1) after its unique maximum, (S) crosses the level (1) exactly once, upward. At that crossing the derivative is strictly positive.

## Transfer to the physical capture difference

The first-mode identity becomes
[
J(t)=(partial_t+lambda_1)Delta_{m cap}(t)
=rac{lambda_1}{2},[G_L(t)-G_R(t)]
=rac{lambda_1}{2}G_L(t)[1-S(t)].
]
Thus (J) is positive before the unique upward crossing of (S=1), and negative after it. For
[
Y(t)=e^{lambda_1t}Delta_{m cap}(t),
]
we have (Y'=e^{lambda_1t}J), so (Y) first strictly increases and then strictly decreases.

Let (phi_n) be the real (L^2(0,1))-normalized eigenfunctions of the Robin operator. The spectral expansion is
[
Delta_{m cap}(t)=-sum_{nge1}c_ne^{-lambda_nt},
qquad
c_n=rac{kappa}{lambda_n}phi_n(1/2)
[phi_n(0)-phi_n(1)],
]
because (Delta_{m cap}(infty)=0). The archived interval certificate gives
[
0.08360<c_1<0.08361.
]
Consequently,
[
lim_{t	oinfty}Y(t)=-c_1<0.
]
Since (Y(0)=0), its single-maximum shape and negative limit imply exactly one positive-time zero. The zero lies on the strictly decreasing branch, so it is simple.

## Archived numerical certificate and provenance

The crossing bracket is independently certified by the 112-mode interval spectral expansion. At its left endpoint the certified value of (Delta_{m cap}) is positive; at its right endpoint it is negative. The omitted spectral tail is bounded using the archived trace estimate and Gaussian eigenvalue lower bound. The source uses Sturm-indexed eigenvalue brackets and interval arithmetic.

- Source: `research/certify_benchmark_comparison.py`
- Mode support: `research/manuscript_modes.py`
- Interval helper: `research/certify_theta_one_edge.py`
- Native output: `research/certify_benchmark_comparison_output.txt`
- Provenance: `research/certify_benchmark_comparison_provenance.json`

The original source snapshot is commit `23d65c0b3d142b371def40cef8e91dfe044e2baa` on `manuscript/completion`. The numerical certificate and its output are reused unchanged; no modal roots, residues, or interval panels are recomputed for the current manuscript.
