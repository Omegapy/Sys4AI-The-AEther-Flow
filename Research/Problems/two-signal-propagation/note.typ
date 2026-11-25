#set document(title: "Do compression and shear define one cone?", author: (), date: none)
#set page(paper: "us-letter", margin: (x: 0.9in, y: 0.85in), numbering: "1")
#set text(font: "Libertinus Serif", size: 10.8pt, lang: "en")
#set par(leading: 0.58em, spacing: 0.58em)
#set heading(numbering: "1.1")
#show heading.where(level: 1): set text(size: 14pt)
#show raw: set text(font: "DejaVu Sans Mono", size: 8.6pt)
#let traceop = math.op("tr")
#let devop = math.op("dev")
#let symm = math.op("sym")
#let skewop = math.op("skew")
#let divop = math.op("Div")
#let curlop = math.op("curl")
#let gradop = math.op("grad")

#text(size: 10pt)[Æther-Flow research note · Draft · 25 November 2026]
#v(0.15em)
#text(size: 23pt, weight: "bold")[Do compression and shear define one cone?]
#v(0.1em)
#text(size: 13pt)[A local test in an isotropic elastic source]

A body can resist a change of volume and a change of shape. Could pulses that probe these two responses reveal the same local signal geometry? We give one hypothetical Æther-Flow source a material time, Euclidean material slices, positive inertia, and an isotropic stored energy. At homogeneous, unstrained rest the complete disturbance equations give a longitudinal compression mode and two transverse shear polarizations. Their squared speeds differ by $(K+mu/3)/rho$, where $K$ and $mu$ are the positive bulk and shear moduli and $rho$ is the positive reference mass density. This difference excludes a shared characteristic cone in every direction throughout the prescribed family of bulk moduli. It constrains these collective signals in this model. An underlying spacetime metric and the propagation of other fields remain open.

= What occupies a source event <source-law>

The starting Æther-Flow proposal supplies a smooth four-dimensional arena and a placeholder for its evolution. Its general relativity (GR) benchmark supplies a metric separately. Here we extend the source by postulate. On a connected patch $U=(-T,T) times B_R (0)$, the pair $(t,X)$ identifies a material element $X$ at material time $t$. Both probes use the identity map on these same events. Increasing $t$ fixes a common future direction. Its unit is a postulated material time standard. There is no model of an observer's clock in this construction.

The source shift $Phi_"src"^s$ sends a solution history $u(t,X)$ on $I times B$ to $u(t+s,X)$ on $(I-s) times B$, with its other fields shifted together. Autonomy preserves the equations. The maps compose by addition of the time increments and have inverses given by the opposite increments. Thus $s$ uses the existing time coordinate. The spatial slices have a postulated Euclidean metric $h$, flat derivative $D$ and material rest frame. We identify the reference slice with a Euclidean placement space in the relaxed state. These choices make displacement, strain and polarization meaningful. A volume-preserving spatial stretch can preserve a single rest vector and volume while changing $h$, for example by stretching one axis by two and halving another. The model supplies information that the smooth arena and one vector alone cannot select.

In Cartesian material coordinates the placement is $y=X+u(t,X)$ and $F=I+D u$ is its gradient. Here and below $I$ in a matrix expression denotes the identity. In a time-domain expression it denotes an open interval. Spatial and placement indices run from 1 to 3, with repeated indices summed using the declared Euclidean structures. Write $v=partial_t u$ and $E=(F^T F-I)/2$. The strain $E$ measures the change of squared material lengths. Its trace measures linearized volume change and $E_0=devop E=E-(traceop E)I/3$ measures its trace-free part. For two matrices, $A:B$ denotes their Frobenius inner product. The constitutive and inertial postulates give the following energies per unit reference volume.
$ W(F) = K/2 (traceop E)^2 + mu E_0 : E_0, quad T_"kin" = rho/2 v · v. $
Displacement has units of length, $F$ and $E$ are dimensionless, $rho$ has mass per volume units, and $K,mu$ have pressure units. All three parameters are constant and positive. These inputs give one displacement field. A volume-selective preparation or readout uses its divergence at linear order. A transverse pulse has vanishing divergence and a nonzero transverse polarization for a nonzero spatial frequency. A curl readout distinguishes it from a longitudinal disturbance.

= Admission and the full perturbation <linearization>

For a symmetric strain increment $Z$, define $cal(C)Z=K(traceop Z)I+2mu devop Z$. Then $W=E:cal(C)E/2$. Varying $E$ gives $delta E=(F^T delta F+delta F^T F)/2$. Since $cal(C)E$ is symmetric, its contraction with $delta E$ equals $(F cal(C)E):delta F$. Hence the nominal stress is $P(F)=F cal(C)E$. The unforced equation and kinematics are
$ rho partial_t v_i = partial_A P_(i A), quad partial_t u=v, quad F=I+D u. $
Each side of the first equation is force per reference volume. At $u=v=0$ we have $F=I$, $det F=1$, $E=P=0$, and both the acceleration and the stress divergence vanish everywhere. The zero Cauchy data are smooth. Thus the stated source admits an actual state at every event of the patch.

Set $u=epsilon w$ about this state and $G=D w$. The full strain is $epsilon symm G+epsilon^2 G^T G/2$. Therefore $delta F=G$, $delta v=partial_t w$, $delta P=cal(C)(symm G)$. Taking the spatial divergence gives the three-component equation
$ rho partial_t^2 w = mu Delta w + (K+mu/3) gradop (divop w). $ <linear-equation>
In particular, the derivative coupling in the second term acts on the full vector. Its coefficient comes from the trace and trace-free parts of *the same stress*. The strain and stress have no independent initial data. Taking $F-I=D u$ initially propagates this constraint since $partial_t F=D v$. There is no local displacement gauge. Spatially uniform translations describe zero-spatial-frequency motions.

The linear limit has a quantitative scope. Write $H=D u$, $e=symm H$, and $C_("max") = max(3K,2mu)$, the operator norm of $cal(C)$ on symmetric tensors. With the Frobenius norm, expand the exact stress as $(I+H)cal(C)(e+H^T H/2)$. The three terms beyond $cal(C)e$ then give
$ norm(P-cal(C)e) <= C_("max") (3 norm(H)^2/2 + norm(H)^3/2). $
This is an absolute stress bound. Differentiating the three remainder terms bounds each spatial derivative by $C_("max") (3 eta+3 eta^2/2) norm(partial_A H)$ when $norm(H)<=eta$. Small gradients control the truncation, including for nearly canceling leading forces. The background has exactly constant coefficients. A local wave packet must fit inside the homogeneous region and be observed before boundary signals enter. If a realization has microscopic scale $ell$, its continuum interpretation also requires $ell << lambda$, with wavelength $lambda$ much shorter than the distance over which boundaries or background variation matter. The model specifies no measured $ell$ or microscopic dispersion law.

= Which covectors carry a pulse? <physical-cones>

Let $k=-omega "d"t+xi_A "d"X^A$ be a real wavefront normal at an event. Replace derivatives in the linear equation by $-i omega$ and $i xi_A$. Acting on the three polarization amplitudes, the physical symbol is
$ M(k) = (mu abs(xi)^2-rho omega^2) I + (K+mu/3) xi xi^T . $ <acoustic-matrix>
We write $xi$ as a column via $h$. For $xi!=0$, $n=xi/abs(xi)$ is the unit direction. The last matrix annihilates both polarizations perpendicular to $n$ and maps $n$ to $abs(xi)^2 n$. This accounts for every amplitude. Put
$ c_T^2=mu/rho, quad c_L^2=(K+4mu/3)/rho, quad q_j (k)=-omega^2+c_j^2 abs(xi)^2. $
The restriction to the longitudinal line is $rho q_L$. The restriction to its orthogonal plane is $rho q_T$ times the identity in that plane. Consequently $det M=rho^3 q_L q_T^2$. The double shear factor counts two physical polarizations with the same wavefront normals. For $xi=0$ and $omega!=0$, the matrix is invertible. The zero covector is excluded from characteristic sets. The eigenvalue and determinant argument applies to every spatial direction and every event. It uses the coupled principal coefficients, as required when extracting modes from a multi-component field @Barcelo2002.

The probes can excite these branches independently. Choose zero initial displacement and a smooth compactly supported longitudinal velocity $gradop f$ or transverse velocity $curlop A$. Their spatial Fourier polarizations are respectively parallel and perpendicular to $xi$. Choose $f$ or $A$ so the corresponding field is nonzero. The constant-coefficient system preserves these subspaces frequency by frequency. In either subspace the two time frequencies are $omega=plus.minus c_j abs(xi)$. We label the positive-frequency sheet by $-k(partial_t)>0$ for both. Each quadratic has one negative and three positive directions. The unit of $q_j$ is inverse material time squared.

Choose the event $(0,0)$ and a spatial wavenumber $kappa>0$. In an orthonormal material frame the covector
$ k=(-c_T kappa,kappa,0,0) $
obeys $q_T (k)=0$ while $q_L (k)=(K+mu/3)kappa^2/rho>0$. It is on the positive-frequency shear sheet. More generally, simultaneous vanishing would require $(K+mu/3) abs(xi)^2=0$. Positivity forces $xi=0$ and then $omega=0$. Thus the two physical branches have disjoint nonzero characteristic covectors, on either sheet. Each individual branch supplies a conformal cone for the corresponding polarization. A single Lorentzian null cone cannot equal both. A faster outer signal bound for this material would answer a different question.

The comparison survives passive changes of chart because the entire material frame, $h$, the fields, the event map and $k$ transform together. For a smooth invertible change of dependent variables $w=B(x)z$, the highest derivatives multiply $B z$ through their action on $z$. Multiplying the equations by $B^(-1)$ yields a principal matrix $B^(-1) M B$. Derivatives of $B$ give terms of lower differential order. The polarization readouts transform with their fields, and the roots and their physical multiplicities persist. A sector-specific rescaling of the time or space coordinate would identify different source events.

= Why the local evolution exists <cauchy>

The common data surface is $t=0$. Its conormal is noncharacteristic for both modes, and $partial_t$ is their common evolution direction. At rest, the acoustic projectors $n n^T$ and $I-n n^T$ are orthogonal and uniformly bounded in direction. Each Fourier component evolves by the ordinary oscillator equation with squared frequency $c_j^2 abs(xi)^2>0$ for $xi!=0$. At spatial frequency zero it evolves freely. The two-component data per polarization give the complete linear solution. The positive kinetic density and nonnegative strain energy exclude a negative kinetic mode and exponential growth of a nonzero Fourier mode. Rigid motions may carry zero strain.

A local smooth initial-value formulation is also available for the full equations near the chosen rest state. The Hessian of $W$ alone at rest vanishes on infinitesimal rigid rotations. To apply the first-order symmetric-hyperbolic criterion, add the following auxiliary term to the energy used to symmetrize the equations.
$ W_("aux") = W + mu N(H), quad N(H)=((traceop H)^2 - traceop (H^2))/2, quad H=F-I . $
Its stress contribution has entries proportional to $(traceop H)delta_(i A)-H_(A i)$. Its divergence vanishes identically for $H=D u$ by commutation of spatial derivatives. Thus compatible physical motions obey the same force law. At $F=I$, direct differentiation in an arbitrary matrix direction $G$ gives
$ D^2 W_("aux")[G,G] = (K+2mu/3)(traceop G)^2 + mu norm(devop symm G)^2 + mu norm(skewop G)^2. $
The formula follows by splitting $G$ into its symmetric trace, symmetric trace-free, and skew parts in $(traceop G)^2-traceop(G^2)$. It is positive for $G!=0$. The smooth Hessian $B_F=D^2 W_("aux")(F)$ stays positive in a neighborhood of $I$. In variables $(v,F)$, multiply $partial_t F=D v$ by $B_F$. Its spatial coupling to $v$ is the transpose of the coupling of the velocity equation to $F$ because $B_F$ is a Hessian. The coefficient of the time derivative is block diagonal with blocks $rho I$ and $B_F$, both positive. This gives a smooth symmetric-hyperbolic system with $t=0$ as an admissible initial surface @Geroch1996. For smooth data near rest it has a unique local smooth solution with continuous dependence in the usual Sobolev formulation. For example, take $(v,F-I)$ in $H^s (bb(R)^3)$ with integer $s>=3$, starting with compatible gradients. Reconstruct $u$ by $partial_t u=v$. The curl constraint persists, and the gradient initial data ensure $F=I+D u$ at subsequent times. Restriction to the interior domain of dependence provides the local result on $U$. Finite time near rest is the scope of this argument.

= The predeclared change and the control calculations <deformation>

The bulk-modulus family changes the cost of a uniform dilation at fixed shear resistance. The source specification selected $K=b K_(∗)$ with fixed $rho,mu,K_(∗)>0$, $1/2<=b<=2$, and base $b=1$. Each $b$ selects a different constitutive law. At the same proposed rest configuration, $E=0$ gives $P=0$ for every $b$, and the same zero data work. The positive factors in the local evolution check persist. The certificate covector stays fixed because $c_T$ is fixed. Its longitudinal value now reads
$ q_L (k) = ((b K_(∗)+mu/3)/rho) kappa^2 > 0 . $
This proves a mismatch throughout the admitted family. Isotropy protects the degeneracy *within* the shear plane. Cone equality between compression and shear would require $K=-mu/3$, outside the independently declared positive-energy class. Altering that premise would change physical stability under uniform dilation.

As a control on the comparison, consider the independent review's Hermitian trial matrix in dimensionless coordinates.
$ A_a (k) = mat(k_0+k_3, a k_1-i k_2; a k_1+i k_2, k_0-k_3). $
The product of its off-diagonal entries is $a^2 k_1^2+k_2^2$. Thus $-det A_a=-k_0^2+a^2 k_1^2+k_2^2+k_3^2$. Two copies with $a=1$ agree on all covectors. A second copy with $a>0$, $a!=1$, gives $a^2-1$ at $(1,1,0,0)$ where the first gives zero. The trial confirms the comparison detects either outcome. The Hermitian operator already contains geometric information @Fang2015. The physical certificate above instead comes from differentiating the elastic energy and resolving all polarizations of one admitted displacement field.

= Physical scope and next question <scope>

The result is a scoped obstruction to a shared *effective characteristic cone* for these two probes at unstrained rest in the frozen family. The elementary material response responsible for it is the positive cost of both dilation and shear. The construction already borrows a Euclidean geometry on slices, a material time, a rest frame and a constitutive law. Whether any of these ingredients follows from a more primitive Æther-Flow source is open. The relation between both probes and any underlying spacetime metric, including one with other characteristic signals, also remains open.

The proposed interval-scale calculation requires an already common conformal class. The elastic fields supply no such two-sector class on this branch. Reference spatial volume, mass per reference volume and the material-time parameter specify the model's units. An interpretation of their product as an independently calibrated physical spacetime volume would require a separate law or measurement. No assumption about free fall, physical clock ticks or Einstein dynamics enters the calculation. Measured arrival times and microscopic front speeds would require both a realization and a detector model.

*Next question.* At a small, homogeneous uniaxial prestrain of this same stored energy, do the two transverse polarizations still share a characteristic cone for every direction?

#text(size: 9pt)[This is a one-part research draft. Read the source assumptions in #raw("source-spec.md") and reproduce the algebra with #raw("verify.py"). The companion #raw("verification.md") identifies each check and the historical formal obligations. The project’s AI research workflow prepared the argument and code. Local scientific and delivery reviews have their own versioned records.]
#bibliography("references.bib", style: "apa", title: [References])
