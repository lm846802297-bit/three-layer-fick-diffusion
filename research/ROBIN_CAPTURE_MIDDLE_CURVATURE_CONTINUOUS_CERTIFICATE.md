# Corrected CDF total-curvature certificate on the valid saddle domain

## Result

For the fixed kappa=4 three-layer Robin benchmark, the corrected CDF transfer gives

\[
\boxed{\mathcal R(t)<0,\qquad \frac1{256}\le t\le\frac{1225}{20449}.}
\]

The exact upper endpoint is fixed by the lower validity boundary of the raw-moment error enclosure:

\[
u_T=\frac1{4\sqrt t},\qquad u_X=\frac7{11}u_T,\qquad
u_X=\frac{13}{20}\iff t=\frac{1225}{20449}.
\]

## Continuous interval cover

- 778 contiguous rational boxes in the common u_T coordinate.
- All 778 boxes pass the outward mean-value acceptance.
- Maximum certified upper bound: -224.7363716441020269...
- Minimum strict negative margin: 224.7363716441020269...
- Interval backend: mpmath.iv, 60 decimal digits.
- CDF contour: 257 Gaussian nodes, step 1/32, cutoff 8.
- Raw-moment outward radius: 1.3e-10, used only where 13/20 <= u_X <= u_T <= 4.

The archived per-box table stores the rational box endpoints and outward-rounded final curvature upper bounds. The full native 60-digit per-box CSV remains identified by SHA-256 in the provenance record; the compact repository table is a conservative outward rounding of those values.

## Provenance

The exact driver, support, input, aggregate output, native CSV and compact per-box table hashes are recorded in the provenance JSON file.
