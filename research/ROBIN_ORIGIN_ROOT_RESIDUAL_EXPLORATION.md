# Midpoint residuals for the origin-root interval-Newton step

## 1. Reused root equations

The two roots are
\[
N_X(a)=0,\qquad Q_Z(z_*)=0,
\]
with
\[
N_X(t)=f_X''(t)F_X(t)-f_X'(t)f_X(t),
\]
\[
N_X'(t)=f_X'''(t)F_X(t)-f_X'(t)^2,
\]
and
\[
Q_Z(t)=f_Z(t)f_Z''(t)-f_Z'(t)^2,
\]
\[
Q_Z'(t)=f_Z(t)f_Z'''(t)-f_Z'(t)f_Z''(t).
\]
The already certified broad brackets are
\[
I_a=[0.0144,0.0145],\qquad I_z=[0.01102,0.01103].
\]

## 2. Reconstructed 100-mode, 80-digit midpoint evaluation

The existing characteristic-residue formulas were reused. The global and right-half characteristic roots were seeded by the same floating scan and refined with 80-digit mpmath. The residue normalization uses the certified fixed \(L_1\) reference value
\[
\sqrt{L_1}=3.772676401098408742004705588694220751,
\]
not the first global root; this distinction is necessary for the \(Z\)-residue normalization.

At the broad-bracket midpoints
\[
a_0=0.01445,\qquad z_0=0.011025,
\]
the finite-mode point calculations give
\[
N_X(a_0)=305.48625684201389968963070870338\ldots,
\]
\[
N_X'(a_0)=15799276.49090407106709682253838\ldots,
\]
\[
Q_Z(z_0)=5948.4385472099596781448081974767\ldots,
\]
\[
Q_Z'(z_0)=3221890640.06673476397020755818579\ldots.
\]

The high-precision roots of the 100-mode truncated equations are
\[
a_{100}=0.014430718006836199680120105507431458472522285684\ldots,
\]
\[
z_{100}=0.011023155430679305039555702253006679423299818281\ldots.
\]
They lie well inside the existing certified broad brackets.

## 3. Mean-value radius estimates

Using the previously certified derivative lower bounds
\[
N_X'>1.55699\times10^7,\qquad
Q_Z'>1.056813181\times10^9
\]
on the broad brackets, the midpoint residual magnitudes suggest the conservative radii
\[
\frac{|N_X(a_0)|}{1.55699\times10^7}
=1.96203094973\times10^{-5},
\]
\[
\frac{|Q_Z(z_0)|}{1.056813181\times10^9}
=5.62865665773\times10^{-6}.
\]
These are diagnostic estimates only: the residuals above are high-precision finite-mode point values, not outward-rounded residual intervals for the full infinite spectral model.

The \(X\) estimate is consistent with the truncated root offset \(a_{100}-a_0=-1.92819931638\times10^{-5}\). The \(Z\) estimate is consistent with \(z_{100}-z_0=-1.84456932069\times10^{-6}\).

## 4. Important correction to the interval-Newton plan

A derivative lower bound plus a point residual does not by itself constitute interval Newton. To claim a contracted full-model root interval, one still needs:
1. an outward-rounded enclosure of the midpoint residual, including finite characteristic-root and residue uncertainty;
2. the already certified derivative interval/lower bound on the whole current bracket;
3. the analytic Gaussian tail added to the residual with a rigorous sign-independent enclosure.

Once those are available, the mean-value enclosure
\[
|x-x_0|\le \frac{\sup|F(x_0)|}{\inf|F'(I)|}
\]
gives a rigorous root bracket. The point estimates here are useful for choosing a target width, but are not substituted for the missing residual intervals.

## 5. Current conclusion

The midpoint residuals are small relative to the certified derivative scales, and both truncated roots lie inside the existing certified brackets. No new full-model root interval is claimed. The next required operation remains an interval evaluation of \(N_X(a_0)\) and \(Q_Z(z_0)\) using the certified finite root/residue boxes and the existing Gaussian tails.
