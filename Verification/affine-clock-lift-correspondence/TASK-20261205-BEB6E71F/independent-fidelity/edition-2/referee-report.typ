#let dd = math.upright("d")
#set document(title: "Technical referee decision on affine clocks in rotating Einstein dust, edition 2")
#set page(paper: "us-letter", margin:(x:0.86in,top:0.80in,bottom:0.76in),
 header: [#text(size:9pt,fill:rgb("#405766"))[Mathematical relativity #h(1fr) Independent referee · edition 2]],
 footer: context [#line(length:100%,stroke:0.45pt+rgb("#a9b8c1")) #v(-0.14em)
 #text(size:8.8pt,fill:rgb("#405766"))[Affine clocks in rotating Einstein dust #h(1fr) #counter(page).display()]])
#set text(font:"Libertinus Serif",size:12pt,lang:"en")
#set par(leading:0.63em,spacing:0.73em)
#set heading(numbering:none)
#show heading.where(level:1): set text(size:20pt,fill:rgb("#203d4c"))
#show heading.where(level:2): set text(size:14pt,fill:rgb("#203d4c"))

= Technical referee decision <decision>
#text(size:15pt)[_Which rotating Einstein dust flows can carry an affine clock?_]
#parbreak()
*Edition 2 passes technical review.* All four material findings on the first edition are resolved. The article establishes a local selection rule for the clocks of a specified affine matter action. A positive-density Einstein–dust solution can satisfy the gravitational equations and still fail the action’s cross-worldline clock condition. The published finite-array test has an exact reproducible certificate. No clock array was operated in this study. @clockarticle

*The missing table evidence is now in the paper.* The independent reader originally recovered the analytic argument and a lower bound for the competing flow, but could not derive or find the original flow’s numerical upper bounds from the four selected reading files. The revised paper points from §§9.1 and 10 to §10.1. That printed section contains both exact columns and the construction of the derivative enclosures. The same reader recovered the margins and zero-location distances by substitution before receiving this technical assessment. In my separate replay, all six signed and zero parameter cases matched the portable certificate. Page 3 gives the test and its limits.

*The two magnetic comparisons now have their own definitions.* In the dust frame with a purely magnetic field, twice the Maxwell energy density is the squared magnetic magnitude. Thus $β=b=λ abs(B_("mag"))^2/ρ$. The earlier paper’s $η$ was its fraction of direct action. At $0<b≤1/8$ every positive direct fraction gave a nonreal axial-compression characteristic, and the incremental endpoint had zero stiffness. The present model uses that endpoint and requires $β≤β_*<1/16$ as a sufficient inverse-function estimate. Its signed $η$ describes extrinsic curvature. The changed paragraph on p. 3 states all of these assignments. @magnetic @cauchy

*The signed preparation is explicitly an Einstein–dust target.* Section 6 now places the two statements together. Both nonzero signs give regular gravitational inverses, and the original affine matter law admits no oscillator preparation on a neighborhood of the same marked event. The zero member has a running clock.

*The formal evidence has the right attribution.* Section 11 assigns the proposition comparison to the declaration export, the foundational axiom list to the dependency audit, and the compiled-module recheck to the fresh Lean kernel. My detached declaration consumer printed the three foundational axioms. The fresh rechecker succeeded on the approved object.

The reader’s additional reslicing request was also addressed. Section 5 now evaluates $(p dd q-q dd p)/2$ on the oscillator velocity to obtain its energy. The published section-change formula follows with the same sign and normalization.

#pagebreak()
= Which clocks the article covers <physics>
*The affine map and the two preparations.* The forward variation cancels the implicit seed term. The four-dimensional trace and compactly supported torsion-free connection variation recover the metric connection. The oscillator obeys $u(q)=p$, $u(p)=-ω^2 q$ and conserves the effective mass $μ$. The inverse on the positive-density regular branch is $J=(V ρ u)/μ$ and $Y=ρ(g/2+U⊗U)$, with $U=u^♭$ and $V=sqrt(-det g)$. The mass scale of $μ$ is inverse length and that of $ρ$ is inverse length to the fourth power in $c=ℏ=1$ units. The added action, future direction, correspondence of physical events and material clock law are premises. An unrestricted vacuum or strong-field inverse remains open.

On a contractible material tube before crossing, $U=-dd τ+B(x)$. The oscillator disk gives $B=dd S_0-v dd w$, including zero amplitude. Conversely a smooth factorization $dd B=dd a∧dd b$ allows shifts $v=-a+c_1$, $w=b+c_2$ and a primitive of $B+v dd w$ on a smaller box. The marked oscillator can be chosen to run there. Prescribed data instead fix $D=-μ B-p_0 dd q_0$. A local primitive exists exactly when $dd D=0$, and the contact residual is Lie-transported. Resampling the same bodies at $t=-f$ changes $D$ by the exact $-dd(m f+G)$. Imposing the former numbers on the new section changes the preparation and can change $dd D$.

*The signed target, derivative and sharp pair count.* The torus constraints give positive timelike dust with $ρ≥527/184$ and $abs(v)^2≤2/529$. The cited Einstein–dust local development theorem applies to those smooth constrained data. The signed covector’s curl vanishes at the origin and has derivative $(η/3)op("diag")(1,1,-2)$. At $η=-1/8,0,+1/8$ its determinant is respectively $+1/6912,0,-1/6912$. At a represented zero the covectors $dd a$ and $dd b$ annihilate every derivative column. If both vanish, differentiating the wedge yields zero. The nonzero signs exclude an original clock near the marked event. The paper correctly gives no converse from a singular derivative alone. @cbf @graham @deng

Adding transported canonical pairs changes the matter law. At fixed current the new coupling gives no direct stress, and its exterior derivative contributes no comoving force. On a local box integrating one component of the spatial one-form leaves two transverse terms. A free running clock absorbs one, so exactly one added pair is universally sufficient. For arbitrary prescribed clocks two pairs are universally necessary and sufficient. On the same signed dust, a constant positive amplitude and spatially varying phase give $dd D=-μ dd B$. This provides the lower bound and retains the clocks and the identified number current in the two-pair construction. These conclusions concern the specified extension and local solution class.

#pagebreak()
= What the six clock-array tests establish <timing>
In geometric optics, the limiting half-difference of forward and reverse light times between neighboring identified bodies measures $B$. Going around an oriented loop gives $H=∮ B=∫_S dd B$. A reset adds an exact form, and two opposite faces give an entrywise error at most $δ/(4r^3)$. A single pulse completing a finite moving loop measures a different timing. Orientation, positions, derivative bounds, clock errors and time calibration must come from the actual apparatus. @minguzzi

For any finite choice of positive array radii, a cutoff entirely below the smallest radius changes the central flow and preserves its measured loop integrals. Its momentum includes $L∇χ_s$ when the constraints are recomputed. Twelve of 72 oriented edge traversals have zero covector on the axes. The remaining sixty and the boundaries of the centered squares miss the change. The new inner flow has a running original lift, while the reference has a nondegenerate rotation zero. At $r=abs(η)=1/8$ the competitor requires $K_3≥146689/13824>10.61$. On the same cube the reference admits $K_3≤208922833/2500000000<0.084$. Matching those finite offsets leaves the whole-annulus lift question open.

The revised §10.1 derives uniform cubic-derivative bounds for the rotation from fourth-order interval jets of the velocity covector. One code solves $f^2=E^2-abs(P)^2$ and $f B=P$ at each degree. The other expands the reciprocal square root. The sampling cube has half-width $2r$. The separate derivative variation bound on the search ball of radius $R=1/32$ is $V_R≤610209/2500000000$. With $δ=10^(-8)$, the lower rank margin is $1/24-2 ε_J-V_R$. Twice the central error divided by that margin gives an upper bound on the zero displacement for this symmetric reference.

#align(center)[#table(columns:(auto,auto,auto),inset:(x:8pt,y:5pt),align:(left,right,right),stroke:(x:none,y:0.35pt+luma(178)),
[*Half-side*],[*Rank lower*],[*Zero distance upper*],
[1/16],[302881277 / 7500000000],[2462777 / 2000000000],
[1/8],[281231999 / 7500000000],[12700793 / 1250000000])]
The two distances are $0.0012313885$ and $0.0101606344$. With either sign both lie inside the search ball. Neither zero preparation has positive rank. Running #raw("python3 -I -B reproduce.py --certificate") on the frozen revised package reproduced the bytes of #raw("calculations/interval-certificate.json"). I separately compared the seven exact fields across six cases with my first-edition propagation. All 42 comparisons agreed. The original #raw("expected.json") has four rows. The new certificate expressly covers both signs and zero at each radius. A local obstruction in an unknown flow requires a demonstrated zero with a sufficiently well-controlled derivative.

#pagebreak()
= Formal scope and final correspondence <formal>
The nine paper claims use the broad scientific question and its registered narrative source spans. The weighted-jet row includes the geometric application to the smooth vorticity field on constrained dust. Its formal companion instead concerns arbitrary real triples in one oriented three-coordinate chart. With a nonzero scalar $w$ and $w(a times b)=0$, the three columns
$ d_i lr((a times b))+w lr((A_i times b+a times B_i)) $
have zero determinant, even when their increments have no Hessian symmetry. This follows from the common annihilator if either covector is nonzero. If both vanish, so do all columns. The statement establishes no converse and contains no continuum dust equations.

The frozen target, declaration export, compiled proof and current qualified evidence identify #raw("weighted_clebsch_singular_at_zero"). My detached Lean 4.34.0 replay rebuilt the same object, imported the statement into a declaration consumer and ran the fresh kernel check. The official audited foundations are #raw("propext"), #raw("Classical.choice") and #raw("Quot.sound"). The exact geometric application and the independently typed real-coordinate theorem have separate correspondence records. The installed checker receives the real current document and all nine ordinary result objects for the first record, and the separately registered typed result and its exact formal evidence for the second.

I compared all twelve article pages, the sealed original first reading and that reader’s affected R2 account. The original account, the four required repairs and their target article remain preserved. The signed technical handoff binds every finding to the section in which the correction was verified, the reviewed article PDF and this separate referee PDF. This verdict covers the revised paper and these local claims. A global lift, passage through caustics, physical measurements and an account from the original bare ontology remain open.

#show bibliography: set text(size:9.2pt)
#bibliography("references.bib",style:"apa",title:[Sources cited])
