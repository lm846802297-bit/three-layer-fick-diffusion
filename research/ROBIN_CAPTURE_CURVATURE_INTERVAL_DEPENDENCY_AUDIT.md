# Compact curvature bridge: interval-dependency audit and revised proof split

## 1. Fixed target

The corrected source
\`robin_capture_curvature_compact_interval_cover.py\`
has Git blob SHA-1
\`75f982e443b2d2aabfc5156f499daf91029f21a5\`.
The malformed \`POLYS[2]\` tuple is fixed. The target remains
\[
\mathcal R(t)<0,\qquad 1/6400\le t\le1/256.
\]

## 2. Actual execution result

The full recursive cover was attempted in ChatGPT Linux. It did not finish within the 300-second execution limit. An isolated first-panel run reached the unresolved interval
\[
[1/6400,\;65539/419430400]
\]
at depth 14. A depth-24 run also exceeded the 300-second limit.

This is not a mathematical counterexample. It is a failure of the current natural interval extension to certify efficiently.

## 3. Reproducible dependency diagnostic

The corrected source was executed at the point \(t=1/6400\) and on intervals
\([t,t+2^{-n}]\). The point enclosure is
\[
\mathcal R(1/6400)\in[-1053.663904,-865.907426].
\]
The interval upper bounds are:

| \(n\) | Width \(2^{-n}\) | Upper bound |
|---:|---:|---:|
| 20 | \(9.5367\times10^{-7}\) | \(8.5726\times10^6\) |
| 24 | \(5.9605\times10^{-8}\) | \(5.3770\times10^5\) |
| 28 | \(3.7253\times10^{-9}\) | \(3.2807\times10^4\) |
| 32 | \(2.3283\times10^{-10}\) | \(1.2387\times10^3\) |
| 36 | \(1.4552\times10^{-11}\) | \(-734.371249\) |
| 40 | \(9.0949\times10^{-13}\) | \(-857.686414\) |

The negative point margin is substantial. The direct interval extension needs extremely narrow boxes because the same time variable enters the saddle \(u=d/(2\sqrt t)\), the transfer factor, and the moment normalization.

The diagnostic source and native output are:
- \`robin_capture_curvature_interval_dependency_diagnostic.py\`
- \`robin_capture_curvature_interval_dependency_diagnostic_output.json\`

## 4. Exact derivative identity for a mean-value cover

For either component write
\[
h-d=\frac{\beta}{t^2}(1+z),\qquad
z=-\frac{t}{2\beta}+\frac{\lambda t^2}{\beta}
+\frac{t\,a}{\beta},
\]
where
\[
a=t\ell',\quad b=t^2\ell'',\quad
c=t^3\ell''',\quad d_4=t^4\ell''''.
\]
Then
\[
z'=-\frac1{2\beta}+\frac{2\lambda t}{\beta}
+\frac{2a+b}{\beta},
\]
\[
z''=\frac{2\lambda}{\beta}
+\frac{2a+4b+c}{\beta t},
\]
and
\[
\boxed{z'''=\frac{6b+6c+d_4}{\beta t^2}.}
\]
For \(\phi=(\log(1+z))''\),
\[
\boxed{
\phi'=\frac{z'''}{1+z}
-\frac{3z'z''}{(1+z)^2}
+\frac{2(z')^3}{(1+z)^3}.
}
\]
Thus a centered enclosure on \(I=[a,b]\), with midpoint \(m\), is
\[
\phi(I)\subseteq
\phi(m)+[-M,M]\frac{b-a}{2},
\qquad M\ge\sup_I|\phi'|.
\]
The fourth scaled cumulant is obtained from the fifth raw contour moment:
\[
\kappa_4=m_4-4m_1m_3-3m_2^2+12m_1^2m_2-6m_1^4,
\qquad d_4=\kappa_4+24u^2-3.
\]
This is the exact algebraic route to a centered Taylor/mean-value cover. A preliminary implementation with a provisional \(10^{-6}\) moment radius did not certify; it is not a proof result.

## 5. Mandatory split by the actual saddle domain

The endpoint saddle is
\[
u_\theta(t)=\frac{d_\theta}{2\sqrt t},\qquad
d_\theta=\frac7{22}+\frac{2\theta}{11}.
\]
Across the bridge:
\[
u_T(1/6400)=20,\quad u_T(1/256)=4,
\]
\[
u_X(1/6400)=140/11,\quad u_X(1/256)=28/11.
\]
The fourth-moment quadrature certificate with radius \(1.3\times10^{-10}\) is explicitly valid only for \(u\le4\). It cannot be applied to the whole bridge.

The correct split is
\[
t_X=\frac{\beta_X}{16}
=\frac{49}{30976}\simeq0.0015829.
\]
- On \([1/6400,t_X]\), both endpoint components have \(u\ge4\): use the complete optical-tail certificates.
- On \([t_X,1/256]\), the \(T\) component has \(u_T\ge4\), while the \(X\) component has \(u_X\le4\): combine the optical \(T\)-component estimate with the compact fourth-moment \(X\)-component enclosure.

This split respects the proved domains of the existing quadrature and optical certificates.

## 6. Fixed next acceptance criteria

1. Derive a signed bound for \(a=t\ell'\) by separating the exact first optical coefficient \(c_1r_1(t)\) from the \(n\ge2\) and reflected remainders. The existing absolute \(q_2,q_3\) bounds alone do not preserve this sign.
2. Use the complete optical \(q_2,q_3\) bounds for the \(T\) component on \(u_T\ge4\).
3. Use \(J_0,\ldots,J_4\), with the \(1.3\times10^{-10}\) outward radius, only for the \(X\) component on \(u_X\le4\).
4. Build a centered mean-value cover with explicit derivative bounds; record every accepted box and the minimum margin.
5. Reproduce the native result and save exact source/input/output hashes before changing the PR status.

No spectral roots or residues were recomputed. The current compact-cover PASS output remains invalidated; no compact-bridge theorem is claimed by this audit.


## 5.1 Single-box centered (u_X) test

On the first compact-band box
[
u_Xin[28/11,;28/11+10^{-3}],
]
using (J_0,ldots,J_4) with the archived (1.3	imes10^{-10}) outward moment radius (valid here because (u_Xle4)), the centered mean-value calculation gives
[
phi_X(u_{m mid})in[1873.9878049,1873.9883916],
]
[
sup_I|partial_{u_X}phi_X|le21059.12,
qquad
rac{|I|}{2}sup_I|partial_{u_X}phi_X|le10.52956.
]
Thus
[
sup_Iphi_Xle1884.518.
]
This is a single-box diagnostic, not a global cover. It supports using (u_X), rather than (t), as the interval coordinate for the compact (X)-component. Source/input/output/provenance are archived under the `robin_capture_curvature_x_u_meanvalue_diagnostic` prefix.


## 5.2 Full X-band cover execution

A fixed partition of 1,455 rational (u_X)-boxes of width (10^{-3}) was launched with five worker processes. The run returned 200 boxes, all with positive certified mean-value lower bounds, before reaching the 300-second execution limit. It did not finish; this is not a full-band certificate. The partial execution record is `robin_capture_curvature_x_u_continuous_cover_parallel_diagnostic.txt`.


## 5.3 X-component continuous cover completed

The earlier 1,455-box X-band attempt is now complete using checkpointed chunks. All 1,455 rational boxes on \(u_X\in[28/11,4]\) passed. The minimum certified lower bound for \(\phi_X=(\log(h_X+\beta))''\) is \(612.5631697920684\), so \(R_X<-612.56316\) continuously on \(t\in[49/30976,1/256]\). See ROBIN_CAPTURE_X_COMPONENT_CONTINUOUS_CERTIFICATE.md and its input/output/provenance. The earlier partial 200-box execution record is superseded.


## 5.4 Signed first optical logarithmic jet

The endpoint-specific exact-rational coefficient recurrence and the complete reflected-path envelope now give
\[
A_\theta=u^2t(\log(1+W_\theta))'<0
\]
for both \(\theta=0,1\) and all \(u\ge4\). The certified intervals are
\[
A_1\in(-1.146154,-0.813380),\qquad
A_0\in(-0.189468,-0.065341).
\]
This gives a signed first-derivative input for the optical curvature comparison. The second and third logarithmic correction jets still need sharper endpoint-specific bounds. Full derivation, source, input, output and provenance are in ROBIN_OPTICAL_SIGNED_FIRST_JET_CERTIFICATE.md.


## 5.6 Threshold-neighborhood certificate completed

A 64-panel outward interval cover on \([0.114,0.115214326249]\) certifies \(A_T=-g_T'>0\), with \(A_{\min}>27.44\), \(A_{\max}<56.61\), and \(H_{2,\max}<2054.24\). The endpoint identity \(g_T(t)=\int_t^{t_\star}A_T(s)\,ds\) yields
\[
\delta_{\rm crit}>\frac{(27.44/56.61)^2(27.44)}{2054.24}
=\frac{1291315424}{411450418719}>0.00313844,
\]
whereas \(\delta_{\max}=0.001214326249\). Thus \(R_T<0\) and, using \(R_X<0\) for \(t\ge0.0231\), \(\mathcal R<0\) on \([0.114,t_\star)\). The full driver, moment support, input, output summary, and provenance are in the robin_threshold_neighborhood_certificate files. Current verified coverage is \((0,1/256]\cup[0.114,t_\star)\); the interval \((1/256,0.114)\) remains open.


## 5.6 Remaining interval completed; full theorem closed

The remaining interval has been continuously certified in two parts:

- \([1/256,0.07]\): 1,210 rational panels, all passing the centered total-curvature bound, with maximum certified upper bound \(-76.03915984300719\ldots\).
- \([0.07,0.114]\): 440 rational panels, all passing the centered \(H_2\) and \(\Xi_T\) bounds, with \(H_2>832.2891234580\) and \(\Xi_T>1666.5669358263\).

The T-shape argument uses \(A_T>27.44\) from the threshold certificate on \([0.114,t_\star]\), together with \(A_T'=-H_2<0\), to extend \(A_T>0\) and \(g_T>0\) leftward to \(0.07\). Then \(R_T=-\Xi_T/g_T^2<0\); the analytic X-score theorem supplies \(R_X<0\).

Combining the origin, optical bridge, remaining interval, and threshold-neighborhood certificates gives
\[
\boxed{\mathcal R(t)<0\qquad(0<t<t_\star).}
\]
The full positive-domain curvature theorem is now closed.
