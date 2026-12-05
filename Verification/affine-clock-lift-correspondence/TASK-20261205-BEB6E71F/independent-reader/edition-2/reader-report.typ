#set document(title: "Can a reader reproduce the clock-array bounds? An affected reading of edition 2")
#set page(paper: "us-letter", margin: (x: 0.85in, top: 0.82in, bottom: 0.78in),
  header: [#text(size: 9pt, fill: rgb("#425863"))[Mathematical relativity #h(1fr) Independent reader · article edition 2]],
  footer: context [#line(length: 100%, stroke: 0.4pt + luma(185)) #v(-0.12em)
    #text(size: 8.8pt, fill: rgb("#425863"))[Affine clocks in rotating dust #h(1fr) #counter(page).display()]])
#set text(font: "Libertinus Serif", size: 11.4pt, lang: "en")
#set par(leading: 0.63em, spacing: 0.78em)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 20pt, fill: rgb("#203c4a"))
#show heading.where(level: 2): set text(size: 14pt, fill: rgb("#203c4a"))
#let dd = math.upright("d")

= Can a reader reproduce the clock-array bounds? <question>

On the first reading, I could use the article's clock-array bounds but could not follow the numerical enclosures back to the torus fields from the table. Edition 2 puts the missing method and exact values on the next page. I traced each displayed estimate to the relevant inputs and recovered the two rank margins and distance bounds by exact substitution. My material finding on the reading package is resolved. This is the original independent reader's affected assessment, dated 5 December 2026, of _Which rotating Einstein dust flows can carry an affine clock?_ @clockarticle.

== Which physics the corrections concern <scope>

A local original lift requires the oscillator histories on neighboring dust worldlines to satisfy a common material equation. On a positive-density, single-stream tube, a free lift requires the spatial rotation $dd B$ to factor as $dd a∧dd b$ throughout a neighborhood. For prescribed initial momentum and displacement, the one-form $D=-μ B-p_0 dd q_0$ must be closed. The gravitational inverse can be regular even where the material equation fails. These are local claims about the added affine action and the identified Einstein–matter solution.

*§3, p. 3, source lines 49–55.* The relative Maxwell energy $β=2λ T^F(u,u)/ρ$ satisfies $β=b$ in a purely magnetic dust frame. The bound $β≤β_*<1/16$ controls local invertibility of the curvature shift. The cited magnetic study used $η$ for a fraction of direct action. It reports a nonreal axial-compression characteristic for a positive direct fraction in $0<b≤1/8$, with zero stiffness at the incremental endpoint used here. The signed $η$ in §6 is the amplitude of an extrinsic-curvature perturbation. The revised paragraph tells me which calculation supplies each statement and which parameter can change sign.

*§5, p. 5, lines 89–91.* My original optional clarification is resolved. The paper explicitly sets $α=(p dd q-q dd p)/2$. Evaluating this form on $(u(q),u(p))=(p,-ω^2 q)$ gives $(p^2+ω^2 q^2)/2=H_0$. The added time component under physical reslicing is therefore $H_0 dd t$, and the change in $D$ is exact. Imposing the old numerical readings on the new section prepares different clocks. No normalization convention needs to be supplied by the reader.

*§6, p. 6, lines 95–107.* The two nonzero signs of the curvature perturbation give regular zero-field gravitational inverses and strictly positive Einstein dust. At the marked rotation zero, $D X=(η/3)op("diag")(1,1,-2)$. Its nonzero determinant obstructs every original nearby oscillator preparation under the material law. The zero control admits a freely chosen running clock. A singular derivative leaves neighborhood factorization undecided.

#pagebreak()
= Following the two finite-radius estimates <certificate>

*§9.1, p. 9, lines 143–146.* A cutoff competitor can match the finitely many loop integrals while having zero rotation throughout an inner patch. With $r=abs(η)=1/8$, its third-derivative bound must exceed $10.61$. To compare the original field on the same cube, the paper now points directly to the $K_3$ row of §10.1 and to #raw("K3") at #raw("eta = r = 1/8") in #raw("calculations/expected.json"). The exact original-field upper bound is $208922833/2500000000<0.084$. Excluding that competitor using an independent derivative bound is a narrower conclusion than excluding all original lifts at a located nondegenerate zero.

*§10, p. 10, lines 149–162, and §10.1, p. 11, lines 165–184.* The rounded table points to a rational table for the nonzero signed reference at radii $1/16$ and $1/8$. The sampling cube has half-width $2r$. Both columns use a search ball of radius $R=1/32$ and per-loop error $δ=10^(-8)$. Parameter keys #raw("eta") and #raw("r") select the cases. The fields #raw("K2"), #raw("K3") and #raw("ball_variation") supply the two derivative bounds and the variation of the derivative on the search ball.

The paper describes coefficient bounds at every possible center. Trigonometric intervals and the derivative factorials bound Taylor coefficients through fourth order. Applying the explicit torus energy and momentum gives $Q=E^2-abs(P)^2>0$. One method solves $f^2=Q$ and then $f B=P$ degree by degree using $f_0>0$. The other expands $Q^(-1/2)$ and multiplies by $P$. Taking the curl yields intervals for derivatives of $X$ through third order. The orders two and three on the full cube give $K_2$ and $K_3$. On the smaller ball, subtracting the central matrix and taking three times the largest entry bounds operator-norm variation $V_R$. I could follow how these uniform estimates enter the table using the stated Taylor and linear-algebra prerequisites.

*Independent arithmetic from the printed fractions.* Section 10 supplies the timing-error formulas. I used $7/4$ as the published upper bound for $sqrt(3)$ and rounded upper estimates upward to ten decimal places. With $X(c)=0$, the rank margin is $m_*=1/24-2ε_J-V_R$ and the zero displacement is bounded by $2 ε_X /m_*$. The four exact outputs at each radius matched §10.1.

#align(center)[#table(columns:(auto,auto,auto), align:(left,right,right), inset:(x:8pt,y:4pt), stroke:(x:none,y:0.35pt+luma(174)),
  [*Radius*], [*Rank margin*], [*Zero distance upper*],
  [$1/16$], [$302881277/7500000000$], [$2462777/2000000000$],
  [$1/8$], [$281231999/7500000000$], [$12700793/1250000000$])]
The margins exceed $0.04038$ and $0.03749$, respectively. The distance bounds are $0.0012313885$ and $0.0101606344$, both below $R$. These estimates concern the model with the stated error budget. An unknown physical flow needs independent evidence for its errors, derivatives and zero.

#pagebreak()
= What the numerical and formal records cover <verdict>

*§10.1, p. 11, lines 166–184.* The portable output names both intermediate timing errors, #raw("central_derivative_error") and #raw("center_error"), and both final entries, #raw("singular_value_floor") and #raw("zero_displacement_upper"). The two calculation routes are identified as #raw("response") in #raw("calculations/clock_controls.py") and #raw("run") in #raw("calculations/timing_enclosure.py"). The article gives the package-relative command #raw("python3 -I -B reproduce.py --certificate") and the full result path #raw("calculations/interval-certificate.json"). The older expected data contain both signs and zero at $r=1/16$, and the positive case at $r=1/8$. The full certificate is described as covering both signs and the zero control at each radius. Equal magnitude bounds apply to the nonzero signs. Neither zero control has a positive rank margin.

*§11 and references, p. 12, lines 187–201.* The finite theorem concerns the derivative columns of a weighted product $w(a times b)$ at a zero with $w≠0$. The determinant vanishes without an assumption of Hessian symmetry. The article identifies three kinds of evidence in #raw("lean/proof-evidence.json"). The exported theorem matched an independently specified type. The dependency audit reported #raw("propext"), #raw("Classical.choice") and #raw("Quot.sound"). A separate Lean 4.34.0 kernel run rechecked the compiled module. A reader can now attribute each claim to the named check. The continuum lift argument, evolution and timing estimates retain their analytic support. I read the verification claims and did the substitutions on the preceding page. A separate technical reviewer is responsible for rerunning the interval programs and auditing the kernel evidence.

*Verdict for the original finding.* The table identifies what to select, how each estimate is constructed and which domain each bound covers. Following the printed route resolved my original numerical-evidence finding and the optional reslicing clarification. I found no remaining material obstacle in the affected reading of this edition. Local observations about the signed model still do not supply a global lift, evolution through caustics or an apparatus measurement.

*Independence and identity.* I revisited my preserved first account and the four selected scholarly inputs. I read the 12 article pages in order through the references before inspecting the source locators. I received no author explanation or technical verdict about this revision. I did not open or run the cited scientific programs or the formal evidence. This is a recheck by the same reader. The prior unaided account and original board message retain their original dates and hashes.

The reviewed article PDF SHA-256 begins #raw("7f075cfd25db") and its Typst source begins #raw("e80bce96c988"). The original board finding is #raw("reader.reader_enclosure_r1"). The accompanying signed handoff records the full digests, original board source and target, reader receipt, article page observations and separately qualified report.

#show bibliography: set text(size: 9pt)
#bibliography("references.bib", style: "apa", title: [Article reviewed])
