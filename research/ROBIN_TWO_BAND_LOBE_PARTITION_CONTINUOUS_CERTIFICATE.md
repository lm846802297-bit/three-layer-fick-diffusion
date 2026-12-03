# Uniform two-band positivity by monotone-lobe partition

The corrected Arb calculation certifies, uniformly for 0<=theta<=1 and 0.01103<=t<=0.017692,

`B2(theta,t)+B3(theta,t) > 108.2506798014`.

The calculation covers 4,288 parameter-time rectangles, with seven subintervals in each of the first two Robin spectral bands. The monotone exponential-lobe inequality bounds each subinterval from its left-edge curvature value. The third-edge positivity theorem makes every higher spectral band nonnegative.

The native run reports min B2 lower = -632.0779956453978, min B3 lower = 740.3286754443031, min pair lower = 108.25067980145484, zero unresolved boxes, and maximum adaptive depth zero. The proof uses the exact transfer factor and 100-bit Arb interval arithmetic.