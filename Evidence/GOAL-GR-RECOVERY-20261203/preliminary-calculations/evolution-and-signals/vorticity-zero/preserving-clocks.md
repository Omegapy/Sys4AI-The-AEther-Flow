# How many material labels preserve a prescribed clock?

The number of extra material labels required to lift a smooth GR dust flow depends on what an observer has fixed about the clock. When the initial oscillator fields can be adjusted, one extra advected canonical pair suffices for every smooth local material velocity one-form on the regular gravitational branch. When the oscillator's initial amplitude and phase have been prepared independently, two such pairs suffice, and one pair loses a class of smooth GR flows even when the prepared amplitudes are uniform. This statement counts pairs in the specified action extension. Other proposed changes to the action have their own representability conditions. [Free preparations and the excluded target](local-lift.md) · [Original action with prescribed oscillator energy](../prescribed-clock-action/action.typ)

## Keeping both oscillator readings

Fix smooth \(q_0,p_0\) on a contractible initial material patch, including any zero-amplitude points. Fix \(m,\omega>0\), let \(\mu=m+(p_0^2+\omega^2q_0^2)/2\), and retain the freedom to choose the current potential \(\theta_0\). The target supplies \(u^\flat=-d\tau+B\) and proper density \(\rho>0\). The extension adds \(k\) terms \(J^a\ell_i\partial_a\sigma_i\) with advected labels \(\ell_i,\sigma_i\). Define the spatial one-form \(D=-\mu B-p_0\,dq_0\). The initial contact equation is
\[
 D=d\theta_0+\sum_{i=1}^k\ell_i\,d\sigma_i .
\]
With no added pairs a local lift requires and suffices that \(dD=0\). With one added pair it requires and suffices that \(dD=da\wedge db\) for smooth functions on a neighborhood. Taking the exterior derivative gives necessity, and integration of the closed form \(D-a\,db\) gives sufficiency. With two pairs the equation always has a solution on a sufficiently small coordinate box. Take \(\sigma_1=x,\ \sigma_2=y\), integrate \(\partial_z\theta_0=D_z\), and set \(\ell_1=D_x-\partial_x\theta_0,\ \ell_2=D_y-\partial_y\theta_0\). These constructions leave \(q_0,p_0\) at the supplied values.

Transport the added labels along the dust. Evolve the oscillator as \(q=q_0\cos\omega\tau+(p_0/\omega)\sin\omega\tau\), \(p=p_0\cos\omega\tau-\omega q_0\sin\omega\tau\). Define \(\partial_\tau\theta=\mu-p^2\). For the contact residual \(C=d\theta+p\,dq+\sum_i\ell_i\,d\sigma_i+\mu u^\flat\), the contraction \(C(u)\) vanishes. Geodesic motion gives \(\mathcal L_u u^\flat=0\), and the oscillator gives
\[
 \mathcal L_u C=d(\mu-p^2)-\omega^2q\,dq+p\,dp=0.
\]
The initial spatial equation therefore propagates. The current \(J^a=\sqrt{-g}(\rho/\mu)u^a\) is conserved since \(\mu\) is advected. The label terms have no metric variation at fixed density current and give zero force along the stream. The lifted solution preserves the prescribed clock, metric and dust stress before caustics, wherever the same algebraic gravitational inverses exist. [Exact transport calculation](fixed_clock_transport.py)

## Why one pair can fail

Prepare clocks with the same positive oscillator energy at every initial point. Their phases can vary freely. The map \((q_0,p_0)\) takes values in a single regular energy ellipse, so \(dp_0\wedge dq_0=0\), and \(\mu\) is constant. Thus \(dD=-\mu\,dB\). At the marked zero of the explicit constrained rotating target, \(\operatorname{curl}B=0\) and the derivative of this vector has determinant \(-1/6912\). A nonzero constant multiple still has invertible derivative there. This excludes \(dD=da\wedge db\) in any neighborhood of the event. Two pairs are therefore the smallest universal number in this extension class at fixed clock preparation. Uniform frequency by itself imposes no uniform-energy condition on these oscillators. The transport and the rank argument are local and assume a freely chosen current potential. Agreement with an observed clock or flow requires separate measurements. [Rank calculation and independent kernel replay](formal-control.json) · [Clock-loop prediction](clock-comparison.md)
