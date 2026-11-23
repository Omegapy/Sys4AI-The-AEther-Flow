#import "/aether-flow-ontology/publication/shared/notation.typ": Sub, PhiSrc, dd

#let entry(name) = [#metadata(name) #label(name)]

// This fragment is read in the Sequence Overview, which supplies the source and GR conventions.
#let family-map = [
  = What each article contributes <O-family-map>

  These articles address distinct parts of the proposal. Their reading order is given below.

  #entry("O-family-note")
  *Exact-Closure Note.* The shortest statement of the effective model, its measurement rules, and the conditions for observable identity. Matching the law is one part of matching the full model. The source explanation remains a separate question.

  #entry("O-family-foundations")
  *Foundations.* The first technical paper defines the narrow source assumptions. The smooth four-dimensional arena #Sub is separate from benchmark spacetime, and #PhiSrc remains untyped. Spatial reconstruction and a calibrated S-time remain open.

  #entry("O-family-dynamics")
  #block[#set par(leading: 1.0em); *Dynamics.* The second technical paper states the adopted action and stress–energy normalization, the effective field equation, local stress conservation, matter coupling, trajectories and the weak-field limit. For length coordinates, $dd^4 x$ has units $L^4$ and $R$ has units $L^(-2)$. On the adopted equations, the contracted Bianchi identity and constant $Lambda$ give local conservation of total stress. For interacting matter components, the exchanges sum to zero, with separate conservation in the absence of exchange. Varying the proper-time action of a neutral structureless test particle with fixed endpoints gives its timelike geodesic in the adopted model. In the static isotropic first-order gauge, the spatial field equation and decaying isolated data make the temporal and spatial potentials equal when the fields are weak and quasi-static, sources move slowly, and pressure and anisotropic stress are negligible at leading order. For the leading matter comparison take $Lambda=0$ or require $abs(Lambda) L^2 = o(epsilon)$ on scale $L$, with $epsilon = sup abs(Phi)/c^2 << 1$. In this regime, adopted GR gives the leading Poisson equation $nabla^2 Phi=4 pi G rho$ and the test-particle coordinate acceleration $-partial_i Phi$. The geometric variations, differential identities and analytic weak-field bounds retain individual formal obligations. The chosen matter fields and their equations are needed for a physical prediction.]

  #entry("O-family-consistency")
  *Consistency.* The third technical paper treats gauge and constraints in the adopted sector. Under an infinitesimal active diffeomorphism the metric perturbation gains $overline(nabla)_mu xi_nu + overline(nabla)_nu xi_mu$, twice the weight-one-half symmetrized background covariant derivative of the gauge covector. The matter perturbation gains $cal(L)_xi overline(psi)$, the Lie derivative of its background. Tensor and field covariance retain an individual formal duty. Its explicit stability calculation reduces weak Minkowski vacuum perturbations to the transverse-traceless radiative action. Positive $G$ gives the nonnegative energy sign in that reduced sector. Formal checks of the actual constraint quotient, quadratic reduction and integrated sign remain distinct. Arbitrary-background stability and source-theory consistency lie beyond this calculation.

  #entry("O-family-recovery")
  *Relativistic Recovery.* The fourth technical paper applies the static isotropic, equal-potential weak-field regime and its isolated-source and cosmological conditions stated for _Dynamics_. It also works through null propagation, static redshift, proper time, local special relativity, and homogeneous cosmology. The static frequency ratio uses the same vacuum ray and emitter and receiver at rest in the static geometry, with $nu_R/nu_E = N_E/N_R$ for positive lapses. Local time dilation follows from the positive timelike root in a local inertial frame, $dd tau=dd t_"loc" sqrt(1-v^2/c^2)$ for $v<c$. The bounded structural check for that relation leaves public proof and the general frame correspondence open. The homogeneous cosmology applies the Friedmann constraint and acceleration equation with their stated FLRW curvature and perfect-fluid assumptions.

  #entry("O-family-geometry")
  *Geometry.* The fifth technical paper treats observer rest spaces and the kinematics of a chosen congruence. The ordered map on a real vector space with a real bilinear form $g$ has the typed definition $P(v)=v+frac(g(u,v),c^2)u$. The two checked identities give $g(u,P(v))=0$ and $P(P(v))=P(v)$ for $c>0$ and $g(u,u)=-c^2$. The separate seven-declaration Lorentzian tensor correspondence in _Geometry_ remains publicly unverified. The Raychaudhuri argument evolves the expansion with terms of units inverse time squared, including the acceleration divergence and Ricci contraction. In a static region with positive differentiable lapse $N$, the normalized fixed-position congruence $u=N^(-1) partial_t$ has physical support acceleration $a_mu=c^2 D_mu ln N$. Here $D_mu$ is the spatially projected derivative. Its orthonormal spatial components have units of length per time squared. A freely falling observer has zero four-acceleration. The connection and projection correspondence remains an open formal duty. The paper gives a zero-vorticity example in a frame-dragging spacetime and distinguishes shear, curvature and wave strain. Full tensor and field correspondence remain individual duties.

  #entry("O-family-synthesis")
  *Synthesis article.* This article gives a self-contained conceptual account of the source hypothesis, the effective interpretation, and the explanatory gap. When the models give the same observations, those tests leave the physical interpretation underdetermined. The article discusses other gravity approaches and gives the proposed AI evaluation protocol. It calls for an inspectable claim with assumptions, argument or witness and independent checking, and for controls and comparable research conditions. It introduces no additional low-energy field law.

  #entry("O-family-collection")
  A reader seeking the central conceptual argument can start with the synthesis and use the technical papers for the corresponding calculations. This Sequence Overview supplies the map and the initial feasibility stages. The canonical comprehensive manuscript gathers the eight standalone expositions, including this overview, into one document. The standalone papers preserve those scientific roles. Content correspondence is assessed at the stated scope of each repeated claim.
]
