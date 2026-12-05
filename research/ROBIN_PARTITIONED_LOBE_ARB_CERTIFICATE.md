# Full Arb certification of the N=8 partitioned-lobe lower bound

## Result

For the fixed three-layer Robin benchmark, the partitioned lobe lower bound is strictly positive on the complete curved bridge
\[
0\leq\theta\leq1,\qquad t_0\leq t\leq t_e(\theta),\qquad t_0=0.01103.
\]
The full continuous interval cover used 100-bit Arb arithmetic and accepted **11,052 terminal interval boxes**, with **zero unresolved boxes**. The smallest lower endpoint recorded over all terminal boxes is
\[
\boxed{\inf \mathcal P(\theta,t)>0.0137679951544502632.}
\]
Consequently, the complete infinite Robin spectral integral satisfies
\[
\boxed{J_\theta''(t)>0}
\]
on this bridge for every \(\theta\in[0,1]\).

## Certified lower bound

Use the exact partitioned-lobe inequality and the elasticity root bound. Define
\[
\rho_3=a_0<a_1<\cdots<a_8=\sigma_3,
\qquad a_i=\rho_3+\frac{i}{8}(\sigma_3-\rho_3),
\]
and choose the full first-band cutoff \(b_*=\sigma_2\). With
\[
\delta=t-x_0\geq d_{11}t,
\qquad d_{11}=1-r_{11},
\]
where
\[
\frac{(r_{11}^{-29/10}-1)(11/5)^2}
{(r_{11}^{-11/5}-1)^2}=11,
\]
the certified lower bound is
\[
\boxed{
\begin{aligned}
\mathcal P(\theta,t)={}&
\sum_{i=0}^{7}
\frac{Q_{a_i,\theta}(t)}{a_i t}
\left(1-e^{-(a_{i+1}-a_i)t}\right)\\
&-\frac{[-Q_{\rho_2,\theta}(t)]_+}
{\rho_2d_{11}t}
\left(1-e^{-(\sigma_2-\rho_2)d_{11}t}\right).
\end{aligned}
}
\]
The exact lobe monotonicity lemma gives \(J_\theta''(t)\geq\mathcal P(\theta,t)\). The higher spectral tail is nonnegative because \(Q_{\rho_3,\theta}>0\) and the exponential-tilt one-crossing theorem propagates this sign to every rate \(u\geq\rho_3\).

## Spectral edge enclosures

The required roots were enclosed by outward Arb endpoint sign checks and their Sturm phase indices were verified:

| Root | Outward bracket |
|---|---:|
| \(k_{R2}\) | [10.17397018820454088, 10.17397018820454089] |
| \(k_{R3}\) | [16.1923272064458408427, 16.1923272064458408429] |
| \(k_{L2}\) | [13.2572484102734604167, 13.2572484102734604170] |
| \(k_{L3}\) | [25.7675146610676651429, 25.7675146610676651434] |

Using the already certified interval for \(c\), these give
\[
\begin{aligned}
\rho_2&\in 87.708546325829908\ldots,\\
\sigma_2&\in 159.9535123470533606\ldots,\\
\rho_3&\in 246.3903372959613352\ldots,\\
\sigma_3&\in 648.1636887436922372\ldots.
\end{aligned}
\]
The complete spectrum and its residues were not recomputed. Only the three additional edge roots needed for \(\sigma_2,\rho_3,\sigma_3\) were re-enclosed; \(k_{R2}\) and \(c\) were reused.

The elasticity root was enclosed by
\[
r_{11}\in[0.8004954257708927536,\,0.8004954257708927538],
\]
so
\[
d_{11}\in[0.1995045742291072462,\,0.1995045742291072464].
\]
The previously certified bounds \(2.9\leq e_\theta(s)\leq3.2\) and \(\lambda_\theta(t_0)<10.8227109726895<11\) provide the required crossing-distance estimate throughout the bridge.

## Continuous parameter cover

The cover uses the eleven already certified first-edge root boxes at
\(\theta=0,0.1,\ldots,1\), together with the proved monotonicity
\(t_e'(\theta)>0\). For each slab \([i/10,(i+1)/10]\), the computation covers
\[
t_0\leq t\leq t_e((i+1)/10)+2\times10^{-10}.
\]
These rectangles cover the entire curved bridge. Their slight upper over-cover remains within \(t<0.025\), where the single-crossing and elasticity lemmas hold.

Every terminal box passed both checks:

1. all nine edge values \(Q_{a_i,\theta}(t)\) are strictly positive;
2. the outward Arb lower endpoint of \(\mathcal P(\theta,t)\) is strictly positive.

Native run summary:

```text
COVER theta [0,1] t>=0.01103 and t<=t_e(theta) by monotone endpoint slabs N=8 tiles 10
RESULT accepted 11052 unresolved 0 min_terminal_lower 0.013767995154450263228795847681 max_depth 15 seconds 106.139
ENV Linux-6.18.64-x86_64-with-glibc2.41 Python 3.13.5 python-flint 0.9.0 bits 100 cpu_count 5
```

## Quadrature and independent checks

The production Gaussian trapezoid uses step \(1/24\), cutoff 8, and a symmetric Arb moment error radius \(2\times10^{-7}\). The analytic alias and Gaussian-tail bounds are
\[
1.76159073255410935049\times10^{-7},\qquad
1.29134077055465992438\times10^{-13},
\]
whose sum is below the asserted radius. On the complex Gaussian strip, the exact transfer defect satisfies
\[
\left|\frac{a t}{p^2+(c+a)t}\right|<1.938931<2,
\]
uniformly over all rates used in the partition; this is included in the production integrand envelope.

A separate 1/32 Gaussian grid with a \(3\times10^{-13}\) moment radius reproduced the point values. At \((\theta,t)=(1,0.01103)\),
\[
\mathcal P=994.693664\ldots>0,
\]
while the independent \(N=800\) finite-mode two-band diagnostic gives \(B_2+B_3=1765.339262\ldots\), above the analytic lower bound.

## Reproducibility artifacts

- `robin_partitioned_lobe_arb.py`: transfer moments, spectral root enclosures, Sturm phase checks, elasticity root and strip multiplier bound.
- `robin_partitioned_lobe_cover.py`: N=8 lower-bound evaluation and adaptive continuous Arb cover.
- `robin_partitioned_lobe_arb_input.json`: exact input intervals, parameters and acceptance criteria.
- `robin_partitioned_lobe_arb_output.txt`: native full-cover output.
- `robin_partitioned_lobe_arb_step32_crosscheck.txt`: independent finer-grid point checks.

The first-edge auxiliary theorem and its 311,946-box certification are reused unchanged. This run performs no new first-edge continuation, no full-spectrum root scan, and no residue recomputation.