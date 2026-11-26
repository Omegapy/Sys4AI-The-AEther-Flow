#set document(title: "Mathematical comparison of the two elastic wave calculations")
#set page(paper: "us-letter", margin: (x:20mm,y:17mm), numbering:"1")
#set text(size:11pt, font:"Libertinus Serif", lang:"en")
#set par(leading:0.55em)
#let tr = math.op("tr")
#let diag = math.op("diag")
#let cof = math.op("cof")
#let sym = math.op("sym")
#text(size:20pt, weight:"bold")[Mathematical comparison of the two elastic wave calculations]
#v(3pt)
#emph[Energy assessor · First comparison of the eight-page qualified candidate]
#v(5pt)

The nominal-stress derivation and the independent energy-curvature derivation give the same three-component acoustic tensor for each frozen law. The candidate’s open-domain estimate, admissibility argument, controls and geometric limit survive comparison. The analytical verdict applies to the exact primary source and PDF identified in the accompanying comparison record.

= Why the tensors agree

For $H=p⊗xi$, the determinant has affine dependence on the scalar amplitude of $H$. Multilinearity of the columns proves this directly. The volume part of the energy curvature therefore contributes $g''(J)(p⋅(cof F)xi)^2$. In the candidate’s stress route the two terms in $D(cof F)[H]xi$ cancel. Polarizing the energy term in $p$ produces exactly the stress-derived rank-one term. The quadratic stretch energy produces $mu |xi|^2 I$. These identities cover every nonzero material covector, on all positive-determinant states where the elastic derivatives exist. The spectral and dynamical interpretations use the narrower admitted region on candidate page 4.

For the Green-strain control write $a=K+mu/3$, $S=2mu E+(K-2mu/3)(tr E)I$. Along the same perturbation $E$ has linear coefficient $sym((F^top p)⊗xi)$ and second derivative $|p|^2xi⊗xi$. Pairing the latter with $S$ retains prestress. The entire quadratic form is
$
 |p|^2 xi^top S xi+mu |xi|^2 |F^top p|^2+a(p⋅F xi)^2 .
$
Its polarization recovers both diagonal and off-diagonal entries of the primary formula on page 2. The rank-one determinant expansion in a principal basis of $B=F F^top$ recovers the characteristic cubic on page 3, including repeated diagonal entries. The repeated additive shear factor acts on the whole current transverse plane. The third branch remains distinct.

= Independent exact replay

I ran the preserved programs on identical rational inputs. I compared the true nine-by-nine Hessian from the stress derivative to every polarized entry of the energy curvature, before contracting a single wave normal. The constitutive variants were the two original laws, mixtures with fractions $1/1024$ and $1/3$, and the quartic volume perturbation with unit coefficient. For $(K,mu)$ I used $(1/12,1),(2/3,1),(1,1),(11,3)$ to exercise negative, zero and positive $K-2mu/3$. The six gradients comprise the five candidate controls and one general nonsymmetric perturbation. All 24 parameter–state pairs passed the candidate’s full Frobenius certificate and $g''(J)>a/2$.

All 9,720 Hessian entries agreed across 120 full tangents. I also compared 720 material three-by-three matrices using the three Cartesian covectors and their three pairwise sums. For each fixed law, parameter pair and state, these six evaluations determine every homogeneous quadratic entry in $xi$. Two additional oblique unit current normals gave 240 complete spatial matrix and density checks. I formed $P_T=I-n n^top$ for each additive material and recovered its scalar action. The full-state and all-direction conclusions rely on the analytic identities. The calculator uses exact rational evaluation of analytically differentiated logarithms.

#pagebreak()
= The domain, evolution and physical controls

Both solutions augment the energy by $mu det F$ up to affine terms. The difference between their affine terms has no Hessian. The compatible bulk equations are identical by the Piola identity. Both obtain the same resting symmetrizer
$
 H:cal(A)_*H=mu norm(H)^2+(K+mu/3)(tr H)^2 .
$
The energy return used an absolute row-sum bound. The primary uses a Frobenius bound. Either bounds the Euclidean operator norm on the nine-component Hessian. Continuity gives an open neighborhood of rest for each positive parameter triple. Convexity extends the endpoint estimates throughout the given mixing intervals. The strict rank-one estimate and eigenvalue variation then bound every acoustic stiffness away from zero and separate the upper branch. Determinant augmentation supplies the positive full time matrix for the quasilinear symmetric-hyperbolic Cauchy system. For the stated compactly supported perturbations, integer $m≥3$ exceeds the three-dimensional threshold $1+3/2$. Integrating the gradient equation preserves compatibility. Short-time Sobolev continuity keeps a positive determinant before any boundary influence. Physical tractions on page 2 use the original energies.

I checked the connected paths in the page 8 appendix. Cofactor derivatives are bilinear cross-product sums, giving $norm(D C_F-D C_I)_"op"≤2 norm(F-I)_"F"$. On each listed path both $F-I$ and $C-I$ have Frobenius norm at most $3epsilon/2$. The bounds for $g''-a$ and $g'+1$ on $|J-1|≤epsilon$ use the log derivatives and the quartic endpoints. In nine dimensions the conversion from operator to Frobenius norm costs at most three. The two intermediate estimates $15epsilon$ and $19epsilon$ give $57/256<1/4$. This path certificate is stronger than checking only the five endpoints. My independent energy route reproduced their greatest squared endpoint defect, $72352169/38654705664$.

The common eigenvectors for the signed mixture check are $e_1,e_3$ when $F=diag(s,1,1)$ and $xi=e_2$. The reproduced speed differences in extension and compression are $513/67108864$ and $-511/67108864$. The pure volume change at the same extension gives longitudinal shift $198147/1073741824$ and zero transverse shift. The oblique simple-shear stiffness, Doppler term and both adverse controls also agreed. Orientation-sensitive displacement and volume readouts on page 5 follow from the same event and determinant variation.

= Geometry and remaining scope

I checked $xi=F^top k$, $omega_R=omega-v⋅k$ and $rho_c=rho_0/J$ against the two frequency polynomials. Pullback by an invertible compatible spacetime placement keeps the reference representative flat even when its lab components vary. Comparing opposite unit null directions fixes any second metric to a positive conformal multiple after signature is fixed. The factor $Omega^4$ for a four-volume density and the candidate’s scalar curvature $12/L^2$ for $Omega=L/T$ agree with direct substitution. A varying scale can change Ricci curvature while preserving zero Weyl curvature.

The scientific candidate passes this mathematical comparison. No mandatory scientific correction arose. The next physical question remains how an independent field could acquire the same cone and how a source could support nonzero Weyl curvature. The final publication packet still needs its own reproducible calculator, explicit route from the note to the checks and version-specific reviews, and the final reader and delivery evidence.
