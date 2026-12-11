# Q1 post-threshold spectral edge sign certificate

For the full Q1 box,
\[
\boxed{P_R(t,\theta)<0\qquad(t\ge1/4).}
\]

Write
\[
A_R(t,\theta)=a_R(\theta)-\sum_{n\ge1}c_{Rn}(\theta)e^{-\lambda_n(\theta)t},
\qquad a_R>0.
\]
Then
\[
P_R=F_R'+\frac{F_R''}{\lambda_1}
=\frac1{a_R}\sum_{n\ge2}c_{Rn}\lambda_n
\left(1-\frac{\lambda_n}{\lambda_1}\right)e^{-\lambda_nt}.
\]
The first mode cancels.

The Q1 modal intervals give
\[
\begin{aligned}
\lambda_1&\in[5.8515341576842639419,\,5.8515341699949899283],\\
\lambda_2&\in[15.8011230531582333897,\,15.8011230761314322737],\\
c_{R2}&\in[0.0599357738127321441,\,0.0599357771633395484],\\
\lambda_3&\in[53.2285729802727612824,\,53.2285730531199394119].
\end{aligned}
\]
Thus the second-mode term is negative.

For an L2-normalized eigenfunction, the quadratic form gives
\[
\|\phi_n'\|_2\le\sqrt{\lambda_n/D_{\min}},
\quad D_{\min}=0.249999999975.
\]
Since some point y has \(|\phi_n(y)|^2\le1\), the fundamental theorem and Cauchy--Schwarz imply
\[
\sup_x|\phi_n(x)|^2\le1+2\sqrt{\lambda_n/D_{\min}}.
\]
Using \(c_{Rn}=\kappa_R\phi_n(1/2)\phi_n(1)/\lambda_n\) and \(\kappa_{R,\max}=4.0000000069\),
\[
|c_{Rn}|\le\frac{\kappa_{R,\max}}{\lambda_n}
\left(1+2\sqrt{\lambda_n/D_{\min}}\right).
\]
The Neumann min--max comparison gives \(\lambda_n\ge D_{\min}\pi^2(n-1)^2\).

At \(t_0=1/4\), define
\[
B(\lambda)=\kappa_{R,\max}
\left(1+2\sqrt{\lambda/D_{\min}}\right)
\left(\frac{\lambda}{\lambda_{1,\min}}-1\right)e^{-\lambda/4}.
\]
For \(\lambda\ge\lambda_{3,\min}\), \(B\) is strictly decreasing. The interval bounds are
\[
|P_{R,2}(1/4)|a_R>0.03099733255369568975,
\]
\[
\sum_{n\ge3}|P_{R,n}(1/4)|a_R<0.00512442795334654.
\]
For n=3,4,5 use \(B(\lambda_{3,\min})\). For n≥6 use \(D_{\min}\pi^2(n-1)^2\); the successive Gaussian-tail ratio is bounded by 0.002015542. Therefore
\[
\boxed{|P_{R,2}|a_R-\sum_{n\ge3}|P_{R,n}|a_R
>0.0258729046003491.}
\]
Every higher-mode-to-mode-2 ratio decreases for \(t\ge1/4\), because \(\lambda_n>\lambda_2\). Hence \(P_R<0\) on the whole late half-line.

Provenance:
- Modal payload: research/q1_response_jet_modal_payload_part_01.json.
- GitHub blob SHA-1: 3c01bbfaa0bc8fcf152b39aaf9cfd5a21a3104eb.
- Payload wrapper SHA-256: 8393f4118e1e2b85c34ab240ad1147cc1657e3bafe7ba7c736f7ab3d88ae5a56.
- Compressed fragment SHA-256: c90f5c347c218522f146e461eef6907cf5bacbffbe2658de2a28f34d68d311ba.
- Archive-index blob SHA-1: 992dad5724cc90cc3f1778298faa4bad1aa510e1.
- Native 46-mode JSON SHA-256: 6f9aa6d6ac273dc7b3c50ec5b271d4106a437ceb108049d027d80613fc57b903.
- Q1 optical input SHA-256: b1f1f2e779731e8e98cc6256b973232688172d4597fe54f438a43e59baca255f.
- Python 3.13.5, mpmath 1.3.0, 70 interval digits, ChatGPT Linux, AMD EPYC 9V74, no GPU.