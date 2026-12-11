# Q1 short-time native reconstruction and acceptance record

Date: 2026-12-08  
Repository: lm846802297-bit/three-layer-fick-diffusion  
Target branch: theory/parameter-sensitivity-theorems-2026-12-06

## Result

The Q1 short-time source and input files have been recovered and added to this branch. The native replay confirms the short-time curvature sign on

\[
(0,3/2000]\cup[3/2000,1/40]=(0,0.025].
\]

The 46-mode spectral archive is reused; no spectral roots or modal coefficients are recomputed.

## Optical constants and full-path jet

Interval Newton gives the Q1 enclosures:

- G=lambda_1: [5.8515341576842639419, 5.8515341699949899283]
- B=R_1: [20.9567971858205644760, 20.9567972157436325994]
- L=L_1: [14.2330872213493004935, 14.2330872334603824616]
- gamma_L: [0.7999999998800000000, 0.8000000001200000001]
- gamma_R: [3.9999999929000000003, 4.0000000071000000004]

The frozen Q1 full-path bounds are W0<=0.066190868764, W1<=0.072336521310, W2<=0.014036661227, W3<=0.006920894178. Their exact rational logarithmic-jet consequences are q2=0.0210322768259658764...<0.022 and q3=0.0118343590511154735...<0.013.

The W0--W3 generator source from the preceding Q1 optical transfer audit is not present in the recovered bundle; these four values remain explicit certified inputs. The current mainpath driver recomputes q2, q3, and the signed endpoint jets from those inputs and the Q1 spectral/impedance intervals.

## Optical origin: 0<t<=3/2000

The corrected origin driver uses the signed A-interval evaluated at the same minimum optical saddle as the t_max=3/2000 q2/q3 bounds. It gives

\[
\Delta(t,\theta)>\frac{0.0743691697220919589264657952673}{t^3},
\qquad
\mathcal R(t,\theta)<-60.2563602161869773466472680757.
\]

Hence g_tt<0 uniformly on Q1 for 0<t<=3/2000.

The original recovered mainpath/origin outputs were stale relative to the included source/input pair. They were regenerated from the corrected drivers. The stronger previously quoted remainder bound -817.5178040 is not used in this full-interval proof.

## Compact interval: 3/2000<=t<=1/40

The 169-panel interval cover uses mpmath.iv at 60 digits, 193 Gaussian nodes, step 1/24, cutoff 8, and a 1e-6 outward moment radius. All 169 panels pass; there are no failed or unresolved panels. Their rational endpoints are exactly adjacent.

The maximum outward panel upper bound for g_tt is -4428.2219318039646243. The minimum panel lower bound for Delta is 3591.8244106521615057. The alias-plus-Gaussian-tail error is below 3.9264673549457468564e-8 and is contained in the moment interval radius.

## Combined conclusion

\[
\boxed{g_{tt}(t,\theta)<0,\qquad 0<t\leq0.025,\qquad\theta\in Q1.}
\]

Together with the already archived central, late-time, and threshold-neighborhood certificates, this yields

\[
\boxed{g_{tt}(t,\theta)<0,\qquad0<t<t_*(\theta),\qquad\theta\in Q1.}
\]

## Runtime and archive

Runtime: ChatGPT Linux container, Python 3.13.5, mpmath 1.3.0, 60-digit interval arithmetic, AMD EPYC 9V74 CPU, five panel workers, no GPU. The exact-rational mainpath serializer uses PYTHONINTMAXSTRDIGITS=0.

The complete corrected replay bundle contains the native outputs, 169-panel JSON/gzip ledger, panel slices, stage provenance, master provenance, and SHA256 manifest. It is retained as a separate reconstruction archive; this repository branch currently contains the four stage drivers, their inputs, and the updated mathematical certificates.
