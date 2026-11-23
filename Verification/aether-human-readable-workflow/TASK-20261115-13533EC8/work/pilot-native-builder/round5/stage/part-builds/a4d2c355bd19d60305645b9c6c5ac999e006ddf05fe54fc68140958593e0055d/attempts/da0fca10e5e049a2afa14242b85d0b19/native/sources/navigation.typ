#let edition-id = "585742a401ec4a27a9ea90fd7c9778d1"
#let part-one-title = "Ordered orthogonality"
#let part-two-title = "Idempotence and the Dynamics coefficient"

#let navigation(position) = {
  let stem = if position == 1 { "part-0001" } else { "part-0002" }
  block(
    breakable: false,
    above: 1em,
    below: 1em,
    stroke: rgb("#cad3d9"),
    inset: (x: 10pt, y: 8pt),
    width: 100%,
  )[
    #set par(first-line-indent: 0pt, justify: false)
    #set text(size: 9pt)
    *Edition #raw(edition-id) · Part #position of 2* \
    #if position == 1 [
      First part. Next #raw("part-0002.pdf") · #part-two-title
    ] else [
      Previous #raw("part-0001.pdf") · #part-one-title. Final part.
    ] \
    Work directory in the project checkout \
    #raw("Research/Problems/observer-rest-projector/migration-v2/") \
    PDF directory inside the work directory \
    #raw("editions/observer-rest-projector-pilot/" + edition-id + "/") \
    Source and full-edition guide directory relative to the PDF directory \
    #raw("../../../human-readable-r2-g2/" + edition-id + "/") \
    Editable part #raw(stem + ".typ") · Full composition #raw("edition.typ") · Guide #raw("guide.md")
  ]
}
