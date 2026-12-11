# Q1 short-time replay audit — 2026-12-08

## Verified native replay bundle

A replay archive was recovered from the user's file library and checked in the ChatGPT Linux runtime.

- Archive: \`Q1_short_time_reconstruction_replayed_2026-12-08_verified.zip\`
- SHA-256: \`2ca3ae4c72876204ce9db0d27bb9fa8c8230462bb513e126c4c6eefd9ebc7dff\`
- Size: 708,059 bytes
- The archive contains the four stage drivers and inputs, native stage outputs, provenance records, the 169-panel JSON and gzip ledger, ten panel slices, the mathematical certificate, reconstruction record, and SHA-256 manifest.
- All 32 manifest entries pass SHA-256 verification; the certificate is included in the manifest. ZIP integrity check passes.

The archive itself is retained separately from this Git tree. The hash above identifies the exact verified archive bytes.

## 169-panel acceptance

The native slice aggregator was rerun. It regenerated the aggregate JSON, gzip ledger, and summary output byte-for-byte.

- Domain: \`[3/2000, 1/40]\`
- Panels: 169 accepted, 0 failed, 0 unresolved
- Exact rational width: \`47/338000\`
- Endpoints are contiguous, with no gaps or overlaps.
- Ten slices reconstruct the 169-row ledger exactly.
- Gzip decompression reproduces the raw JSON exactly.

Certified extrema:

- Maximum outward $g_{tt}$ upper bound: $-4428.22193180396462427290845643231312003924263$
- Minimum outward $\\Delta$ lower bound: $3591.82441065216150571261319679844122238896506$
- Minimum $J_{0,T}$ lower bound: $0.68399347350918680888463130394221567$

## Optical-origin provenance correction

The archived \`q1_optical_short_time.py\` was rerun under Python 3.13.5 and mpmath 1.3.0. Its output matched the archived output byte-for-byte.

Corrected hashes:

- Source SHA-256: \`f1468665a91b2d102ee8f9eb0afa2173126f3d00fda6b8c15d131ad20d4b379a\`
- Input SHA-256: \`28f28d2cab7c0559509f3eb9ec5f1a3760e2f84a355fb527689cf29c0aa52378\`
- Output SHA-256: \`9fea3c8e4e9d477376ba428a5e571ac47e37d8b344aab0e7cbc6ef07eb4e836c\`

The previous optical-origin provenance contained stale source/output hashes. Both the individual stage record and master stage index were corrected in the verified replay archive.

## Source lineage and remaining dependency

The replay archive's execution source snapshots are not byte-identical to the current branch versions of \`q1_optical_mainpath.py\`, \`q1_optical_short_time.py\`, and \`q1_short_time_gtt_compact.py\`; \`q1_short_time_gtt_input.json\` also has a different blob hash.

A source inspection confirms that both versions of the compact driver enclose the Q1 intervals for $D_1,D_2,D_3,\\kappa_L,\\kappa_R,\\gamma_L,\\gamma_R,r_{12},r_{23}$. No fixed-reflection-coefficient discrepancy was found. The remaining issue is byte-for-byte source lineage, not a demonstrated difference in the physical parameterization. Exact replay source hashes are retained in the archive manifest and stage provenance.

The Q1 values $W_0,\\ldots,W_3$ remain frozen outward inputs. The Q1 interval-Bernstein/Cauchy generator that produced those specific values is absent from the replay archive and inspected PR tree. The existing broader \`robin_elasticity_complete_optical_q2q3_bounds.py\` has different $W$-bounds and is not identified as their generator.

## Mathematical status

The short-time certificate gives $g_{tt}<0$ on $0<t\\le0.025$. Together with the central, late compact, and threshold-neighborhood certificates, the current Q1 record gives
\[
g_{tt}(t,\\theta)<0,\\qquad 0<t<t_*(\\theta),\\quad \\theta\\in Q1.
\]

The remaining global crossing-count step is to establish the parameter-uniform endpoint/sign structure of $r=P_R/P_L$ on $t\\ge t_*(\\theta)$, then apply the strict-log-concavity superlevel lemma and the two Rolle steps. The fixed-$\\kappa=4$ at-most-two-crossings proof is already archived; its extension to the full six-dimensional Q1 box is the active next theorem.

No spectral roots or modal coefficients were recomputed for this replay audit.
