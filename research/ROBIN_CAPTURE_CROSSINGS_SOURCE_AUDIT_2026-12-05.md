# Fixed-benchmark source audit — 2026-12-05

## Scope
Audited the fixed kappa=4 three-layer benchmark at the pre-audit commit a8374904ef2d2540e0386311cb54ed46f432f099. No spectral roots, residues, or interval panels were recomputed.

## Transfer matrices
For U=(y,p)^T with p=D y', each layer propagates by
M_i(k)=[[cos(k w_i/sqrt(D_i)), sin(k w_i/sqrt(D_i))/(sqrt(D_i) k)],[-sqrt(D_i) k sin(k w_i/sqrt(D_i)),cos(k w_i/sqrt(D_i))]].
The source uses M=M_3 M_2 M_1, U(0)=(1,4)^T, full characteristic p(1)+4 y(1)=0, and right-half Robin-Dirichlet characteristic cos(k/2)+4 sin(k/2)/k=0. The left-half characteristic is [1,0] M_2 M_1 (1,4)^T=0. These conventions match the PDE, interface continuity of y and D y', and exterior Robin signs.

## Spectral implementation boundary
robin_spectral_base.py finds 102 full-domain and 101 right-half roots using floating-point sign scans, Brent brackets, and high-precision refinement. It takes L_1 from a hard-coded constant and constructs finite residue arrays. It does not compute the complete left-half spectrum. Its root scan is diagnostic; it is not an interval proof of all roots.

## Spectral-order dependency
With eta_i=lambda_{i+1}-c, rho_i=R_i-c, sigma_i=L_i-c, the product construction uses eta_i<=rho_i<=sigma_i. The first inequality lambda_{i+1}<=R_i follows by min-max: extend the first left-half Robin-Dirichlet eigenfunction and the first i right-half eigenfunctions by zero across the midpoint. Their span has dimension i+1, lies in the full quadratic-form domain, and has maximum Rayleigh quotient at most R_i because L_1<R_1<=R_i. Hence lambda_{i+1}<=R_i.

The all-index inequality R_i<=L_i is used to make each factor of nu_hat a zero-inflated exponential Laplace transform and to establish positivity of the associated Levy density by termwise positivity. The current branch notes state it as an ordering premise; the finite spectral scan does not prove it. A proof of this comparison, or an independent proof of aggregate Levy-density positivity, is required before using that probability interpretation as a theorem dependency.

The archived high-mode brackets sqrt(R_33)<sqrt(L_21)<sqrt(L_22)<sqrt(R_34) are compatible with equal-index R_i<=L_i. They show that the overlap-count function m(u)=sum 1_[rho_i,sigma_i)(u) need not be bell-shaped. No bell-shape assumption for m or f_Z is available.

## Curvature certificates retained
The existing full-domain output records R(t)<0 on (0,t_star), with t_star in (0.115214306249,0.115214326249). The six adjacent regions and all panel acceptance counts remain unchanged: origin, two optical bridges, 1210/1210 direct panels, 440/440 T-shape panels, and 64/64 threshold panels. The independent 440-panel tail-average certificate has exact rational minimum 0.7883126986454061...>0. The separate reverse-hazard-gap certificates record Delta(t)>0 on t>0. No calculations were rerun.

## Provenance repair
The strict-log-concavity and full-domain provenance chain contained nine stale Git blob references among 46 checked references. The affected current references were refreshed in the two provenance JSON files. Native outputs, interval bounds, and panel ledgers were not changed.

## Manuscript state
The TeX main manuscript and supplement exist under manuscript/. The architecture document now reflects this. LaTeX compilation remains pending. The all-index R_i<=L_i comparison (or an aggregate positivity replacement) is the remaining mathematical dependency for the positive-Levy probability interpretation. The manuscript should not be labelled submission-ready until this is resolved and both TeX files compile.
