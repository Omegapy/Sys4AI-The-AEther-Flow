# Physical first assessment of the two shear-connected waves

The comparison can be performed with two oriented displacement preparations in one supported solid. At homogeneous rest every material wavefront normal carries a two-dimensional shear eigenspace. A sufficiently small axial stretch or compression leaves that degeneracy along the loading axis. At every other normal the two shear speeds split. The sign of the split reverses with the sign of prestrain, and an oblique shear-connected eigenmode can change volume to first order. The latter effect matters to an experiment that identifies “shear” using just a dilation detector.

## Loading a state and preparing data

Use the source's material time, reference and placement Euclidean structures and common event $(t,X)$. Write $m=\mu$, $\ell=K-2m/3$, $A=\ell+m=K+m/3$ and $H=\ell+2m=A+m$. The latter two moduli are strictly positive throughout this assessment, including when $\ell$ is negative. The strain $d=\lambda^2-1$ and $e=d/2$ are dimensionless. Define the unit loading axis $a$ and identify the relaxed Cartesian bases. All energies and masses in the material balance refer to reference volume.

For $S=\ell \operatorname{tr}(E)I+2mE$ and $P=FS$, the free bulk balance is $\rho y_{tt}=\operatorname{Div}_X P$. Take a finite reference body $\Omega$ and prescribe the static boundary placement $y=F_0 X$, with $F_0=I+(\lambda-1)a\otimes a$. Then $\det F_0=\lambda>0$, $v_0=0$, $E_0=e\,a\otimes a$ and $P_0=e\,\mathrm{diag}(\lambda H,\ell,\ell)$ in the axial frame. This is an exact stationary bulk solution. The supports supply nominal tractions $P_0 N$ on faces with outward material normal $N$. Its Cauchy stress is $e\,\mathrm{diag}(\lambda H,\ell/\lambda,\ell/\lambda)$. Holding the lateral dimensions fixed generally calls for lateral forces, even when the imposed displacement is purely axial. At $\ell=0$ the lateral reactions happen to vanish. No independent change of the elastic constants is involved.

Give $y=F_0X+u$ smooth compactly supported incremental placement and velocity in the interior. If a gradient $G$ is used as a field, set $G=Du$ initially. The kinematics $G_t=Dv$ preserve compatibility, so the constraints introduce no fourth propagating branch. For a single plane polarization $p$, take initial displacement proportional to $p f(n\cdot X)$ and velocity proportional to $-c p f'(n\cdot X)$ to launch the positive-direction material wave of speed $c$ with unit normal $n$. This plane preparation idealizes the center of a packet. A cutoff of the displacement gives a compatible localized preparation with a spread of directions. Its polarization and carrier speed approximate the plane result in the narrow-band limit. One may superpose modes to detect their distinct arrival phases. Choosing small amplitudes keeps $J>0$. In a physical material with a microscopic scale the wavelengths must also lie in its continuum regime.

## The compatible wave equation

A useful way to compute the symbol is to give one element the compatible displacement increment $p\otimes n$. Its strain along $F(s)=F_0+s\,p\otimes n$ obeys
\[
 E'(0)=\operatorname{sym}(F_0^\mathsf{T}p\otimes n),\qquad
 E''(0)=|p|^2 n\otimes n .
\]
The energy curvature is
\[
 W''(0)=(n^\mathsf{T}S_0n)|p|^2
         +m|n|^2|F_0^\mathsf{T}p|^2
         +A(p\cdot F_0n)^2 .
\]
The term containing $S_0$ accounts for work from the already loaded state. With $B_0=F_0F_0^\mathsf T$ the acoustic matrix and linear field equation are
\[
 Q(q)=(q^\mathsf{T}S_0q)I+m|q|^2 B_0
           +A(F_0q)(F_0q)^\mathsf T,\qquad
 \rho u_{i,tt}=\widetilde C_{iA jB}\partial_A\partial_Bu_j ,
\quad
 \widetilde C_{iA jB}=\delta_{ij}(S_0)_{AB}
       +m(B_0)_{ij}\delta_{AB}+A(F_0)_{iA}(F_0)_{jB}.
\]
The displayed tensor gives the same compatible second spatial derivatives as $DP(F_0)$. Their contraction against every $q_Aq_B$ agrees, as the rank-one work shows by polarization in $p$. This distinction matters for boundary tractions, which are defined by the original $P$. For unit $n$, the three acoustic eigenvalues have stress units and equal $\rho c^2$. The Fourier equation for $q\ne0$ is $Q(q)p=\rho\omega^2p$. Finite-amplitude corrections from the nonlinear stress enter beyond this linearized equation.

## Admitted interval and experimental time

Set
\[
 L_*=\tfrac12H+m+2A,\qquad
 \epsilon=\min\{\tfrac12,\ m/(2L_*),\ A/(4L_*)\}.
\]
Take $\lambda>0$ and $|d|<\epsilon$. This supplies the explicit two-sided interval $\sqrt{1-\epsilon}<\lambda<\sqrt{1+\epsilon}$ for every fixed $K,m,\rho>0$. To check all normals, use $\|S_0\|\le H|d|/2$, $\|B_0-I\|=|d|$ and
\[
 \|(F_0n)(F_0n)^\mathsf T-n n^\mathsf T\|
 \le |\lambda-1|\,[1+\max(1,\lambda)]\le 2|d|.
\]
Thus $\|Q(n)-(m I+A nn^\mathsf{T})\|\le L_*|d|$. The min–max principle bounds each squared-speed eigenvalue in stiffness units within $L_*|d|$ of its ordered rest value $(m,m,H)$. The lowest exceeds $m/2$ and the upper branch exceeds the next by more than $A/2$. The bounds suffice for branch tracking for both signs of strain. Larger admissible strains may exist.

A local initial-value experiment also needs a field evolution. For each matrix $G$ the symmetric coefficient $\widetilde C$ above satisfies
\[
 G:\widetilde C:G
 \ \ge \big[m\min(1,\lambda^2)-\|S_0\|\big] |G|^2
 \ \ge [m-(m+H/2)|d|]|G|^2>m|G|^2/2 .
\]
The additional term is $A(F_0:G)^2\ge0$. This gives a positive symmetrizer $\mathrm{diag}(\rho I,\widetilde C)$ for $(v,G)$ with $G_t=Dv$ and $\rho v_{i,t}=\widetilde C_{iA jB}\partial_A G_{jB}$. The Fourier modes are oscillators with real frequencies. The integrated linear energy $\tfrac12\int(\rho|v|^2+G:\widetilde C:G)\,dX$ controls solutions and differences from compatible data. Standard Fourier evolution extends this to finite-energy data with uniqueness and continuous dependence (the initial displacement fixes its spatially uniform component). For a unit interface normal the energy flux is $v_i n_A\widetilde C_{iA jB}G_{jB}$. Cauchy–Schwarz in $\widetilde C$ and the upper acoustic bound give $|\mathrm{flux}|\le c_*\,\mathrm{energy\ density}$ with $c_*=\sqrt{(H+L_*\epsilon)/\rho}$. Integration outside an expanding ball bounds the domain of influence. An initially interior packet at distance $D$ from the boundary can be studied for $0<t<D/c_*$ before it reaches the supports.

The smooth quasilinear placement equation has this same symmetric principal representative with $F_0$ replaced by $F$. In a small open neighborhood of this background its symmetrizer stays positive and $\det F$ stays positive. The local Cauchy theorem for smooth symmetric hyperbolic systems then applies, for example to sufficiently small compatible perturbations with $(Du,v)\in H^s(\mathbb R^3)$, $s>5/2$, around the affine solution. Take the nonlinear interval inside its existence and interior domain-of-dependence times, using an upper speed valid for that neighborhood. A finite-time nonlinear solution under these hypotheses does not make the computed infinitesimal speeds exact at finite amplitude. No global existence or nonlinear free-boundary result is used.

## Modes, directions and dilation

For a nonaxial normal write $n=c\,a+s\,b$, $s=\sqrt{1-c^2}>0$, with $b$ the transverse unit vector in the meridional plane, and define $h=a\times b$. Write $\tau=e(\ell+2mc^2)$, $C=m+\tau$, $D_m=md$ and $v=(\lambda c,s)$ in the $(a,b)$ basis. The azimuthal eigenmode has $p=h$ and $\rho c_{\rm SH}^2=C$. The meridional excess over $C I$ is the matrix
\[
 B=D_m\,a a^\mathsf T+A vv^\mathsf T,\quad
 T=D_m+A(\lambda^2c^2+s^2),\quad
 \beta_\pm=\tfrac12\big[T\pm\sqrt{T^2-4 D_m A s^2}\big].
\]
The speeds obey $\rho c_\pm^2=C+\beta_\pm$. The uniform gap identifies $+$ as compression-connected and $-$ as the in-plane shear-connected mode. On $cs\ne0$ an oriented eigenvector may be obtained by normalizing $(A\lambda cs,\ \beta_\pm-D_m-A\lambda^2c^2)$. The overall sign merely reverses the displacement. At rest the upper projector has range $\mathrm{span}(n)$ and the other two modes together have range $n^\perp$. Choosing the meridional plane away from the axis gives the continuations $h$ and $-s a+c b$ of a rest shear basis.

A volume detector at a material element reads the derivative of its occupied volume. For the local plane perturbation with gradient $p\otimes n$,
\[
 \delta J=J_0\,p\cdot w,\qquad J_0=\lambda,\qquad
 w=F_0^{-\mathsf T}n=(c/\lambda)a+s b.
\]
Multiply by the actual scalar profile gradient and displacement amplitude. $\delta J/J_0$ is relative dilation. The SH mode always gives zero. Put $z=-s a+(c/\lambda)b$. It is orthogonal to $w$ and $v\cdot w=1$. Direct substitution gives
\[
 z\cdot B w=-H d\,cs/\lambda .
\]
For an oblique normal at nonzero strain this is nonzero. Consequently neither of the two in-plane eigenvectors can be orthogonal to $w$. Both can register a first-order volume change, with its size and sign given by the projection above. A zero-dilation in-plane preparation then excites a mixture of the slow and fast branches. Material transversality also fails to isolate an oblique in-plane eigenmode. With $z_0=-s a+c b$, $z_0\cdot B n=-(\lambda-1)cs[m(\lambda+1)+A(\lambda c^2+s^2)]$.

| Material direction | Axial compression $d<0$ | Rest $d=0$ | Axial stretch $d>0$ | Polarization and volume |
| --- | --- | --- | --- | --- |
| $n=\pm a$ | $c_-=c_{\rm SH}<c_+$ | Same | Same | The entire transverse plane shares the shear speed and has zero dilation. The axial upper mode dilates. Oriented displacement readouts distinguish two chosen preparations even though their speeds coincide. |
| $n\perp a$ | $c_-<c_{\rm SH}<c_+$ | $c_-=c_{\rm SH}<c_+$ | $c_{\rm SH}<c_-<c_+$ | $p_-=a$, $p_{\rm SH}=a\times n$, $p_+=n$. Both shear modes preserve volume to first order even when their speeds differ. |
| $0<|c|<1$ | $c_-<c_{\rm SH}<c_+$ | $c_-=c_{\rm SH}<c_+$ | $c_{\rm SH}<c_-<c_+$ | Away from rest only SH has zero dilation. At rest both transverse preparations have zero dilation and the longitudinal mode dilates. |

At either axial sense $B$ has eigenvalues $0$ and $D_m+A\lambda^2>0$. On the equator its entries are $D_m$ and $A$, with $D_m<A$. Elsewhere the upper excess is positive since $b\cdot B b=A s^2>0$, while $\beta_-\beta_+=D_m A s^2$. Hence the sign in both nonaxial rows is exact on the whole interval. Rotations around the loading axis preserve all background data and act on the transverse polarization plane there. Off axis the propagation direction also enters, singling out a meridional plane. At rest full spatial rotations restore the degeneracy for every normal.

## Covectors, rays and quadratic factors

The physical wavefront is the level set of $q\cdot X-\omega t$. The same front in the static placement $x=F_0X$ has $k=F_0^{-\mathsf T}q$ and the same $\omega$ and time orientation. Each branch therefore has, for current unit $\hat k$,
\[
 c_{\rm current}(\hat k)=|F_0^\mathsf T\hat k|\,
 c_{\rm ref}\big(F_0^\mathsf T\hat k/|F_0^\mathsf T\hat k|\big).
\]
If the momentum law is expressed per current volume, divide both $\rho$ and $Q(F_0^\mathsf T k)$ by $J_0$. This leaves the same characteristic frequencies. The front-normal speed generally differs from the velocity of a localized packet. On a smooth frequency sheet the latter is $\nabla_q\omega$, transformed by $F_0$ into current coordinates. In anisotropic media this derivative can have a tangential component relative to $q$. The table compares wavefront normals at the same events and makes no ray-tracing claim.

For arbitrary nonzero $q$ let $X_a=(q\cdot a)^2$, $Y=|q-(q\cdot a)a|^2$, $Z=X_a+Y$ and
\[
 U=\rho\omega^2-\big[mZ+e(\ell Z+2m X_a)\big],\qquad
 T_q=D_m Z + A(\lambda^2 X_a+Y).
\]
In the normalization $\det(\rho\omega^2I-Q(q))$, the determinant is
\[
 U\,[U^2-T_q U+D_m A ZY].
\]
Its quadratic SH factor has signature $(+---)$ up to an overall multiplier, because the directional stiffness exceeds $m/2$. At rest the determinant becomes $(\rho\omega^2-mZ)^2(\rho\omega^2-HZ)$, yielding one quadratic cone of multiplicity two for the two independent shear polarizations.

The quartic in brackets cannot supply another real homogeneous quadratic wave sheet at nonzero admitted strain. To see this, its four frequency roots at a given nonzero $q$ are real, nonzero and pairwise distinct by the fixed upper gap and positive speeds. Any real quadratic factor has a constant nonzero coefficient of $\omega^2$, since the leading coefficient of the whole quartic in $\omega$ is constant. The two roots it selects have fixed ranks on the connected direction sphere. Under $q\mapsto -q$ homogeneity sends each selected frequency to its negative. Therefore the pair must be the positive and negative roots from a single speed branch, which precludes an $\omega q$ term. Normalizing the time coefficient makes the spatial quadratic invariant under axial rotations and axial reflection. It must be linear in $X_a,Y$. The axial and equatorial values force $U=D_mY$ for the lower sheet and $U=T_q-D_mY$ for the upper. Substitution of either candidate into the quartic leaves
\[
 -mH d^2 X_aY .
\]
This is strictly negative at every oblique normal for all fixed positive material constants and $d\ne0$. There is no exceptional positive modulus ratio. A real linear factor cannot furnish one of these nowhere-zero frequencies either, since a linear spatial form vanishes somewhere on the sphere. A purely spatial factor would divide the nonzero constant leading coefficient in $\omega$. These observations exhaust nontrivial homogeneous real factorizations of the quartic. The result is invariant under the common invertible covector transformation. Directional contact of sheets along the axis does not extend to a shared quadratic shear cone in that strained state.

## Checks, interpretation and exposure

The companion physical_check.py takes $m=1$, $K=5/3$ in stress units, $\lambda=99/100,101/100$, and tests both prestrains, both axial senses, a transverse normal and oblique normals with either axial sign. It uses the Jacobian of an actual perturbed placement, both transformations of a phase covector, the two zero-volume tests and the residual for proposed quadratic sheets. Run it with the project Python 3 interpreter. The expected output is “10 exact state/direction cases passed for the physical readouts and sheet tests.” The direction-wide classification and the irreducibility claim depend on the algebra above. These sampled cases can expose a sign error or a confusion between $F^\mathsf T$ and $F^{-\mathsf T}$.

Potential falsifiers within the stated model include a nonaxial equal-speed pair at nonzero admitted strain, a genuinely oblique in-plane eigenmode of zero dilation there, or a single quadratic form agreeing with either meridional sheet at both end directions and every oblique direction. A transverse free-contraction loading experiment, a sign reversal of an eigenvector's amplitude or a packet travel-time comparison along unequal ray directions would instead change what is being tested.

This fixed-assumption result belongs to two polarizations of one displacement field. The third branch remains part of the same balance law. The construction supplies material time, a reference frame, two Euclidean metrics, inertia, elasticity and a supported state. Recovering a shared shear cone at a single isotropic state establishes neither stable shared propagation through state changes nor universal coupling or clock calibration. A successor would have to derive, through physically admissible states on an open set, a common Lorentzian factor supporting the required number of independent propagating modes with a well-posed evolution. Its coefficients could change with the state. If a successor restricts which backgrounds occur, its dynamics and support conditions must explain that restriction and preserve it under admissible disturbances. The separate GR benchmark fixes none of these material inputs.

The common physical inputs were source-spec.md (SHA-256 9aaf8de217221dbffd7d869ed1acf29f0a4879c0001efa3a106538f86f1be3de) and question.md (0e628dd6676fff5523c34d244b180fa9b7feee6442509bfbca360906709c2dd8). The versioned science baseline ends in caaa84e2efe0311dfd34c4f9e40a677b65cc9363a48f83fc23628b1992fcf45e. This native first assessment shares the manager's model and effort, the approved study context and the retained rest result. Inherited history also mentioned an axial-only conjecture, requested tests of perpendicular splitting, the possibility of oblique volume mixing, and general local elastodynamics literature. It contained the path, hash and finished status of the other first returns. I did not open their derivations, code or results, or the owner-only plan and TRD, before sealing these equations. No external physical measurement, formal proof assistant or new empirical calibration was used.
