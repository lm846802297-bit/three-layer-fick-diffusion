# Corrected CDF total-curvature certificate on the valid saddle domain

For the fixed kappa=4 three-layer Robin benchmark,
\[
\boxed{\mathcal R(t)<0,\qquad \frac1{256}\le t\le\frac{1225}{20449}.}
\]
The exact upper endpoint is fixed by the lower validity boundary of the raw-moment error enclosure:
\[
u_T=\frac{1}{4\sqrt t},\qquad u_X=\frac{7}{11}u_T,\qquad
u_X=\frac{13}{20}\iff t=\frac{1225}{20449}.
\]
The continuous cover has 778 contiguous rational boxes; all 778 pass. The maximum certified upper bound is \(-224.7363716441020269\ldots\), giving the same minimum strict negative margin. The calculation uses mpmath.iv at 60 decimal digits, 257 Gaussian nodes, step \(1/32\), cutoff 8, and raw-moment outward radius \(1.3\times10^{-10}\), valid on \(13/20\le u_X\le u_T\le4\).

The per-box table stores rational endpoints and the outward final-curvature upper bound. The full native interval-jet CSV is identified by SHA-256 in the provenance record.

Source, frozen input, aggregate output, panel ledger, and runtime provenance are archived alongside this report.