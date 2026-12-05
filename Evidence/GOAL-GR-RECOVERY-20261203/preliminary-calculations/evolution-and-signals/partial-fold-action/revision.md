# Retaining one curvature response at a simple affine fold

A smooth positive-density Einstein–matter solution can provide a regular material time and metric even where solving the incremental constitutive law for its seed curvature ceases to work. The candidate null-field example supplies a specific place to test a limited change of the affine action. Can one retain only the response that loses its inverse? The following local calculation is preliminary evidence for the programme’s revision criterion. [Proposed smooth crossing](../crossed-field-chart/chart.typ) · [Original variational law](../../../../../Research/Problems/affine-vacuum-coverage-and-scale/note.typ)

## The stationary action

Fix the nonzero current \(J\), effective mass \(\mu\) and covariant electromagnetic two-form \(F\) at one event. Write \(P_0(Y)=\partial_Y L_0(Y)\), and use independent entries of symmetric matrices paired with dual coordinates that count off-diagonal entries twice. Where the seed momentum map is regular, the smooth auxiliary density
\[
 \mathcal F(Y,K)=L_0(Y)+P_0(Y):(K-Y)+\lambda Q(P_0(Y),F)
\]
has \(D_Y\mathcal F=(DP_0)^\top(K-\mathcal K(Y))\), with \(\mathcal K(Y)=Y+\lambda T(g_0(Y),F)\). Stationarity in all ten seed variables yields the original constitutive relation. At a stationary point the Hessian in these variables is \(M=-(DP_0)^\top D\mathcal K\). Its symmetry is independently checkable since \(\mathcal F\) is a scalar density.

Suppose \(M\) has a one-dimensional kernel spanned by \(H\). Choose a complement and write \(Y=Y_*+zH+y\) there. The transverse Hessian is nondegenerate, so the nine equations \(\mathcal F_y=0\) determine \(y=y(K,z)\) smoothly. The reduced density \(S(K,z)=\mathcal F(Y_*+zH+y(K,z),K)\) retains one independent variable \(z\). The equation \(S_z=0\) supplies the remaining stationarity condition. This ordinary implicit elimination also applies with \(J,\mu,F\) as parameters in a neighborhood of the chosen event.

At the fold \(y_z=0\) and \(M H=0\). Writing \(w=DP_0[H]\) in the dual coordinates gives
\[
 S_{zz}=0,\qquad S_{zK}[\nu]=w:\nu,\qquad
 S_{zzz}=-w:D^2\mathcal K[H,H].
\]
Symmetry of \(M\) implies \(w^\top D\mathcal K=0\). A nonzero \(S_{zzz}\) is precisely the fold’s second-variation condition in this choice of scale.

## A signed challenge at fixed original inputs

Choose units \(\rho=2,\ \lambda=1,\ \mu J^0=2\) in the original dust rest frame. At the event \(Y_*=I,\ g_*=\operatorname{diag}(-1,1,1,1)\). Use \(F=\sqrt{\beta}\,F_*\) with \(F_{*01}=F_{*13}=-1\), their antisymmetric partners and no other entries. At \(\beta=1+\sqrt2\) set \(r=\sqrt2\) and keep the same \(J,\mu,F\) throughout the variation. For the kernel take \(H_{00}=3+2r,\ H_{03}=-2-r,\ H_{11}=1+r,\ H_{22}=-1-r,\ H_{33}=1\). Choose the transverse subspace \(y_{33}=0\) and vary the prescribed curvature by \(K=K_*+kE_{33}\). In this normalization \(L_0=-Y_{00}/\sqrt{\det Y}\). Exact differentiation yields
\[
 \det DP_0=-\tfrac18,\qquad
 \det M_\perp=-\tfrac38-\tfrac r4,\qquad
 c=S_{zk}=\tfrac r2,\qquad d=S_{zzz}=42+30r .
\]
The companion program also computes the third derivative directly from the original auxiliary density at fixed \(K_*\). Thus \(S_z=c k+\tfrac12 d z^2+O(k^2+|kz|+|z|^3)\). Since \(c,d>0\), there are two nearby stationary preparations on the \(k<0\) side and none on the \(k>0\) side, for small \(|k|\). On the two branches \(z_\pm=\pm\sqrt{-2ck/d}+O(k)\). This sign choice and the exact cubic are fresh tests of the proposed revision. [Exact calculation](verify.py)

The eliminated density has a square-root change in its momentum. Indeed \(\partial_k S_{\rm on}=S_k(0,0)+c z_\pm+O(k)\). A discrete choice of the two sheets cannot give either branch a finite curvature Hessian at its endpoint. The smooth density \(S(K,z)\) can be varied there. On a local solution with smooth metric momentum and timelike dust, retain \(z\) from that solution and the other nine seed components from \(y(K,z)\). The stationary reduction has the same connection and other field equations as the ten-variable auxiliary action, by the chain rule on \(\mathcal F_y=0\). This gives a candidate continuation of the known crossing when its full Einstein, matter and contact checks hold. No real nearby preparation exists for arbitrary prescribed data on the \(k>0\) side even in the reduced action.

## What changed

The original proposal eliminated all ten responses in favor of affine curvature and matter before variation. The local revision preserves the current, its directed trajectories, the clock law and the material stress. It retains one continuous stationary response in addition to those source inputs. Its physical motivation is to keep track of the gravitational momentum component that a smooth material evolution carries through the singular projection. The scalar coordinate \(z\) is defined in a local trivialization of the kernel direction. For a covariant description covering changing kernel directions, the complete symmetric auxiliary seed is available.

One retained coordinate suffices for this simple fold. The lower bound here is the failure of a smooth inverse with all responses eliminated at this event. It is a statement about this projection and its original variables. The proposed reduction must be rechecked if the transverse minor vanishes, the cubic vanishes, the seed Legendre map becomes singular, or the solution loses timelikeness or positive density. At empty current the earlier vacuum obstruction has different hypotheses. A global theory with one additional scalar, a universal clocks claim and an empirical validation all remain open. [Vacuum continuation and its changed premises](../../../../../Research/Problems/affine-vacuum-coverage-and-scale/note.typ)
