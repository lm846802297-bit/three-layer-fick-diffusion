# Right-wall CDF transfer correction — 2026-12-05

## Finding

The continuation-branch CDF support used the last term
\[
-\log(1-v e_3)
\]
in \`levy_log\`. The exact right-wall transfer requires
\[
-\log(1+v e_3).
\]
The old sign leaves an extraneous factor \((1+v e_3)/(1-v e_3)\) in the \(\theta=1\) CDF transfer.

## Derivation

Let \(q>0\), \(h=1/q\), and write the left-half state at the midpoint as \((Y_L,P_L)\). The right-half Robin solution gives \((Y_R,P_R)\). The right-wall resolvent is
\[
B_R(q^2)=\frac{8Y_L(q^2)}{W(q^2)},\qquad
W=P_LY_R+Y_LP_R.
\]
With the first-mode multiplier, the normalized CDF transfer is
\[
U_T(q)=\frac34\frac{q^2+\lambda_1}{q^2+L_1}
q e^{q/2}\frac{Y_L(q^2)}{W(q^2)}.
\]

For the second layer, set
\[
v_2=\frac{x-9/11}{1-(9/11)x}e_2,\qquad
v=\frac{1-4h}{1+4h}.
\]
The exact Wronskian denominator is proportional to
\[
1+\frac{v_2}{3}-\left(\frac13+v_2\right)ve_3.
\]
Because the right-wall numerator is \(Y_L\), the transfer contains no additional \(1+ve_3\) numerator. The current base CDF factor contains \(1+ve_3\), so the convolution multiplier must cancel it with \(1/(1+ve_3)\). This gives the corrected logarithmic term \(-\log(1+ve_3)\).

## Independent validation

The patched interval transfer factor was checked against the direct hyperbolic transfer resolvent at four points. All four direct values lie inside the outward interval boxes; see \`robin_cdf_transfer_resolvent_check_output.json\`.

The correction also moves the \(\theta=1\) reverse-hazard threshold to the PR #2 value \(t_\star\simeq0.10462124427262665\). The former PR #3 bracket near \(0.115214316\) is no longer a zero of the exact right-wall transfer.

## Acceptance boundary

This patch validates the CDF transfer factor at the four stated points. The previous curvature panel outputs were generated from the old transfer and are superseded. The affected continuous interval covers, threshold neighborhood, and full-domain provenance must be regenerated before the strict-log-concavity theorem is marked PASS. The PR #3 integration request remains Draft until those certificates and the main-branch conflicts are resolved.
