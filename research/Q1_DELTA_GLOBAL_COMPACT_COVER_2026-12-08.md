# Q1 global reverse-hazard gap: compact interval certificate

For the complete six-dimensional Q1 parameter box,
\[
\Delta(t,\theta)=h_X'(t,\theta)-h_T'(t,\theta)>0
\]
throughout \(0<t\le1/4\). The adjacent interval cover is:

| Time interval | Method | Acceptance |
|---|---|---:|
| \((0,0.0015]\) | Optical-origin analytic certificate | \(\Delta>0.0743691697220919589/t^3\) |
| \([0.0015,0.025]\) | Q1 transfer-contour interval ledger | 169/169; minimum lower bound 3591.8244106521615 |
| \([0.025,0.1046]\) | Q1 transfer-contour interval cover | 192/192; minimum lower bound 13.0535615320362789 |
| \([0.1046,0.25]\) | Q1 transfer-contour interval cover | 768/768; minimum lower bound 17.8574432196467773 |

The last two intervals form a 960-panel rational ledger on \([1/40,1/4]\). All rational endpoints are contiguous; failed and unresolved panels are zero.

The combined minimum outward lower bound is
\[
\boxed{\min\underline\Delta
=13.0535615320362788941955787741691598858794349>0.}
\]
Native combined panel ledger SHA-256:
11eedced340e7f1710c1e22fd3ac8b99e6b521d634a2fdee117e4df7d20d7bbe.

The interval engine uses mpmath.iv at 60 decimal digits, 193 Gaussian nodes, step \(1/24\), cutoff 8, and the predeclared symmetric moment radius \(10^{-6}\). It ran locally in ChatGPT Linux, Python 3.13.5, mpmath 1.3.0, AMD EPYC 9V74 CPU, no GPU. No PDE spectral roots or modal coefficients were recomputed.

Exact fingerprints:
- Q1 optical input: b1f1f2e779731e8e98cc6256b973232688172d4597fe54f438a43e59baca255f.
- Q1 optical constants output: 23df23a74d62fbc3caa8fefed19429599e38f720a736cb9218375d4809b26a30.
- Transfer/moment engine: b825524616c3ec1b7aeb0a33b4411af3a479c11911726772a90ec9f696b1e075.
- Post-threshold driver: 5ba5db8880576f43e8d4652e3ad3b25b396db5cc47ba5227f7a69ea9442472eb.

The two subcover ledger hashes are recorded in q1_delta_global_compact_output.json; the native prethreshold, postthreshold, and combined ledgers and all slice files are retained in the reproducibility bundle.