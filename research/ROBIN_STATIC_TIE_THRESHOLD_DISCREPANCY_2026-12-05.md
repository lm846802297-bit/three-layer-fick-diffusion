# Static-tie threshold cross-check — 2026-12-05

## Result

For the fixed benchmark
\[
\kappa=4,\quad (w_1,w_2,w_3)=(25/66,4/33,1/2),\quad
(D_1,D_2,D_3)=(25,1/4,1),\quad x_0=1/2,
\]
the threshold in the exact derivative-response ratio is determined by
\[
h_T(t_\star)=\lambda_2-L_1.
\]

A direct transfer-resolvent calculation gives
\[
\boxed{t_\star=0.1046212442726266531681922743688493259771\ldots.}
\]
The de Hoog and Cohen inverse-Laplace algorithms agree at the bracket endpoints and at the root.

## Exact transfer used

Let \(Y_L,P_L\) be the left-half solution and inward flux at the midpoint, and \(Y_R,P_R\) the right-half solution and inward flux. The full Wronskian is
\[
W(z)=P_L(z)Y_R(z)+Y_L(z)P_R(z).
\]
The normalized right-wall capture-rate transform is proportional to
\[
B_R(z)=\frac{8Y_L(z)}{W(z)}.
\]
The first-mode multiplier is
\[
m(z)=\frac{(1+z/\lambda_1)(1+z/\lambda_2)}{1+z/L_1}.
\]
After the exponential shift \(z=s-\lambda_2\), the tilted density transform is proportional to \(m(z)B_R(z)\). The CDF transform is this quantity divided by \(s\). The omitted positive normalization cancels in \(f_T/F_T\).

The direct computation uses the hyperbolic transfer matrices, not the finite modal residue expansion used by the PR #2 certificate.

## Cross-branch discrepancy

The PR #2 certificate and manuscript report the interval
\[
0.10462124427262<t_\star<0.10462124427264.
\]
The direct resolvent check reproduces this value.

The current PR #3 / merged-PR-#5 continuation branch reports
\[
0.115214306249<t_\star<0.115214326249.
\]
At all three points in that latter bracket, the direct resolvent gives
\[
h_T(t)-(\lambda_2-L_1)\simeq-0.527294,
\]
so that interval cannot enclose the zero of the same exact response ratio.

The PR #5 CDF-moment support also gives a positive gap of approximately \(0.500576\) at the PR #2 root, while its own threshold bracket straddles zero. This identifies a mismatch between the PR #5 implemented CDF transfer factor and the direct transfer-resolvent expression. The strict-log-concavity certificate and its derived crossing theorem therefore remain under audit.

## Reproduction

Run from the repository root:
\`\`\`console
python research/robin_static_tie_resolvent_check.py
\`\`\`
The native output is \`research/robin_static_tie_resolvent_check_output.json\`. Source and output SHA-256 values and runtime details are recorded in \`research/robin_static_tie_resolvent_check_provenance.json\`.

This is an independent numerical transfer-resolvent cross-check. The rigorous threshold bracket remains the interval certificate in PR #2; the new check diagnoses the inconsistency and does not replace that certificate.
