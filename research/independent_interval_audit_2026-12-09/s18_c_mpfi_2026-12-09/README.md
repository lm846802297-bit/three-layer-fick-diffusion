# S18.1 independent C++/MPFI replay

<badge>PASS — 256-bit MPFI</badge>

The independent numerical replay covers the full product rectangle
`(kappa_L,kappa_R) in [3.99999,4.00001]^2`.

- Six compact time blocks: 940 cells; all strict upper bounds for (h_T'-h_X') are negative.
- Pivot lower bound: (64.1548255525706>0).
- (f_X'<0<f_X'') on [0.035,0.100].
- (f_Z'+85f_Z<0<f_Z'+95f_Z) on [0.035,0.070].
- First-pair late contour and late-(Z) remainder ratios are all below one.
- The existing uniform analytic estimate covers (0<t\le0.0015).
- Exit status 0; elapsed time 43.50 s; maximum RSS 6636 KiB.

The C++ source is stored as an XZ stream split into 16 verified binary chunks under `source_xz/`. The build script concatenates these chunks, decompresses the source and reference output, compiles the verifier, reruns it, and compares the native output byte-for-byte.

Source SHA-256: `d616e60786a86d4f32bce02f048a91f256344ab93c6fb389dba6bb4fb5e09ccb`

Native output SHA-256: `95a966086cb859ad0b3a9556cc7b677f47cd1058822570dbacdbb3eb659b2761`

All printed lower endpoints use MPFR_RNDD; all printed upper endpoints use MPFR_RNDU. This is an MPFI/MPFR/GMP run, not Arb/FLINT.
