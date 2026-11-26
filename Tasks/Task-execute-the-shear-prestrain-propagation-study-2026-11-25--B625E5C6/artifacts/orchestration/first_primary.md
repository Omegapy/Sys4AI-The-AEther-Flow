# Two shear polarizations on a supported elastic patch

**Primary scientific candidate · nominal-stress derivation · first return**

An infinitesimal wave has one shear polarization perpendicular to the stretch axis and the wave normal. The second shear-connected polarization lies in the plane they span. At rest the shear speeds agree for every normal. At any nonzero admitted strain they agree only for propagation along the stretch axis, in either sense. At every other normal the in-plane shear travels faster in extension and slower in compression. The out-of-plane sheet is a metric cone. The in-plane shear and compression sheets together form an irreducible quartic at nonzero strain. These conclusions concern a single displacement field with a supplied material clock.

## Source, loading and comparison

Reference coordinates \(X^A\) and placement coordinates \(y^i\) are oriented and Euclidean, with a chosen relaxed identification. The common event is \((t,X)\), with future increasing \(t\). Both probes use the same positive bulk modulus \(K\), shear modulus \(\mu\) and reference density \(\rho\). Define
\[
 \ell=K-2\mu/3,\qquad a=\ell+\mu=K+\mu/3>0,\qquad L=a+\mu=K+4\mu/3>0 .
\]
Here \(\ell\) can be negative or zero. \(K,\mu,\ell,a,L\) have units of stress. For \(F=\partial_Xy\), \(J=\det F>0\), \(E=(F^TF-I)/2\), the energy per unit reference volume is
\[
 W=\tfrac12 K(\operatorname{tr}E)^2+\mu|\operatorname{dev}E|^2
   =\tfrac12\ell(\operatorname{tr}E)^2+\mu E:E .
\]
The kinetic term is \(\rho|\partial_t y|^2/2\). Stress divided by density has units of squared speed in length squared per material time squared. Changing the dimensionless stretch \(\lambda>0\) leaves these coefficients and the event identification fixed.

Put \(e=(\lambda^2-1)/2,\ d=2e\), and \(F_0=\operatorname{diag}(\lambda,1,1)\). Prescribe \(y=F_0X\) at the boundary of a body, and study its interior before a disturbance reaches the supports. The affine map is compatible, \(J_0=\lambda\), and \(v_0=0\). The second and first Piola stresses are
\[
 S=\ell\operatorname{tr}E\,I+2\mu E,\qquad P=FS,\qquad
 S_0=e\,\operatorname{diag}(L,\ell,\ell),\qquad
 P_0=e\,\operatorname{diag}(\lambda L,\ell,\ell).
\]
Thus \(\operatorname{Div}_X P_0=0\), with surface force per reference area \(P_0N\) on a face of reference normal \(N\). The supports can supply the lateral reactions required to hold both lateral stretches at one. A uniaxial stress test with free lateral faces generally gives a different state. The constant stressed body is a stationary solution for both strain signs. Its stability for the wave experiment requires a separate argument.

## Differentiating the field equation

The source momentum law is \(\rho\,\partial_t^2 y_i=\partial_A P_{iA}\). Set \(y=F_0X+u,\ H=\partial_Xu\). Compatible initial gradients satisfy \(\partial_BH_{iA}=\partial_AH_{iB}\), which propagates when \(\partial_tH=\nabla v\). Differentiating the nominal stress gives
\[
 \delta P=H S_0+F_0\{\ell\,\operatorname{tr}(F_0^T H)I+
          \mu(F_0^T H+H^T F_0)\},\qquad
 \rho\,u_{tt}=\operatorname{Div}_X\delta P .
\]
For \(u=p\exp i(k\cdot X-\omega t)\) with \(k\ne0\), the three-component physical equation is \(Q(k)p=\rho\omega^2p\), where
\[
 Q(k)=(k^TS_0k)I+\mu|k|^2F_0F_0^T+a(F_0k)(F_0k)^T. \tag{1}
\]
The first term comes from the prestress and affects absolute speeds. The amplitudes \(p\) live in placement space. All three components remain in (1). For each positive eigenvalue, \(u=p f(k\cdot X-\omega t)\) with a smooth scalar profile \(f\) is a compatible linear pulse. Restricting its domain of dependence to the interior gives a local preparation for that polarization.

## One stable interval and a local initial-value experiment

Let \(C_*=\max(3K,2\mu)\), \(M=L/2+3C_*\), \(m=\min(\mu,a)\), and take
\[
 \varepsilon=\min\{1/2,m/(4M)\},\qquad
 \sqrt{1-\varepsilon}<\lambda<\sqrt{1+\varepsilon}. \tag{2}
\]
This sufficient interval is nonempty on both sides of one for any fixed positive constants. The proof is uniform in orientation.

Write \(U_F=\operatorname{sym}(F^TH)\) and \(C U=\ell\operatorname{tr}(U)I+2\mu U\) on symmetric matrices. Its operator norm is \(C_*\). Differentiation yields \(D^2W(F)[H,H]=S:(H^TH)+U_F:C U_F\). At \(F_0\), \(\|S_0\|_{\rm op}\le L|d|/2\), \(|U_{F_0}-U_I|\le|\lambda-1|\,|H|\le |d|\,|H|\), and \(|U_{F_0}|+|U_I|\le3|H|\). Consequently the quadratic forms \(D^2W(F_0)\) and \(D^2W(I)\) differ by at most \(M|d||H|^2\). For \(H=p\otimes n,\ |n|=1\), this gives \(\|Q(n)-Q_I(n)\|_{\rm op}\le M|d|<m/4\). At rest \(Q_I(n)=\mu I+a nn^T\). The ordered eigenvalues at every admitted state comprise two in \((\mu-m/4,\mu+m/4)\) and one in \((L-m/4,L+m/4)\). Thus \(Q(k)\succeq(3\mu/4)|k|^2I\), with compression-to-shear gap greater than \(a|k|^2/2\). The smaller in-plane eigenvalue can be followed unambiguously as shear-connected on (2).

For linear data, the Fourier oscillators \(\rho\widehat u_{tt}+Q(k)\widehat u=0\) conserve \(\rho|\partial_t\widehat u|^2+\widehat u^*Q(k)\widehat u\). The upper spectral bound and uniform coercivity control \(v\) and \(\nabla u\) in \(H^s\). The zero-frequency translation solves \(\widehat u_{tt}=0\) at \(k=0\). This establishes a genuine evolution for compatible displacements, including at double eigenvalues, where the symmetric symbol remains diagonalizable.

A local nonlinear realization can also be justified. Use \(\widetilde W=W+\mu\operatorname{tr}\operatorname{cof}F\) as an auxiliary energy for the Cauchy equations. In the fixed coordinates \(\operatorname{tr}\operatorname{cof}F=[(\operatorname{tr}F)^2-\operatorname{tr}(F^2)]/2\). Its first derivative is \((\operatorname{tr}F)I-F^T\), whose reference divergence is zero on a gradient. Its constant Hessian vanishes on rank-one rays. The physical imposed reactions still use \(P_0\). At rest \(D^2\widetilde W(I)[H,H]=\mu|H|^2+a(\operatorname{tr}H)^2\). The same perturbation bound gives \(D^2\widetilde W(F_0)\succeq(3\mu/4)I\) on all matrices. Each admitted \(F_0\) consequently has a neighborhood with positive Hessian and \(J>0\).

The first-order equations in \((F,v)\) have positive time matrix \(\operatorname{diag}(D^2\widetilde W,\rho I)\) after multiplying \(F_t-\nabla v=0\) by the Hessian. The spatial blocks are symmetric because the momentum flux uses the same Hessian, and the gradient constraint propagates. The classical symmetric-hyperbolic local Cauchy theorem gives a unique local solution for compatible sufficiently small perturbation data \((\nabla u_0,v_0)\in H^s(\mathbb R^3)\), integer \(s\ge3\), near the affine state. A finite Cauchy neighborhood suffices. For the linearized experiment, take a time shorter than the reference distance to a support divided by \(\sqrt{(L+m/4)/\rho}\), using finite propagation for the symmetrized system. The nonlinear local neighborhood has its own finite-speed bound and lifetime. The speeds derived here are exact for infinitesimal disturbances at the chosen fixed background.

## Modes, polarization and geometric volume

Put \(r=k_1^2,\ t_\perp=k_2^2+k_3^2,\ h=r+t_\perp>0,\ b=\mu d\), and define
\[
 q=\mu h+\tfrac d2(\ell h+2\mu r),\quad
 T=bh+a(\lambda^2r+t_\perp),\quad
 D=T^2-4ab h t_\perp,\qquad t_\pm=(T\pm\sqrt D)/2. \tag{3}
\]
Use the plane axes \(e_1,e_r\), where \(e_r=k_\perp/|k_\perp|\) when \(t_\perp>0\), and \(e_\phi=e_1\times e_r\). On \(e_\phi\), (1) is multiplication by \(q\). On the plane the addition to \(qI\) is
\[
 H_2=\begin{pmatrix}
 bh+a\lambda^2r&a\lambda k_1\sqrt{t_\perp}\\
 a\lambda k_1\sqrt{t_\perp}&a t_\perp
 \end{pmatrix},\qquad
 \operatorname{tr}H_2=T,\quad \det H_2=ab h t_\perp. \tag{4}
\]
The squared material phase speeds are \(q/(\rho h)\), \((q+t_-)/(\rho h)\), and \((q+t_+)/(\rho h)\), for the azimuthal shear, in-plane shear, and compression-connected branches, respectively. Continuity from rest and the gap above keep \(q\) in the shear band, with \(q+t_+\) in the compression band and \(t_+>0\). At oblique normals the in-plane eigenspaces are the ranges of the orthogonal projectors \(\Pi_\pm=(H_2-t_\mp I)/(t_\pm-t_\mp)\). A representative vector for each is \((H_{12},\,t_\pm-H_{11})\). As \(d\to0\) these approach the line along \(k\) and the line in the plane perpendicular to \(k\), respectively, for the upper and lower branch. The azimuthal direction gives the other resting shear. At an axial normal every basis of the transverse plane is admissible.

The geometric volume variation is \(\delta J=J_0\operatorname{tr}(F_0^{-1}\nabla u)\). A polarized pulse has \(\delta J/J_0=f'|k|\,m_x\cdot p\), where \(m_x=(c/\lambda,s_\theta,0)\), \(c=k_1/|k|\), \(s_\theta=|k_\perp|/|k|\) in the above frame. It vanishes identically on \(e_\phi\). After removing \(f'|k|\), the squared amplitude for either unit in-plane polarization is \(m_x^T\Pi_\pm m_x\). Put \(u_\perp=(-s_\theta,c/\lambda)\). Equation (4) gives
\[
 u_\perp^T H_2m_x=-Ldh\,c s_\theta/\lambda. \tag{5}
\]
Thus neither in-plane eigenpolarization is exactly isochoric at any oblique nonrest normal. A zero-volume in-plane displacement there generally excites both in-plane modes. They can instead be selected by preparing their eigenpolarizations and measuring the resolved displacement. A dilation signal in the shear-connected branch is thus physically possible. Exact reference-normal transversality also fails there: for \(n=(c,s_\theta)\), \((-s_\theta,c) H_2n=-h(\lambda-1)c s_\theta[\mu(\lambda+1)+a(\lambda c^2+s_\theta^2)]\).

| State and reference normal | Azimuthal shear | In-plane shear | Compression-connected | Shear speeds |
|---|---|---|---|---|
| Rest, every normal | Any two independent vectors in \(n^\perp\), zero dilation | Same transverse eigenspace | \(p=n\), nonzero dilation | Equal |
| Either nonrest strain, \(n=\pm e_1\) | Any two independent vectors in \(e_1^\perp\), zero dilation | Same transverse eigenspace | \(p=e_1\), nonzero dilation | Equal |
| Extension, \(c=0\) | \(p=e_\phi\), zero dilation | \(p=e_1\), zero dilation | \(p=e_r\), nonzero dilation | In-plane faster |
| Compression, \(c=0\) | \(p=e_\phi\), zero dilation | \(p=e_1\), zero dilation | \(p=e_r\), nonzero dilation | In-plane slower |
| Extension, \(0<c^2<1\) | \(p=e_\phi\), zero dilation | \(\operatorname{ran}\Pi_-\), nonzero dilation | \(\operatorname{ran}\Pi_+\), nonzero dilation | In-plane faster |
| Compression, \(0<c^2<1\) | \(p=e_\phi\), zero dilation | \(\operatorname{ran}\Pi_-\), nonzero dilation | \(\operatorname{ran}\Pi_+\), nonzero dilation | In-plane slower |

At the equator the in-plane roots are \(b h,a h\), in order since (2) ensures \(b<a\). At the axis they are \(0,(a+Ld)h\), with \(a+Ld>0\). For every direction \(t_-t_+=ab h t_\perp\) and \(t_+>0\). The sign of in-plane shear minus azimuthal shear, in squared speed or speed, is therefore the sign of \(d t_\perp\). This proves the table across the entire sphere. At strain zero the isotropic law has rotations about every normal. Axial strain leaves rotations about its own axis; for an axial normal they preserve the transverse plane and force a double shear eigenvalue. For nonaxial normals the root product rules out accidental coincidence.

## Current coordinates and wavefronts

The same background map \(x=F_0X\) carries both probes. Phase invariance \(k\cdot X-\omega t=\kappa\cdot x-\omega t\) gives \(\kappa=F_0^{-T}k\). Both use the same \(\omega\) and positive-frequency convention. For fixed reference unit normal \(n\), the current unit normal is \(N=F_0^{-T}n/|F_0^{-T}n|\), and each current phase speed equals its reference speed divided by the same positive \(|F_0^{-T}n|\). This bijection preserves the table, including both axial senses and the equator. If momentum is expressed per current volume the mass density is \(\rho/J_0\) and the symbol is transformed and rescaled consistently. Substituting \(k=F_0^T\kappa\) in (1) gives the same characteristic covectors. The trajectory of a narrow packet, where applicable on a smooth sheet, has group velocity \(\nabla_k\omega\), which need not parallel \(k\). The corresponding current group velocity is \(F_0\nabla_k\omega\). The comparison above measures phase fronts without requiring a ray construction.

## Covector factorization

Put \(z=\rho\omega^2\). The complete physical determinant is
\[
 \det(zI-Q(k))=(z-q)\{(z-q)^2-T(z-q)+ab h t_\perp\}. \tag{6}
\]
At rest it is \((z-\mu h)^2(z-Lh)\), with two shear polarizations of one Lorentzian co-cone and one compression polarization of a distinct Lorentzian co-cone. For every strain in (2) the azimuthal sheet is the null cone of
\[
 -\rho\omega^2+(\mu+Ld/2)k_1^2+(\mu+\ell d/2)(k_2^2+k_3^2).
\]
The acoustic bound proves both spatial coefficients positive. The cone determines a conformal class, without fixing an interval scale or producing a space-time observer.

At nonzero \(d\) neither in-plane sheet has a Lorentzian quadratic description. Write \(A=a+Ld,\ B=a-b\), both positive on (2). Expanding (3) gives
\[
 D=[A r+B t_\perp]^2+4\mu L d^2r t_\perp . \tag{7}
\]
It cannot be the square of a linear form in \(r,t_\perp\). The pure-square coefficients fix the magnitudes of its two coefficients at \(A,B\), while the mixed coefficient strictly exceeds \(2AB\). A Lorentzian quadratic describing either full sheet, including \(\pm\omega\), can be normalized to have unit \(\omega^2\) coefficient, since the pure temporal covector is never characteristic. The paired frequencies force the time-space cross terms to vanish. Axial rotation symmetry then makes squared frequency a linear form in \(r,t_\perp\). Equations (3) and (7) exclude this possibility for either branch.

One can also rule out tilted factors that would pair different forward and backward branches. Normalize the quartic in (6) to be monic in \(\omega\). A factor independent of \(\omega\) must divide its constant leading coefficient. A real homogeneous linear factor \(\omega-v\cdot k\) would give zero frequency at a nonzero \(k\perp v\), contrary to positivity. A remaining proper decomposition would consist of two monic homogeneous quadratics. The connected group of axial rotations acts on their finite set of normalized irreducible factors and hence fixes each. Each has the form \(\omega^2+\beta k_1\omega+C(r,t_\perp)\) with \(C\) linear. The vanishing cubic-in-time coefficient forces opposite \(\beta\)'s. The vanishing linear-in-time coefficient then forces \(\beta=0\) or identical \(C\)'s. In the latter case the quartic on \(k_1=0\) would be a perfect square although its in-plane roots \(q+bh\) and \(q+ah\) are distinct. With \(\beta=0\) the discriminant would be a square, already excluded by (7). Thus the quartic is irreducible over the real polynomial covectors at every nonrest state in (2). An invertible common coordinate change preserves factorization and signature. The azimuthal and in-plane shear sheets meet along the axial directions; there is no repeated Lorentzian factor at these strains. The argument includes \(\ell=0\).

## Physical consequence and limits

The moduli, energy and measuring clock were held fixed. The change of state alone splits two polarizations of one field on every nonaxial normal. Resting shear agreement in this example therefore fails to supply a common propagation geometry on a neighborhood of source states. The compression-connected branch remains observable and is already distinct at rest. A successor seeking universal coupling would need a physically motivated common Lorentzian factor with the requisite independent modes or sectors at each background on an open set, and well-posed evolution there. Its common metric could vary with the state. Restricting backgrounds to an exceptional family would require dynamics that admits, selects and preserves that restriction under the relevant perturbations. Material time and Euclidean spaces entered as inputs. Independent matter coupling, clock calibration and Einstein dynamics remain separate targets.

## Exact checks and first-return provenance

The accompanying *nominal_check.py* evaluates \(P(F)\) itself at rational increments and differentiates its cubic exactly. For three positive laws (covering \(\ell<0,\ell=0,\ell>0\)), three strains and seven normals it checks (1), (6), (7), the axial and transverse limits, the oblique eigenvector's characteristic residual, and volume and coordinate identities. The two nonrest stretches \(401/400\) and \(400/401\) are inside (2) for each tested law. All 63 cases passed under the project's Python interpreter. They check the formula implementation. Equations (1)–(7) and the estimates prove the claims over the sphere, all fixed positive coefficients and the stated interval. This nominal check is distinct from the mathematical assessor's requested second variation. No formal checker, nonlinear simulation or wave experiment was used.

The frozen source and question hashes are respectively \(\mathtt{9aaf8de217221dbffd7d869ed1acf29f0a4879c0001efa3a106538f86f1be3de}\) and \(\mathtt{0e628dd6676fff5523c34d244b180fa9b7feee6442509bfbca360906709c2dd8}\). The file *inputs.json* records the role, writing and source versions. The full-history fork shared the parent model, reasoning effort and project context. Inherited planning language included an axial-only hypothesis, anticipated quadratic-factor tests, perpendicular splitting checks and a caution about oblique dilation. These expectations could influence what was tested first. The neutral question supplied no candidate matrix or solution. I saw no new sibling derivations and did not open the full TRD or plan in this assignment before sealing this version.
