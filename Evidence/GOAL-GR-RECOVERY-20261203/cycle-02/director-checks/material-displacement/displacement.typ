#set document(title: "Compressing a moving material cell along the magnetic field", author: "Project Director")
#set page(paper: "us-letter", margin: (x: 0.86in, y: 0.7in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt)
#set par(leading: 0.56em)
#set heading(numbering: none)
#text(size: 21pt, weight: "bold")[Compressing a moving material cell along the magnetic field]
#parbreak()
#text(size: 10pt)[GR recovery · Director calculation for use after independent scientific submission]

A negative elastic coefficient at positive inertia gives an imaginary propagation speed. To test for it, move an actual material element and eliminate the curvature to second order. This variation recovers the sign found by differentiating the chemical potential. Its inputs are the two affine actions and their common regular rest-frame branch.

= Moving a material element
In a locally inertial frame let the field point along $x$ and keep the magnetic flux component $F_(2 3)$ fixed. Label the particles by $X$, write their position as $x=X+xi(t,X)$, and denote the local stretch and speed by $s=1+partial_X xi$ and $v=partial_t xi$. In the Eulerian frame the coordinate number density is $n_★/s$ and the particle flux is $n_★ v/s$. Rest density includes the additional factor $sqrt(1-v^2)$. In material coordinates the density current has $J^t=n_★$ and $J^X=0$. These are coordinates following a free displacement. In the original field equations choose the invariant sector with uniformly prepared oscillator action $I$. Its contact term is locally a time-boundary term because $p dif q=I dif alpha+dif(I sin alpha cos alpha)$. The independent oscillator equations still set the phase rate in the moving material.

The pulled-back metric has $g_(t t)=-1+v^2$, $g_(t X)=s v$, $g_(X X)=s^2$ and unit transverse entries. The contravariant density $pi=sqrt(-det g)g^(-1)$ therefore has axial entries $(-s,v,(1-v^2)/s)$ and two transverse entries $s$. The flux is unchanged by this axial motion. Choose units $mu n_★=1$. The affine matter law in the moving cell is
$ L_eta=-frac(K_(0 0),4 sqrt(det K)) f(z), quad z=2lambda B_0^2 overline(K)_1, quad overline(K)_1=K_(1 1)-frac(K_(0 1)^2,K_(0 0)). $
Here $B_0=F_(2 3)$ on the normalized initial cell. On the zero-field-connected root $z=t_0(1-t_0)$, $0<=t_0<1/2$, the two densities give
$ f(z)=(1-eta)(1+t_0)^(3/2) sqrt(1-t_0)+eta(1+z). $
Vary the shear $K_(0 1)$ keeping the Schur coordinate $overline(K)_1$ independent. The affine density has no remaining dependence on that shear. Its stationary equation in $U=(pi:K)/2-L_eta$ is $K_(0 1)=-pi^(0 1)K_(0 0)/pi^(1 1)$. The coefficient of $K_(0 0)/2$ becomes $-s/(1-v^2)$. The missing shear response would change the kinetic term. Transverse reflection symmetry decouples the other shears from $s,v$ to quadratic order. Invertibility of their Hessian is a separate requirement of the full affine chart.

#pagebreak()
= The second variation and a direct interior check
Let $z_★$ be the argument in the unperturbed cell. Write $A=frac(z_★ f' lr((z_★)),f lr((z_★)))$ and $C=frac(z_★^2 f'' lr((z_★)),f lr((z_★)))$. Put $K_(0 0)=a k_0/2$, $overline(K)_1=c k_1/2$, $K_(2 2)=a k_2/2$, $K_(3 3)=a k_3/2$. All four $k_i$ equal one at rest. Stationarity gives $c/a=1-2A$ and $a sqrt(a c)=f(z_★)$. Measure energy in units of $a/4$. Up to terms of order three in the perturbations, the potential after eliminating the shear is
$ U_★ = -frac(s k_0,1-v^2)+(1-2A) frac((1-v^2)k_1,s)+s(k_2+k_3) $
$ +2 sqrt(frac(k_0,k_1 k_2 k_3)) lr([1+A(k_1-1)+frac(C,2)(k_1-1)^2]). $
The last line is the Taylor expansion of the original affine density at fixed comoving number current. Let $H$ be the Hessian in $(s,v,k_0,k_1,k_2,k_3)$ at the rest cell. Eliminating the stationary curvature entries gives $H_"eff"=H_(r r)-H_(r k) H_(k k)^(-1)H_(k r)$, with $r=(s,v)$. Direct differentiation gives
$ det H_(k k)=A^2+2A-3C-2, quad (H_"eff")_(s v)=0, quad -(H_"eff")_(v v)=4(1-A), $
$ c_parallel^2 = frac((H_"eff")_(s s),-(H_"eff")_(v v))=frac(C(1-3A)-A^2(1-A),(1-A)(2-2A-A^2+3C)). $
The material Lagrangian is $-U$ up to the phase boundary term. The kinetic coefficient is positive since $0<=A<1/2$ on this branch. The positive common factor $a/4$ cancels from the speed ratio.

Set $P=sqrt((1+t_0)/(1-t_0))$. The proposed interior test at $eta=2/5$, $P=17/16$ gives
$ c_parallel^2=-frac(3927487632462900,6469955933485379411) approx -0.000607035. $
The separate weak cell $eta=3/7$, $P=13/12$ gives $-0.00106169$ to six significant digits. The incremental endpoint has zero squared speed. At a larger bias with $eta=1/8$, $P=7/5$, the value is positive, approximately $0.000337469$. The program prints exact rational speeds, positive kinetic coefficients and nonzero curvature determinants for all five test cells.

This calculation checks the constitutive part of the axial principal variation. The two derivatives of the displacement change particle density and velocity independently at an event. Axial motion preserves the flux sector and the clock rate can respond. Separate calculations supply constrained initial metric data and the interval-wide sign estimate. The material displacement yields an expression for comparison with those results throughout the common regular branch. A finite cell test alone establishes the sign only at that cell.
