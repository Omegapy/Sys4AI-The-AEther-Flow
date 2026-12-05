#set document(title: "Which optical postulate selects Maxwell’s law?", author: "Project Director")
#set page(paper: "us-letter", margin: (x: 0.86in, y: 0.75in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt)
#set par(leading: 0.59em)
#set heading(numbering: none)
#text(size: 21pt, weight: "bold")[Which optical postulate selects Maxwell’s law?]
#parbreak()
#text(size: 10pt)[Æther-Flow GR recovery programme · Preliminary constitutive selection argument]

Knowing how light propagates on purely magnetic backgrounds leaves some nonlinear optical laws indistinguishable. What stronger physical input would determine the electromagnetic action on the weak branch? Suppose two independent polarizations propagate on the metric cone on every sufficiently weak parallel electric and magnetic background. In a restricted class this fixes the Maxwell action up to a constant and a topological term. De Melo, Medeiros and Pompeia obtained the exact shared-metric-cone result from effective metrics. Here a transverse two-polarization calculation also bounds the action curvature when the squared speeds differ slightly from one. #link("https://arxiv.org/pdf/1407.0567")[De Melo, Medeiros and Pompeia, §3.]

= A physical two-dimensional test
Assume a local metric-side action $sqrt(-det g) L(X,Y)$, twice continuously differentiable on a connected disk about zero. Fix $X=(B^2-E^2)/2$, $Y=E dot B$ with a chosen orientation, and $k=-L_X>0$. Dependence on field derivatives, matter, connection curvature and additional optical degrees of freedom is outside this class. Work in an orthonormal frame at the event with both background fields along $z$. Examine a plane disturbance along $x$ with positive phase speed $c$ relative to the metric. Scale the spatial wave number to one and use transverse potential amplitudes $a=(a_y,a_z)$. The field variations are $delta E_perp=c(a_y,a_z)$ and $delta B_perp=(-a_z,a_y)$. Electric Gauss gives $delta E_x=0$, since the longitudinal electric coefficient is $k$. The magnetic constraint gives $delta B_x=0$.

Let $H$ be the Hessian of $L$ in the two invariants and define
$ M=mat(B,-E;E,B), quad D=op("diag")(1,c), quad Q=M^T H M. $
The two first invariant variations form the vector $M D a$. The second variation from $L_Y$ vanishes for this wave and the $L_X$ term is $k(c^2-1) abs(a)^2$. Conjugating the physical principal matrix by $D^(-1)$ gives the symmetric matrix
$ P(w)=Q+k op("diag") lr((w-1,1-1/w)), quad w=c^2>0. $
A zero eigenvalue corresponds to a physical polarization. In particular $P(1)=Q$, and $M^T M=(E^2+B^2) bb(1)_2$. At a nonzero background $M$ is invertible. Two independent metric-speed polarizations give $Q=0$, hence $H=0$.

Every weak invariant pair has a parallel-field representative. With $r=sqrt(X^2+Y^2)$ choose $B^2=r+X$ and $E^2=r-X$, fixing signs so $E B=Y$. Continuity covers the origin. On the disk the action is $L=L(0,0)+a_0 X+b_0 Y$. Fixing the linear normalization selects $a_0=-lambda$. A constant shifts the gravitating vacuum energy and must be calibrated. The $Y$ contribution is a metric-independent topological density with constant coefficient. Imposing parity on the density sets that coefficient to zero.

#pagebreak()
= What finite precision can constrain
The derivative of $P(w)$ is the positive definite matrix $k op("diag") lr((1,1/w^2))$. Its two ordered eigenvalues are strictly increasing. If each crosses zero at a squared speed between $1-delta$ and $1+delta$, with $0<=delta<1$, both are nonpositive at the lower end and nonnegative at the upper. This gives the quadratic-form inequalities
$ -k delta op("diag") lr((1,1/(1+delta))) ≼ Q ≼ k delta op("diag") lr((1,1/(1-delta))). $
The operator norm therefore satisfies
$ norm(H)_(op) = frac(norm(Q)_(op),E^2+B^2) <= frac(k delta,2r(1-delta)). $
Both modes, a nonzero invariant radius and a bound on their departure from the metric speed enter this inference. The nonzero fields with vanishing invariants are unnecessary for the test.

For a calibrated entire disk $r<=r_0$, suppose $k<=k_"max"$ and the observed or postulated bound on squared-speed errors is $delta(r)<=epsilon r/r_0$ for $0<=epsilon<1$. The Hessian bound is then uniform up to the origin. Integrating Taylor’s formula on each radius yields
$ abs(L(X,Y)-L(0,0)-nabla L(0,0) dot (X,Y)) <= frac(k_"max" epsilon r^2,4 r_0 (1-epsilon)). $
This is an error bound on the constitutive action under the stated uniform speed and kinetic assumptions. It requires measurements or postulates across an open two-invariant domain. A few measured rays or purely magnetic data do not supply that input.

For $L=-X+Y^2/2$, take $E=B=1/8$. The physical squared speeds are one and $63/65$. On the pure magnetic sample $B=1/8$, $E=0$, they are one and $64/65$ and the upper matrix-norm bound is attained. A term proportional to $Y^4$ instead has vanishing first and second variations on every purely magnetic background. It can evade all of those optical tests while changing mixed-field responses.

= Relation to the affine theory
On the declared minimally coupled metric-side branch, sufficiently small parallel electric and magnetic fields can be assigned on a local homogeneous dust slice. The Poynting vector vanishes there. Positive dust can supply positive total normal energy, and isotropic initial expansion satisfies the Hamiltonian constraint. The Maxwell electric displacement is locally invertible near the normalized vacuum. Flux conservation and the spatial Einstein equations then give short-time homogeneous evolutions on the regular branch. The cone test is a local principal test at an event in those preparations. It posits access to both field invariants and a prior operational metric. The bare flow proposal does not supply these postulates. This is a prospective interpretation and selection control. The magnetic-compression study has its own narrower optical comparison.
