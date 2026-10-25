# Native publication inputs

These editable inputs implement the shared source layer for the Lean/Typst
migration. They contain no new physical claims. The historical TeX, BibTeX and
PDF files remain at their original paths. Template compilation, citation
presentation and page layout require the real pilot's delivery and review gates.

| File | Purpose |
| --- | --- |
| `paper.typ` | A small page/title/abstract wrapper and local APA references. |
| `notation.typ` | Display equivalents of the twelve meaningful shared macros. |
| `bibliography.yml` | Sixteen native Hayagriva entries with original keys and full author lists. |
| `pins.json` | Exact local compiler/font pins and the producer contract. |

## Composition contract

Import `paper` and `references` from `paper.typ`, and the needed names from
`notation.typ`. Apply `paper.with(...)` as the document's show rule. Supply a
nonempty string `title`, the source's string `subtitle` and `short-title`, and an
ordinary editable content block as `abstract` when applicable. The body remains
native Typst in the manuscript, with its own headings, prose, mathematics and
labels. This shared layer does not generate or conceal scientific exposition.

The wrapper uses letter paper, one-inch margins, eleven-point text and the source
ink color `193244`. The source's NewTX family is replaced by the already prepared
Libertinus Serif and New Computer Modern Math fonts; exact historical line and
page breaks are not promised. All-page review must check the actual composition.
Comprehensive chapter divisions, chapter-specific counters and headings belong
to that manuscript's later composition. Definitions, propositions and remarks
remain explicitly labeled native prose blocks in the owning manuscript, with
their original statement, numbering scope and stable reference labels preserved.

The default visible footer preserves `Revised manuscript · 15 September 2026`
and `Copyright © 2026 Alexander Samuel Ricciardi · AngryOwl`. A later composition
may pass its reviewed source revision or visible credit explicitly. PDF author
metadata is always the empty tuple; it is never inferred from visible credit,
the local account or the filesystem. Creation-date metadata is omitted for
reproducibility. Document title and description use the supplied source strings.

Call `references()` once in each independently composed document. It loads the
fixed sibling `bibliography.yml` and selects Typst's built-in `apa` style. Native
`@Carroll1997` citations use that bibliography; use native `cite` with `form:
"prose"` where the source citation is grammatical text. Preserve citation scope
and supplements during each manuscript conversion. `full: true` lists uncited
entries only when the actual source requires them. No external CSL or package
lookup is part of this input layer.

## Source correspondence

The shared `TeX/shared/references.bib` and the comprehensive embedded block
(lines 6–80) are byte-identical. Every original field is represented in the
native records: journal and book information use parent entries; article eids
are string `serial-number.serial` values; DOI and arXiv identifiers retain their
schemes. Page-range endpoints are unchanged. Notes retain edition/reprint
distinctions. In particular, `Deser2004` keeps date `1970` and its 2004 reprint
note; `Gourgoulhon2010` keeps date `2010` and its revised-2011 note;
`Planck2018Parameters` keeps date `2020` and the corporate author
`Planck Collaboration`.

Names retain Hořava, Barceló, Cargèse and Lachièze-Rey; Henk van Elst uses family name
`van Elst` and given name `Henk` in the native data. Keeping the particle in the
family-name field preserves the source surname in the pinned APA output; the
separate-prefix encoding rendered `Elst` and `Elst, H. van.`. The Perlmutter title retains literal Ω and Λ.
Article identifiers `024028`, `024003`, `084008` and `A6` remain strings. Source
capitalization uses native formattable fields with the existing `verbatim` flag
inside the nested `value` map. This preserves each literal string, including
`Modern Physics Letters A`; the earlier outer flag was ignored by the pinned
parser. In `JacobsonMattingly2004`, native given names `Ted` and `David` identify
the same people consistently with the 1995/2001 entries. The original 2004
metadata prints `T.` and `D.`; those original forms and files are preserved.
The identification follows the [official Jacobson page](https://physics.umd.edu/~jacobson/)
and [official Mattingly publication list](https://ceps.unh.edu/person/david-mattingly),
not a claim that the full names were printed in the 2004 metadata.

The three lecture-note records
(`Carroll1997`, `Gourgoulhon2010`, `Gourgoulhon2007`) use native `report`; the
selected `BarceloLiberatiVisser2011` review uses `article`. These classifications
follow the cited works, replacing a literal BibTeX `online` to native `web`
translation that produced dangling year commas in the pinned APA output. The
original year-only dates, revision notes and exact selected URLs are retained;
no month, day, institution, report number or journal metadata is added. A
sixteen-entry engineering probe checks citation/reference output, journal
capitalization, the Jacobson 1995/2001/2004 reference order, all pages and blank
PDF author metadata. It does not replace the scientific pilot's current-source
rebuild and all-page review.

| Historical macro | Native name | Meaning preserved |
| --- | --- | --- |
| `\Aether`, `\Aflow` | `Aether`, `Aflow` | Æther; Æther-flow |
| `\TheoryName`, `\TheoryProgram` | `TheoryName`, `TheoryProgram` | Exact source names |
| `\Sub` | `Sub` | Calligraphic A |
| `\PhiSrc` | `PhiSrc` | Φ with upright subscript src |
| `\Order` | `Order` | Calligraphic S |
| `\Ph` | `Ph` | Φ, retaining its local source context |
| `\Proj` | `Proj` | D; never silently replaced by observer-projector P |
| `\TT` | `TT` | Upright TT |
| `\dd` | `dd` | Upright differential d |
| `\R` | `R` | Blackboard-bold R |

Use these names inside native math or as native content. Attach indices and
units explicitly in the manuscript, preserving position, sign, signature,
measure and approximation symbols. A display alias does not supply a type or a
law for source flow. Preserve each existing label identifier and citation key;
cross-paper/comprehensive label mappings remain owned by their conversion units.
The active audit's `\src` has the same display as `PhiSrc` and can select that
name when its own source is migrated.

No figure generator or figure directive was found in the scoped current corpus,
active research and product-tool scan. This layer adds none. Later source
figures must retain their data, units, captions and source credit in the owning
composition; a new affected generator requires its exact authorized owner.

## Data and dependency boundary

External text is data: pass strings to `text`, and never call `eval` on imported
values or concatenate them into generated Typst source. The bibliography uses
quoted strings and literal Unicode. Its imported fields contain no Typst math
delimiters; Hayagriva's dollar-delimited math facility is deliberately unused.
New data containing such delimiters needs an explicit literal-preservation
review, since YAML quoting alone does not disable bibliography math evaluation.
No converter, TeX engine, Biber, network service or package is needed by a build.
The one-time conversion and source-comparison scripts live only in the assigned
verification directory.

The admitted delivery owner must verify `pins.json`, provide only its declared
local font closure, disable system and embedded font discovery, and use the
qualified execution profile. The pin manifest is input data, not a build runner
or a replacement for owner admission. Native dependency discovery omits fonts;
the explicit font inventory remains part of freshness checks. Build outputs and
all-page observations belong to the actual pilot and later corpus units.
