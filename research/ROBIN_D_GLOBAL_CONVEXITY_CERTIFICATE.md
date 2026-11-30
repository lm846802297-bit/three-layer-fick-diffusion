# Global strict convexity and unique nonzero root

For the fixed static equal-resistance three-layer Robin benchmark at kappa=4, define
[
D(r)=C_Z(z_*-r)-C_Z(z_*+r)-\int_{a-r}^{a+r}h_X''(u)\,du.
]

The corrected full-spectrum origin interval gives
[
D'(0)\in[-2839738.485238573870247,-2839738.485238573870237]<0.
]

The compact interval certificate already archived proves D''>0 through z_*^- - 0.0015. The remaining bridge is covered by 11 Taylor boxes, each no wider than 5e-6, with minimum lower bound
[
2.3917551439765852355\times10^{13}.
]

The endpoint layer s=z_*-r in (0,0.00145] is covered by 290 boxes of width 5e-6. Each box compares the optical lower bound
[
C_Z''(s)\ge 6(2/11)^2s^{-5}-9s^{-4}
-3.631397341\times10^9-2.427915540\times10^{13}
]
against interval upper bounds for the three regular terms. The minimum boxwise margin is
[
2.8276021392754316986\times10^{12}>0.
]

Thus
[
D''(r)>0\quad(0<r<z_*).
]
The optical expansion gives D(r)->+infinity as r approaches z_* from below. Together with D(0)=0 and D'(0)<0, strict convexity proves exactly one positive root.

The interval sign bisection gives
[
r_D\in(0.00544947856263531526201977653670049939194086619,
0.00544947856263531526202655280027853379465341277).
]
At the left endpoint D is strictly negative; at the right endpoint D is strictly positive.

The global checker imports the archived full-spectrum D-prime certificate and reuses the existing compact-middle and fourth-order reflection certificates. X Sturm node counts and Z Prüfer phase cells are retained; root and residue uncertainties and analytic Gaussian tails are included.