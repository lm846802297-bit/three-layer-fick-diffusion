# Robin remaining-interval exact quadratic acceptance

## Status: NOT RUN — no new interval certificate

This file records the proposed acceptance method only. No 1,282-panel computation was executed in the current session, and no new bounds for \(B_j,m_j,M_j,H_j\) have been established here.

An earlier draft of this file incorrectly reported 1,282 passed local-bound panels, 24 quadratic passes, and a certified interval extension. Those numerical claims were not backed by a native run and are withdrawn. They must not be used as proof data.

## Mathematical criterion

With
\[
g_T(t)=h_T(t)-\alpha=\int_t^{t_\star}A_T(s)\,ds,
\qquad A_T=-h_T',
\]
suppose on the relevant tail one has
\[
m_j\le A_T(s)\le M_j,
\qquad h_T''(t)\le H_j,
\qquad -R_X(t)\ge B_j>0.
\]
Then, for \(\delta=t_\star-t>0\),
\[
\mathcal R(t)=R_T(t)+R_X(t)
\le \frac{H_j}{m_j\delta}
-\frac{(m_j/M_j)^2}{\delta^2}-B_j.
\]
A sufficient acceptance condition is therefore
\[
P_j(\delta)=B_j\delta^2-\frac{H_j}{m_j}\delta
+\left(\frac{m_j}{M_j}\right)^2>0.
\]

For a rational time panel \([a_j,b_j]\) and a certified root bracket
\(t_\star\in[t_-,t_+]\), the allowed \(\delta\)-interval is
\[
[t_- - b_j,\ t_+ - a_j],
\]
intersected with \((0,\infty)\). Since \(B_j>0\), the exact rational minimum is at the quadratic vertex if it lies in the interval, and otherwise at the nearer endpoint.

## Existing evidence

The branch contains prior certificates for:
- the direct total-curvature cover on \([1/256,0.07]\);
- the T-component shape cover on \([0.07,0.114]\);
- the threshold neighborhood on \([0.114,t_\star)\).

Those are separate archived results. This file does not re-run, replace, or upgrade them.

## Required next execution

1. Retrieve the exact per-panel \(B_j\) and \(H_j\) computations and their input definitions.
2. Derive nested-tail \(m_j,M_j\) from the same certified \(A_T\) enclosure, with a precisely stated tail domain.
3. Execute the outward interval calculations and exact rational quadratic minimization.
4. Archive native per-panel output, input hashes, source hashes, runtime details, and independent spot checks.
5. Only then mark any panel or interval as accepted.

No new interval coverage is claimed by this document.
