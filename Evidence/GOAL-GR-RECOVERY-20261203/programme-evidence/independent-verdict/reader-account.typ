#set document(title: "What the affine flow model recovers", author: "Independent programme assessor")
#set page(paper: "us-letter", margin: (x: 0.85in, y: 0.71in))
#set text(font: "Libertinus Serif", size: 11.4pt)
#set par(leading: 0.52em, spacing: 0.74em)
#let ink = rgb("#1e4767")
#let local(path, words) = link("../../../../" + path, text(fill: ink, words))
#let paper(folder, words) = local("Research/Problems/" + folder + "/note.pdf", words)
#let heading(words) = block(above: 0.8em, below: 0.25em, text(size: 13.5pt, weight: "bold", words))

#text(size: 21pt, weight: "bold")[What the affine flow model recovers]

The incremental affine model recovers Einstein’s equations exactly for a local class of matter-filled spacetimes. Its equations determine a metric, which gives distances and proper times. Pressureless matter follows geodesics, a running comoving oscillator keeps proper time, and weak Maxwell signals follow the metric’s light cone. The result covers short evolutions with positive density, compatible material clocks and a regular curvature reconstruction, before different dust trajectories cross. #paper("affine-incremental-cauchy-evolution", [Nonlinear evolution, §§2–10.])

The original Æther-Flow proposal supplies a smooth four-dimensional manifold and an intrinsic order whose mathematical type is still unspecified. The affine model adds a connection, a directed particle current, clocks, fields and a law for their interaction. Its equations can be rewritten in the Einstein–Palatini form. Why the original order should lead to these ingredients remains open. Excluding individual alternatives leaves that question open for other completions. #local("Research/Problems/source-boundary-audit/migration-v2/audit-final.typ", [Original premise audit, §§1–3.])

#heading[What the tests settle]
*Vacuum.* An exact family of dust solutions approaches an empty spacetime with genuine tidal curvature. Limiting clock data can fix its scale. At zero current the original action loses its first variation. A changed law with independent metric momentum and a density multiplier admits local Ricci-flat geometries, including labels for clocks with no particles to carry them. #paper("affine-vacuum-coverage-and-scale", [Vacuum study, §§4–11.])

*Magnetic coupling.* In the tested family, any positive fraction of the direct coupling gives an unstable short-wavelength compression throughout the weak magnetic interval. The incremental endpoint survives this test. A different interaction reproduces that material response while splitting the travel times of two light polarizations. The compression experiment alone therefore leaves the optical law open. #paper("affine-magnetic-compression-selection", [Coupling study, §§7–11.])

*The reverse direction.* A smooth rotating dust solution satisfies Einstein’s constraints but defeats every choice of the original oscillator near a particular zero of its rotation. One new pair of material labels suffices locally when the clocks can be prepared freely. Two pairs can be necessary when the readings have already been prescribed. The added labels move with the matter, preserve its stress and keep the prescribed clocks and particle count on that solution. #paper("affine-clock-lift-correspondence", [Clock correspondence, §§3–7.])

#heading[What could be observed]
Two admissible dust preparations can agree on every loop in the specified finite timing array and differ on whether the original clocks fit near the center. To distinguish them by this method, a measured array needs a located rotation zero or a certified search for one, timing calibration, and independent bounds on how rapidly rotation varies between clocks. The studies supply predictions and error budgets. They contain no measurements of a physical clock array. #paper("affine-clock-lift-correspondence", [Clock correspondence, §§8–11.])

#text(size: 9pt, fill: rgb("#47545d"))[Independent goal assessment of four accepted studies. Versioned sources, checks and criterion decisions accompany this account in #link("verdict.json")[verdict.json].]
