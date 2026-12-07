# PR #9 independent review audit — Q1 at-most-two-crossings theorem

## Review conclusion

The mathematical proof chain for the Q1 crossing-count theorem is coherent after the provenance corrections recorded below. The theorem establishes
\[
\boxed{\#\{t>0:A_L(t;\theta)=A_R(t;\theta)\}\le2\qquad\forall\theta\in Q1.}
\]

The proof uses the exact first-mode/Rolle reduction, positivity of the left transformed derivative, strict log-concavity of the transformed response ratio on its positive component, and the global sign of the right transformed derivative.

## Mathematical checks

1. The spectral product factors \((1+s/R_i)/(1+s/\lambda_{i+1})\), with \(\lambda_{i+1}\le R_i\), are Laplace transforms of zero-inflated exponentials. Their CDFs are log-concave. DRHR convolution closure (Marshall and Olkin, *Life Distributions*, 2007, Proposition F.9) and the infinite weak limit yield \(h_X'\le0\).
2. The Q1 reverse-hazard gap is strictly positive on \(0<t\le1/4\), using the optical-origin estimate and adjacent 169-, 192-, and 768-panel interval covers.
3. The late-time spectral edge estimate gives a negative mode-2 contribution larger than 0.03099733255369, while the complete higher-mode tail is below 0.00512442795335. The strict mode-dominance margin is greater than 0.02587290460034.
4. The moving threshold is simple and lies in \((0.10460,0.10464)\). The global sign of \(P_R\) follows on both sides of the threshold.
5. Strict log-concavity of \(r=P_R/P_L\), together with \(r(0+)=r(t_*)=0\), gives at most two solutions of \(r=\gamma\). Two Rolle steps transfer this count to the cumulative-capture difference.

## Provenance corrections made

- Corrected the modal payload hash type: 3c01bbfaa0bc8fcf152b39aaf9cfd5a21a3104eb is the GitHub blob SHA-1; 8393f411... is the wrapper SHA-256; c90f5c34... is the compressed-fragment SHA-256.
- Regenerated the late-time spectral-edge output by executing the committed interval verifier. The output now records the exact input, archive-index, parameter-input, and verifier-source hashes.
- Added an explicit 192-panel replay driver for the pre-threshold cover. The archived native 192-panel result remains the calculation result; the new driver passed a two-panel smoke replay. The full 192-panel result was not recomputed in this audit.
- Rebuilt the 960-panel compact summary with nonempty SHA-256 references for both subcovers and the combined native ledger.
- Added compressed, per-panel lower-bound ledgers for the 169-panel short-time cover and 960-panel compact reverse-hazard cover.

## One-pass acceptance

The local audit checks 19 items and reports 19/19 PASS, zero failures. It checks the 169-, 192-, 768-, and 960-panel covers, exact subcover-to-global-ledger identity, the compact per-panel lower-bound ledgers, curvature and threshold certificates, spectral-tail sign, and modal provenance consistency.

## Remaining archive item

The full native JSON panel arrays are retained in the companion reproducibility bundle. The repository carries the proof documents, source/input references, compact summaries, and compressed per-panel lower-bound ledgers. The complete raw JSON panel arrays should be retained with the release/archive copy of the bundle.

## PR state

PR #9 is synchronized with current main, marked ready for review, and GitHub reports a clean merge state. This audit does not merge the PR.