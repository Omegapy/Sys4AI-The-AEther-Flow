# Synchronizing clocks around a rotating material loop

Take the mixed scalar, electromagnetic and vortical dust data developed in the [constraint calculation](mixed-data.md). The running oscillators on each material trajectory measure proper time. Suppose observers compare events on adjacent trajectories by Einstein's light-signal midpoint convention. How far apart in proper time are the two events on the first trajectory when this local synchronization is followed once around a loop?

In the metric rest frame, infinitesimal outgoing and returning null signals with a spatial separation \(ds\) have travel time \(ds\) to first order. Their midpoint selects a spatial displacement orthogonal to the emitter’s velocity. Refining the comparisons along a smooth fixed path gives the horizontal lift defined by \(u^\flat=0\). Smoothness bounds the second-order error of each link, so its accumulated error tends to zero with the maximum link length. This is the Einstein synchronization convention for neighboring observers. [Minguzzi, *Simultaneity and generalized connections in general relativity*](https://arxiv.org/pdf/gr-qc/0204063)

Choose labels \(x,y,z\) advected with the dust, and proper time \(\tau=0\) on the initial slice. Unit normalization and geodesic motion give \({\cal L}_u u^\flat=0\) by Cartan’s identity. Thus \(u^\flat=-d\tau+B_i(x,y,z)\,dx^i\), where \(B_i\) is the initial spatial covariant velocity. For a closed oriented material path \(C\), the signed proper-time offset on the initial worldline is exactly
\[
 \Delta\tau=\oint_C B=\int_S dB .
\]
Changing the initial clock offsets by a single-valued function of the material labels adds an exact differential to \(B\) and preserves this result. A clock with nonzero amplitude and calibrated proper frequency \(\omega\) records signed phase change \(\omega\Delta\tau\), with cycles counted continuously. The comparison uses clocks and the null cone of the surviving incremental law. It supplies a reading under a specified synchronization convention. A finite-light-path Sagnac travel-time comparison would require its own propagation calculation.

## An interval with a definite sign

Use the positively oriented square \(0\le x,y\le L\) at \(z=0\), within the smooth prepared patch, with \(0<L\le1/8\). Define \(N=D^2-P_y^2-P_z^2\) using the mixed constraint data. Then \(B_x=0\), \(B_y=P_y/\sqrt N\), and
\[
 \partial_x B_y = \frac{P_y'(D^2-P_z^2)-P_yDD'+P_y P_zP_z'}{N^{3/2}} .
\]
At the marked origin this coefficient is \(-16(142125)/142121^{3/2}\). It gives the limiting offset per unit **coordinate** area in the flat initial material chart. Over the entire square \(D\in[377/128,3]\), \(|P_y|\le1/32\), \(|P_z|\le1/64\). The bounds \(\sin x\le1/8\) and \(\cos x\ge127/128\) give \(127/1024\le-P_y'\le1/8\), \(|P_z'|\le1/512\) and \(|D'|\le3/512\). Substitution gives \(N>(29/10)^2\) and
\[
 -\frac1{21}<\partial_x B_y<-\frac1{26},\qquad
 -\frac{L^2}{21}<\Delta\tau<-\frac{L^2}{26}.
\]
Reversing the loop changes the sign. Replacing the material by irrotational dust on a contractible patch gives \(dB=0\) and zero offset. These conclusions concern closed comparisons between trajectories. Directed time along each individual dust trajectory remains well defined in both preparations. The existence of the needed smooth developments and source lifts has to be assessed with the evolution study. [Exact interval calculation](clock_loop.py) · [Source clock dynamics](../material-motion/motion.md)
