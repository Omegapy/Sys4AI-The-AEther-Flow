#set document(title: "A dust flow that a global oscillator cannot represent", author: "Project Director")
#set page(paper: "us-letter", margin: (x: 0.87in, y: 0.73in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt)
#set par(leading: 0.56em)
#set heading(numbering: none)
#text(size: 21pt, weight: "bold")[A dust flow that a global oscillator cannot represent]
#parbreak()
#text(size: 10pt)[Æther-Flow GR recovery programme · Preliminary calculation for independent review]

The affine oscillator can describe rotating dust locally when its amplitude may vary between particles. Does a single global set of oscillator fields cover the entire dust flow? On a closed spatial slice its current equation forces the integrated helicity to vanish. Smooth, positive-density Einstein dust can violate this condition.

= The current equation on a closed slice
Let $B$ be the pullback of the covariant dust velocity to a closed oriented spatial slice. The regular incremental law gives
$ B = - (dif theta + p dif q)/mu, quad mu = m + (p^2 + omega^2 q^2)/2, quad m,omega>0. $
Assume the oscillator has globally defined real coordinates $q,p$ and the current potential has a globally defined closed differential. On the oscillator plane define
$ C = (p dif q-q dif p)/(2m mu). $
The product rule and $dif mu = p dif p+omega^2 q dif q$ give $dif C=mu^(-2) dif p ∧ dif q$. This primitive is smooth at zero oscillator amplitude. Antisymmetry then gives
$ B ∧ dif B = mu^(-2) dif theta ∧ dif p ∧ dif q = dif(C ∧ dif theta). $
The integral over the closed slice is zero by Stokes' theorem. Allowing the current potential to take values on a circle preserves the argument. The oscillator energy may vary spatially. Related restrictions are familiar for ordinary Clebsch potentials. #link("https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1697-16.pdf")[Yoshida, “Clebsch parameterization,” §§1–2.]

= Smooth constrained dust with nonzero helicity
Take a flat spatial three-torus, each angle of period $2pi$. Use $kappa=1$, zero electromagnetic field, constant scalar and $k=-cal(L)_n h/2$. Set $a=1/8$, $k_(i i)=-1$ for each diagonal entry, $k_(x y)=a sin x$, $k_(x z)=-a cos x$ with their symmetric partners, and $k_(y z)=0$. The Einstein constraints require normal energy and spatial momentum
$ E=3-a^2=191/64, quad S=a(0,cos x,sin x). $
The dust three-velocity $S/E$ has squared norm $64/36481$ and proper density $E(1-abs(S/E)^2)=36417/12224>0$. Its covariant spatial velocity is
$ B=c(cos x dif y + sin x dif z), quad c^2=64/36417. $
Thus $B ∧ dif B=-c^2 dif x ∧ dif y ∧ dif z$. The integrated helicity is $-512pi^3/36417$. This contradicts the necessary condition for a global source lift already on the initial slice.

#pagebreak()
= The target development and its local source charts
These smooth data meet the dust regularity requirements on the compact torus. The initial velocity is timelike and both constraints hold. The wave-gauge Einstein–dust Cauchy theorem gives a development over a sufficiently short common time interval. Its constraint corollary gives a solution of the full equations. Dust has one velocity at each event on this interval. #link("https://arxiv.org/pdf/gr-qc/0605096")[Choquet-Bruhat and Friedrich, Theorem 2.1 and Corollary 2.2.]

The vorticity in this example has constant spatial rank two. Locally, the velocity one-form can be expressed through freely prepared oscillator amplitude, phase and current potential. The regular zero-field affine inverse exists wherever the density is positive. The contradiction involves gluing these physical source fields over the full closed slice. The selected GR benchmark begins locally, so its local recovery question remains intact.

= Testing one change to the source law
Give each dust particle two advected angular labels $Y,Z$, with real multipliers $L_y,L_z$. Add $J^a(L_y partial_a Y + L_z partial_a Z)$ to the original action density. Multiplier variation transports the labels and label variation transports the multipliers once the particle current is conserved. The extra term has zero explicit metric variation at fixed density current. Relativistic fluid actions with material labels provide the physical precedent. #link("https://arxiv.org/pdf/gr-qc/9304026")[Brown, “Action functionals for relativistic perfect fluids,” §6.3.]

Use proper time $tau$ and the initial material coordinates on the pre-caustic slab. A unit geodesic flow Lie-transports its velocity one-form, giving $u^♭=-dif tau+B$. Choose a constant positive oscillator action $I$, set $mu=m+omega I$, $alpha=omega tau$, and choose
$ q=sqrt(2I/omega) sin alpha, quad p=sqrt(2I omega) cos alpha, quad theta=m tau-I sin alpha cos alpha. $
These give $dif theta+p dif q=mu dif tau$. Take $Y=y$, $Z=z$, $L_y=-mu c cos x$, $L_z=-mu c sin x$. The additional contact terms supply $-mu B$, so the entire material one-form is $-mu u^♭$. With $J=sqrt(-det g)(rho/mu)u$, the target continuity equation gives particle conservation. On the regular branch the Levi-Civita connection and dust curvature inverse complete the lift.

This revised action represents the particular target while preserving proper-time oscillator motion and oriented particle flow. It adds independent material labels with prescribed global topology. The minimum number of new fields and coverage of arbitrary targets remain open. The accompanying symbolic program checks the primitive, constraints, helicity integral and contact equation. The global argument uses Stokes' theorem, and the evolution step uses the cited existence result.
