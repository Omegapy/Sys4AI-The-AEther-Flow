#let reading-navigation(edition, work, position, count, contents, guide, next: none, previous: none) = block(
  above: 0.8em,
  below: 0.8em,
  inset: (left: 0.72em),
  stroke: (left: 0.55pt + luma(115)),
)[
  #set text(size: 9pt)
  #set par(first-line-indent: 0pt, justify: false)
  *Part #position of #count* · Edition #edition

  #contents

  #if previous != none [Previous #raw(previous). ]
  #if next != none [Next #raw(next). ]
  From this PDF directory, join these path lines without spaces.
  #stack(dir: ttb, spacing: 2pt, ..guide.map(fragment => raw(fragment)))
  #if count > 1 [The local references are at the end of this part.]
]

#let edition-link(target, destination, whole-edition, body) = {
  if whole-edition { link(target, body) }
  else { body + text(" (" + destination + ")") }
}
