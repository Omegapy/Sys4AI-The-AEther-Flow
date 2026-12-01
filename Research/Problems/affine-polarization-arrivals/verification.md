# Research and verification guide

The [paper](note.pdf) contains the argument for a first scientific reading. The files below let a reader trace which observations support the result and who made them. All Markdown links in this guide lead to bundled files. Project-relative paths inside the original machine records identify content in the separately obtained research archive.

## Scientific sources and attribution

The human mandate asked how an underlying intrinsic order might explain geometry, gravity, light and clocks, and what general relativity could imply in reverse. The director supplied the shared stationary Einstein–Maxwell generator, magnetic history, proposed Pfaffian density, affine inversion pilot and the squared transverse trial speeds 1 and 15/31. The two AI candidates independently worked from that common setup, each received its own initial scientific assessment, and a distinct senior integrated the contributions. The [accepted scientific result](evidence/accepted-result.json) identifies the scientific decision and its limits.

The [signed synthesis](evidence/synthesis.json) binds the [ten scientific claims](evidence/claims.json), both candidate versions, their separate reviews and the material determinations. The [signed dispositions](evidence/dispositions.json) explain the unrestricted field contractions, the nonphysical fixed-curvature shortcut, Gauss and subsidiary constraints, coincident roots, calibrated receiver measurements and historical attributions. They also preserve the corrected first emission rounding, the finite bound strengthened from 50 to 14, the replacement of an overbroad formal approval and the two discarded proof attempts. Native source identities and handoffs supply the authorship context for the signatures.

The director sealed independent ray and stress calculations before the candidates returned. The later rational volume-time calculation tested the actual submissions and the extra endpoint at a scalar gap of 0.01. The senior derived the scalar expansion using signed ordinary comoving distance and tested reciprocal photon–tensor transport. All were calculations on the stipulated shared background. The scientific determination covers wavefront intersections over a finite interval and continuity of a nonzero electromagnetic launch over sufficiently short rays. An integrated electromagnetic amplitude floor and a material detector threshold remain open.

With OpenSSL supporting Ed25519 raw verification, run these commands in the paper folder. The [public key](evidence/synthesis-public.pem) verifies the producer's original [synthesis signature](evidence/synthesis.sig) and [disposition signature](evidence/dispositions.sig). The claims register is hash-bound inside the signed synthesis.

```sh
openssl pkeyutl -verify -pubin -inkey evidence/synthesis-public.pem -rawin -in evidence/synthesis.json -sigfile evidence/synthesis.sig
openssl pkeyutl -verify -pubin -inkey evidence/synthesis-public.pem -rawin -in evidence/dispositions.json -sigfile evidence/dispositions.sig
```

## Qualification of the signed stress statement

The [first independent R2 reading](evidence/stress/reader-first-account.json) found that §7 labeled the restricted electromagnetic derivative as the full fixed-coordinate transverse-traceless stress. The [technical review of R2](evidence/stress/r2-fidelity.json) upheld F1. Its earlier source-only check evaluated the field derivative at fixed metric. The [six determinations](evidence/stress/r2-finding-dispositions.json) and [R3 corrections and locators](reader-findings.json) preserve the scope and disposition of each finding.

The source of the original wording is the signed synthesis, §4, page 4, line 67. The premises of C04-C6 in the [original register](evidence/claims.json) restrict the calculation to the reciprocal off-diagonal coefficients. Its original supporting sentence gives the field contribution. Read the original with the senior's [signed addendum](evidence/stress/clarification.json) and [scientific disposition](evidence/stress/scientific-disposition.json). The [two-page mathematical clarification](evidence/stress/clarification.pdf), [Typst source](evidence/stress/clarification.typ) and [bibliography](evidence/stress/references.bib) give the full derivation. The [director's independent finding](evidence/stress/director-finding.json) and [manager's signed-source readback](evidence/stress/manager-qualification.json) identify their separate controls.

The covariant plus and cross derivatives at fixed background coordinates are Bb₁ − uh₊ and Bζ − uc. With the metric fixed, the response to the incident fields is Bb₁ and Bζ, respectively. At the crossing a pure plus metric change of unit amplitude contributes −1/4. In the finite plus-screen formula the electric increment contributes a negative square to the remainder. The original magnetic-only finite calculation sets this electric increment to zero. The reciprocal transport coefficients B and −B/2, the two physical front speeds and the finite receiver events retain their prior scopes.

The senior used the [clarification key](evidence/stress/clarification-public.pem) to sign the complete [clarification manifest](evidence/stress/clarification.json) and the [scientific disposition](evidence/stress/scientific-disposition.json). The original synthesis and disposition above retain their original key and bytes. Run both additional checks from the study folder.

```sh
openssl pkeyutl -verify -pubin -inkey evidence/stress/clarification-public.pem -rawin -in evidence/stress/clarification.json -sigfile evidence/stress/clarification.sig
openssl pkeyutl -verify -pubin -inkey evidence/stress/clarification-public.pem -rawin -in evidence/stress/scientific-disposition.json -sigfile evidence/stress/scientific-disposition.sig
```

## Formal and computational scope

The [formal producer's handoff](evidence/producer.json) identifies the original proof source, target, protected exports and kernel results. A separate [domain review](evidence/domain-review.json) contains two scientific decisions from the same reviewer independent of that producer. One checks the meaning, restrictions and noncircularity of the finite model, the other checks that the model has an admissible physical instance. The four-real algebraic identity by itself establishes neither the affine field equations nor the finite receiver integrals.

The first proof replayed but exceeded the strict 8,388,608-byte export-row bound with a 12,140,218-byte row. Its successor used two multiplicative instance aliases outside the frozen inventory. The third used the existing ring projections, matched the trusted elaborated type, and passed replay and dependency inspection. The 5,124 reachable rows include two local definitions, the theorem and 5,121 imported rows matched against the reference inventories. The public proof import, its original namespace and the external archive prerequisites are in the [reproduction instructions](README.md).

The [detached replay observations](verification-runs.json) report the actual ordinary and symbolic replays, alternate-module Lean import, kernel, reference validations, Typst print and negative checks that the article author ran. The [published calculation index](arithmetic/replays.json) identifies the unchanged scientific programs. The formal and numerical observations answer different questions. The cited papers in the [scientific bibliography](references.bib) supply the historical constructions and magnetic transport antecedents.

## Compact edition and notation

The native tagged R3 print has twelve sections, the 28 core display equations, the new total-stress equation, the numerical table and six references. In the preliminary compact print a token comparison treated the Typst names `parallel` and `perp` as ordinary strings. Their mathematical meanings are the geometric symbols ∥ and ⟂. The published-size candidate restores the original native formula in the table header. Of the 245 trial conversions, 23 now use their original mathematical typesetting and 222 use checked Unicode text. Critical grouped expressions retain their mathematical structure, and comparison signs have space on both sides. In the original native source, adjacent less-than and ASCII-minus characters also formed a left arrow. This edition separates them and prints the signed condition 0.39 < −ℓ < 0.42. The qualified print and all-page inspection verify both corrections.

## Source-linked project records

The [claim map](claim-map.json) is the offline navigation path across the PDF, editable Typst and reproducible supporting calculations. The [composition](composition.json), [heading spans](labels.json), [typed results](results.json), [author's source correspondence](correspondence.json) and [research manifest](research-manifest.json) preserve the project's versioned record format. Their archive-relative sources are resolved by the project validators using the complete matching checkout. The separate [delivery record](delivery.json) identifies the qualified native PDF and its all-page layout evidence. Independent first-reader reconstruction and subsequent technical fidelity use separate, attributable records. The preserved R2 reconstruction and its technical comparison led to the stated scientific qualification. R3 is submitted for a separate affected reading and current technical comparison.
