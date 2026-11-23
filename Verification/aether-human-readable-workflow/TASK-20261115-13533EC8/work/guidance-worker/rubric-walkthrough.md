# Staged rubric walkthrough

The guidance worker compared the prompts and worked explanations against the
retained declarations and Typst sources in the staged verification record.
These checks exercise the wording and expected finding locations.

| Case | Reading dependency and reconstruction | Exact scientific comparison | Finding the prompts require if it is omitted |
| --- | --- | --- | --- |
| Observer projector, orthogonality | At claim-setup a reader records a real vector space, bilinear form, ordered slot, \(c>0\), and \(g(u,u)=-c^2\). At claim-orthogonal, bilinearity in the second slot exposes a scalar multiple of the normalization and the two terms cancel. | GRBenchmark.restProjector, GRBenchmark.restProjector_orthogonal, and retained Typst result-orthogonal and eq-cancellation. | If a later portable part omits the normalization or which slot the pairing uses, record an unresolved prerequisite or reviewer-supplied repair at that part. Fidelity checks the exact ordered hypotheses even if the conclusion sounds plausible. |
| Observer projector, idempotence and witness | At claim-idempotent, the second application of \(P\) uses the result-orthogonal identity to remove its added term. At claim-witness, the concrete bilinear form with \(c=1,\ u=(1,0)\) gives \(g(u,u)=-1\) and fixes \((0,1)\). | GRBenchmark.restProjector_idempotent, projectorExample_admissible, and projectorExample_fixed, and retained Typst result-idempotent and eq-witness-fixed. | The fixed example supports a nonzero fixed vector for this instance. The prompts call for a finding if a paper extends it to a general rank, image positivity, global slicing or source recovery. |
| Dynamics coefficient | At dynamics-coefficient-ratio, the reader identifies the two prefactors and the nonzero premises for cancellation. The factorized coefficient supplies both implications. | Action.gravitationalPrefactor, MetricVariation.bulkCoefficient, EinsteinEquation.coefficient_ratio and EinsteinEquation.pointwise_field_equation. The three component slots in the latter are real scalars. | Missing \(c\ne0\), \(\pi_{\mathrm{arg}}\ne0\), or \(G\ne0\) changes the reported checked scope. A tensor assertion relying only on this calculation requires distinct support. |
| Dynamics upstream argument | At dynamics-action and dynamics-bulk-variation, the reader identifies the adopted action, length-valued coordinate convention, compact support, and the passage from an integral statement to a pointwise coefficient via the fundamental lemma. | Dynamics Typst labels dynamics-action, dynamics-matter-variation, dynamics-bulk-variation, dynamics-coefficient-ratio and dynamics-coefficient-boundary. The Lean theorem begins with the local scalar coefficient. | Reporting the scalar equivalence as a formalized proof of the geometric variation or fundamental lemma masks an open upstream formal obligation. A boundary condition supplied by the reviewer requires a recorded defect. |

For reconstruction, the complete scoped rubric comes from the heading
“Independent reconstruction” up to the next level-two heading. It supplies no
worked answers or target-specific facts about either example. The worked
sections follow the layout section and belong to the authoring source path.
Record the exact pinned file, section span and delivered-byte hash before an
isolated reviewer opens the reader packet. The current check observes the
separation of these text inputs. Later observed native assignments must
qualify prior exposure, actual delivery and first-pass independence.

The layout form requires part, PDF, rendered-page, observer and inspected
feature evidence for each page. A missing page leaves review pending.
A changed prerequisite affects the manuscript, reconstruction and technical
review that depended on it. A reflowed PDF additionally requires the affected
page observations again. This guidance walkthrough covers requirements for
later acceptance. The retained records are the sources for the examples.
