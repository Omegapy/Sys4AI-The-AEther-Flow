# A global obstruction from dust helicity

Can one globally defined oscillator and current potential represent every regular dust solution on a closed spatial slice? For the positive-density incremental action the answer is negative. A rotating dust flow on the three-torus has a smooth local-in-time Einstein development and nonzero integrated helicity. The source current equation forces this integral to vanish. The obstruction concerns global representation on each whole slice. Its vorticity has constant rank two, so the previously constructed local oscillator lifts apply in neighborhoods of every point. This is a Director calculation for subsequent independent assessment. [Local lift](../vortical/lift.md)

## What a single oscillator implies

Let \(B\) denote the pullback of the dust velocity covector \(u^\flat\) to a closed oriented spatial three-manifold. The current equation gives \(B=-(d\theta+p\,dq)/\mu\), with \(\mu=m+(p^2+\omega^2q^2)/2\) and \(m,\omega>0\). The physical helicity of this velocity form is \(\int B\wedge dB\). No oscillator phase coordinate is needed. On the space of globally real oscillator data put
\[
C=\frac{p\,dq-q\,dp}{2m\mu}.
\]
Direct exterior differentiation gives \(dC=\mu^{-2}dp\wedge dq\), including at vanishing oscillator amplitude. Consequently
\[
 B\wedge dB=\mu^{-2}\,d\theta\wedge dp\wedge dq=d(C\wedge d\theta).
\]
Stokes' theorem gives zero helicity. The argument also admits a circle-valued current potential with a globally closed differential. It imposes no restriction on the spatial variation of oscillator energy. Ordinary Clebsch parameterizations have related global restrictions. The oscillator-specific step is the smooth primitive that includes its variable inertial mass. [Original affine law](../../../../../Research/Problems/magnetized-affine-clock-comparison/note.typ) · [Yoshida, *Clebsch parameterization*, §§1–2](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1697-16.pdf)

## A target that violates the identity

Use the flat unit three-torus with angular coordinates of period \(2\pi\), \(\kappa=1\), no electromagnetic field and constant scalar. With \(k=-\tfrac12{\cal L}_n h\), take \(k_{ii}=-1,\ k_{xy}=a\sin x,\ k_{xz}=-a\cos x,\ k_{yz}=0\), including the symmetric entries, where \(a=1/8\). The dust energy \(E\) and spatial momentum \(S\) required by the Hamiltonian and momentum constraints are
\[
 E=3-a^2=191/64,\qquad S=a(0,\cos x,\sin x).
\]
The Eulerian three-velocity is \(S/E\), of squared norm \(64/36481<1\), and the proper dust density \(E(1-|S/E|^2)\) is strictly positive. The velocity covector pulled back to the slice is \(B=c(\cos x\,dy+\sin x\,dz)\) with \(c^2=64/36417\). Thus \(B\wedge dB=-c^2\,dx\wedge dy\wedge dz\) and the helicity is \(-512\pi^3/36417\). The data are smooth on a closed oriented manifold, satisfy the Einstein constraints and have timelike matter. The wave-gauge Einstein–dust existence theorem and constraint corollary supply the local-in-time development. Already its initial slice precludes globally single-valued original oscillator data. Positive density and zero electromagnetic field put each local inverse on the regular zero-field branch. [Choquet-Bruhat and Friedrich, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/gr-qc/0605096)

## A bounded change of material labels

Retain the oscillator, mass, gravitational law and particle current. To distinguish circulating streams, append \(J^a(L_y\partial_aY+L_z\partial_aZ)\) to the contact action, with two advected angular material labels and real multipliers. Their variations give \(J^a\partial_aY=J^a\partial_aZ=0\) and, using number conservation, \(J^a\partial_aL_y=J^a\partial_aL_z=0\). This term has no independent metric variation at fixed density current. On the small pre-caustic slab use dust proper time \(\tau\) and the initial material torus coordinates. The geodesic normalization and \({\cal L}_u u^\flat=0\) give \(u^\flat=-d\tau+B\). Take \(Y=y,\ Z=z,\ L_y=-\mu c\cos x,\ L_z=-\mu c\sin x\), with one constant positive oscillator action \(I\) and \(\mu=m+\omega I\). Set \(\alpha=\omega\tau,\ q=\sqrt{2I/\omega}\sin\alpha,\ p=\sqrt{2I\omega}\cos\alpha,\ \theta=m\tau-I\sin\alpha\cos\alpha\). The augmented contact form equals \(-\mu u^\flat\) globally and the oscillator measures dust proper time. The target continuity equation yields the source number current \(J=\sqrt{-g}(\rho/\mu)u\). Together with \(\Gamma=\mathrm{LC}(g)\) and the regular zero-field affine inverse this supplies a lift of this particular development. The additional material labels and their global topology are assumptions of a different source law. The example gives a rejection test for the original one-clock sector and a concrete positive test for the revision. The least number of extra fields and global coverage of arbitrary targets remain open. [Brown, *Action functionals for relativistic perfect fluids*, §6.3](https://arxiv.org/pdf/gr-qc/9304026)

The program checks the smooth oscillator primitive, both gravitational constraints, the timelike dust decomposition, the integral and the revised contact form in material coordinates. The global argument uses ordinary differential forms and Stokes' theorem. The Einstein evolution step uses the stated external result. [Calculation](verify.py) · [Output](result.json)
