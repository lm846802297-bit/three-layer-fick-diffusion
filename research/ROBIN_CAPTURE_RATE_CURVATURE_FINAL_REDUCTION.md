# Original capture-rate ratio: corrected final-curvature reduction

The exact identity is
[
mathcal C(t)=(log r(t))''=-Delta(t)+mathcal R(t),
qquad Delta=h_X'-h_T',
]
where
[
egin{aligned}
mathcal R={}&rac{h_T''}{h_T-alpha}-rac{(h_T')^2}{(h_T-alpha)^2}\
&-rac{h_X''}{h_X+eta}+rac{(h_X')^2}{(h_X+eta)^2}.
end{aligned}
]
The positive domain ends at h_T(t_star)=alpha=c-a.

The corrected CDF transfer is R_theta=R_X R_Z^theta, with no extra (1+c h^2) factor.

An actual mpmath.iv run at 60 decimal digits, 257 Gaussian nodes, step 1/32, cutoff 8 and inherited raw-moment radius 1.3e-10 gives
[
t_starin(0.115214306249,0.115214326249).
]
At 13 listed times from 0.025 through 0.104, the interval upper endpoints for R and C are negative. The complete values are in robin_capture_curvature_corrected_point_check_output.txt.

The 1.3e-10 raw-moment radius is inherited from the archived diagnostic setup; the contour alias/tail derivation was not re-executed in this run. These are point diagnostics, not a continuous proof.

The optical-origin expansion gives R(t)=R_0+O(t), with R_0 approximately -245.96. At the threshold, h_T(t)-alpha=(t_star-t)g(t), g(t_star)>0, so
[
mathcal R(t)=-rac{1}{(t_star-t)^2}+O(1)
]
as t approaches t_star from below.

The remaining task is a continuous outward-rounded proof of R<Delta on the compact interval between the analytically controlled endpoint regions. The corrected 214-box Arb cover is prepared but execution is pending because python-flint 0.9.0 is unavailable in the current runtime.