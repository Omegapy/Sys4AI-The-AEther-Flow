#set document(title: "Which intervals contain one clock tick?", author: (), date: none)
#set page(paper: "us-letter", margin: (x: 0.87in, top: 0.72in, bottom: 0.72in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11.5pt, lang: "en", fallback: false)
#show math.equation: set text(font: "New Computer Modern Math")
#set par(justify: false, leading: 0.62em, spacing: 0.75em)
#show heading.where(level: 1): set text(size: 17pt)
#text(size: 10pt, fill: rgb("#345674"))[Æther-Flow · Senior assessment of the corrected clock article]
#v(2pt)
#text(size: 24pt, weight: "bold")[Which intervals contain one clock tick?]

A detuned spring dial can cross its fixed mark upward twice during one turn of the fundamental phase and skip every upward crossing in another turn of the same run. The count proved in the original scientific analysis uses windows centered on integer phase. The corrected article makes that distinction explicit. Its calculated light-arrival readings remain $(128,128)$ for the minimal clock law and $(125,131)$ for the scalar-dependent one.

= Why moving the endpoints matters <waveform>
Let $z$ be the slow phase measured in fundamental cycles and $theta=2pi z$. An observer counts upward passages of $X=omega Q$, the scaled physical display displacement, past a fixed mark $e$. The loaded clock gives
$ X(theta)=frac(3sin theta,4)-frac(sin(r theta),4r), quad r=2+delta . $
The seed, its whole-trajectory phase shift and both spring modes matter to this readout. For every $abs(delta)<=1/256$ and $abs(e)<=1/20$, each open window $(n-1/26,n+1/26)$ about an integer $n$ contains exactly one rising passage. The fast mode and the threshold cannot reverse the edge signs or the derivative in these windows. Half-integer windows contain downward passages. It follows that each cell $(n-1/2,n+1/2)$ contains one rising passage. Moving both endpoints can capture the roots near two neighboring centers or miss them both.

The first independent reader chose $r=513/256$ and $e=sin(pi/128)/(8r)$. At $z=128$ and $129$ the fast phases modulo one are $1/2$ and $129/256$. The signed displacements $X(2pi z)-e$ therefore equal $-e$ and $+e$. Strict increase near each integer puts both roots inside $(128,129)$, the first just after 128 and the second just before 129. Bisection for illustration gives $128.0002436404$ and $128.9997563435$ cycles. Both precede ideal reception on the faster scalar-driven display.

The Director supplied a different example on a single minimal-clock run. Use the same spring, a rational mark $e=-1/256$, arming phase $1/4$ and ideal stopping phase $128.5$. At an integer $n$ the signed dial is
$ X(2pi n)-e=frac(1,256)-frac(sin(2pi n/256),4r). $
The sign is positive at $n=1,127$ and negative at $n=2,126$. Indeed $sin(pi/128)<11/448<513/16384=r/64$, whereas $sin(pi/64)>3159757/67436544>r/64$. The bounds use $3<pi<22/7$ and $s-s^3/6<=sin s<=s$ for the positive small arguments here. A positive sign at the center places the rising root to its left. Thus $(1,2)$ contains zero rising events and $(126,127)$ contains two. The uninterrupted receiver interval still contains all 128 rising windows with centers 1 through 128. These exact sign and monotonicity arguments give the event counts. Numerical root locations supplement them.

#pagebreak()
= What the corrected evidence supports <corrections>
The first article stated that every fundamental cycle contains one rising event under detuning. The counterexamples require narrower wording. Section 5 of the corrected edition restricts the claim to a narrow integer-centered window. Section 6 gives the sign and slope argument and the count for a centered cell. Section 8 gives the zero- and two-event example. Exact resonance permits uniform intervals for one fixed mark in internal time. The detuned examples demonstrate that a fixed total count alone establishes neither a uniform period nor one event in each arbitrarily placed one-turn interval. The material reading also depends on the selected Hamiltonian, as in the clock-mass discussion of #cite(<clock>, form: "prose"), Eq. (3.5).

Two other changes make the derivation independently checkable. First, for the difference $N^a_(c d)$ of the two torsion-free connections, write $T_c=N^d_(c d)$. The metric density has weight one. Subtracting its two connection derivatives gives
$ N^a_(c d) h^(d b)+N^b_(c d) h^(a d)-T_c h^(a b)=0 . $
Contraction with $h_(a b)$ yields $(2-4)T_c=0$. Metric compatibility and torsion-free uniqueness give the Levi-Civita connection. Second, the article specifies seven exact derivative checks and the full 96-term series recipe for the shift in cycles. An independent rational evaluation of that recipe bounds the shift by
$ 2.753878223195834 < S < 2.753878223195835 . $
Before rounding the enclosure is narrower than $5 times 10^(-32)$ cycle. The lower and upper stop phases still exclude partial terminal upward windows under the assigned errors.

The scientific assessment compared all eleven accepted claim statements to the fixed second edition. The complete source text now addresses the three reading defects above. In the human claim map the shared-source proof covers lines 43–57, including the deformation variation, canonical rate and energy cancellation. The finite theorem's statement covers lines 152–155, including all five equalities. The typed result map points to the corrected proof passages and keeps the exact Lean declaration for the finite theorem. Its proof concerns local mode energy, two forces and the two signed dial quantities. Neither the arbitrary-interval claim nor the repaired decimal recipe changes that declaration. The revised attribution also credits the common resonant preparation separately from its application to independently detuned springs.

The senior rehashed all 71 files listed in the fixed reader package and checked 54 human and 128 typed source-span occurrences. All three affected first-edition versions have a scientific disposition against the corrected assets. The original reviewer addressed its Board message to the manager. The manager subsequently referred those same three target hashes to the senior, and the senior's official assessment of that referral records zero pending targets. The distinct independent reader and technical publication decisions retain their own scope.

#set text(size: 9pt)
#bibliography("references.bib", style: "apa", title: [Primary source])
