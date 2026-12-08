# Compact-interval enclosure for the tilted Levy-kernel derivative

This package checks the finite N=100 sum
  k_N'(t)=sum_{n=2}^{100} [b_n exp(-b_n t)-a_n exp(-a_n t)]
on [1.3e-4,tau_2], using 80-digit root bisection, 60-digit outward interval arithmetic, and 2,000 time subintervals.

The largest interval upper bound is -39.4547060659, on the final time subinterval. The remaining infinite tail n>=101 is termwise nonpositive for t>=1.3e-4 once the global one-crossing spectral ordering is established, because tau_n decreases and tau_100=1.5702e-6.

Important proof status:
- The interval arithmetic encloses the finite sum conditional on the 100 mode-indexed root brackets.
- Opposite signs of the characteristic functions at every bracket endpoint are checked with interval arithmetic.
- A separate Sturm/Pruefer root-index certificate is still required to establish that the brackets contain exactly the first 100 roots and to formalize the finite low-mode comparisons.
- The short-time counting-function estimate and the long-time logarithmic-mean threshold argument are analytical.
