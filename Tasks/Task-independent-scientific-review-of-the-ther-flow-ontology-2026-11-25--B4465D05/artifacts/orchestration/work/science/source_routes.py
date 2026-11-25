"""Regenerate the edition, rendered passage and Part 4 crosswalk from the frozen bytes."""
import hashlib
import json
import re
import unicodedata
from pathlib import Path
import pymupdf

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "Research/manuscript-family.json").is_file())
MANIFEST = ROOT / "Verification/independent-scientific-review/TASK-20261125-B4465D05/manager/evidence/works.json"
REFERENCE = "6e9c1344c252a226207712403e699416bcc8ce00835e12497f501e833bd99a20"
KEYS = {
 "F": ("untyped", "nonempty", "reconstruction", "time orientation", "endpoint", "universal entailment"),
 "D": ("stress-energy", "fundamental lemma", "finite-boundary", "spatial coefficient", "matter"),
 "C": ("first-class", "quadratic energy", "nonzero", "well-posed", "kinetic"),
 "G": ("Raychaudhuri", "linear in", "coordinate acceleration", "vorticity", "tidal", "Weyl"),
 "R": ("Einstein tensor components", "component argument", "Killing", "measurement procedure", "clock", "wavecrest"),
 "N": ("same", "matter", "clock", "additional", "source"),
 "S": ("proposed", "completed", "human", "intervention", "reconstruction", "control"),
 "O": ("matched", "feasibility", "hypothesis", "source", "closure"),
 "P1": ("source assumptions", "bulk field equation", "perturbative consistency", "quadratic"),
 "P2": ("adopted", "Friedmann", "static support", "strain", "local"),
 "P3": ("physical", "evaluation protocol", "proposed", "conditional", "source"),
 "P4": ("A04", "G05T", "G11", "R05", "S08"),
}
TAG = {"foundations":"F","dynamics":"D","consistency":"C","geometry":"G","relativistic-recovery":"R","exact-closure-note":"N","exact-closure-flagship-article":"S","exact-closure-sequence-overview":"O"}
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def normalized(s):
    s=unicodedata.normalize("NFKC",s).lower()
    return " ".join(s.replace("\u00ad","").replace("−","-").replace("‐","-").split())
def check(ref):
    assert digest(ROOT/ref["path"])==ref["sha256"],ref["path"]
    return ref["path"]
assert digest(MANIFEST)==REFERENCE
output={}
catalog=[]
for doc in json.loads(MANIFEST.read_bytes())["documents"]:
    for part in doc["parts"]:
        n=part["position"]
        code=TAG.get(doc["work"].removeprefix("aether-flow-"), "P"+str(n))
        src=check(part["editable"]);pdf=check(part["pdf"]);tex=check(doc["original"])
        p=ROOT/src
        if code.startswith("P"):
            p=p.with_name(f"{p.stem}-material.typ")
        lines=p.read_text().splitlines()
        with pymupdf.open(ROOT/pdf) as rendered:
            pages=[normalized(pg.get_text(sort=True)) for pg in rendered]
        def at(text):
            return [i+1 for i,s in enumerate(pages) if normalized(text) in s]
        output[code]=dict(work=doc["work"],edition=doc["edition"],part=n,typst=src,material=str(p.relative_to(ROOT)),retained_tex=tex,pdf=pdf,pages=len(pages),terminology={term:at(term) for term in KEYS[code]},typst_sha256=digest(p),pdf_sha256=part["pdf"]["sha256"],tex_sha256=doc["original"]["sha256"])
        if code=="P4":
            for line,x in enumerate(lines):
                m=re.match(r"\*([A-Z][A-Za-z0-9_-]+) · ([^*]+)\*",x)
                if m:
                    label=m[1]
                    catalog.append(dict(id=label,line=line+1,part4_pdf_pages=[i+1 for i,s in enumerate(pages) if re.search(r"\b"+label.lower()+r"\b",s)],published_scope=m[2]))
for f,payload in [("edition-and-page-routes.json",output),("part4-ids.json",catalog)]:
    (HERE/f).write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
print("Editions",len(output),"parts; pages",sum(v["pages"] for v in output.values()),"Part 4 claim records",len(catalog),"missing IDs", [c["id"] for c in catalog if not c["part4_pdf_pages"]])
for code,d in output.items():
    print(code,d["pages"], {k:(p[0],p[-1]) if p else '-' for k,p in d["terminology"].items()})

# Preserve the edition's exact per-ID argument and open duty beside the reader's
# signed scope judgment. A broad family verdict never discharges the narrower row.
def judgment(label):
    if label in {"F02","F04","F06","D27"}:
        return "under-specified", "Source object, admissible histories, map or operational rule specified in the retained individual duty."
    if label=="F03":
        return "unresolved", "Physical hypothesis; the admitted source example and an independent observation remain due."
    if label in {"F05","F11"}:
        return "unresolved", "Separate the supplied GR target from the unfinished source construction."
    if label in {"D02","D12"}:
        return "under-specified", "The physical prediction requires an actual chosen matter, fluid or isolated-source specification. Conditional statements remain valid."
    if label=="D08":
        return "unresolved", "Bulk equation for compact interior variations is established; a finite-boundary claim needs the selected boundary problem."
    if label in {"F07","F08","F09","F12","D28","D30","C01","C19","C20","R09","M01","M02","M03","O01"} or label.startswith("S"):
        return "supported within scope", "Definition, interpretation, reporting or method at the scope of that row. Physical realization, empirical evaluation or more complete formal acceptance needs its own evidence."
    if label in {"G04M","G05T"}:
        return "unresolved", "The indicated formal translation/attachment to the selected geometric target remains open. The pointwise algebra has a separate narrower status."
    return "supported within scope", "Conditional mathematical or benchmark argument, at the stated assumptions and the retained row's exact limits. Reopen the individual duty for stronger claims."
def level(label):
    if label in {"D03","D04","D05","D06","D07","D08","G26","G27","G28","G29","G30","G33","G34","G44","G45","G46","R04","R05"}:
        return "Selected analytic control and rational spot checks"
    if label in {"A04","F01","F02","F03","F04","F05","F06","F08","F10","D29","R03","R09","G05","G06","G07","G09","G10","G11"}:
        return "Source, explicit countermodel, or independently reconstructed algebra as documented in this candidate"
    return "Compared scope, dependencies and retained duty; no fresh declaration-level replay by this reader"
p=ROOT/output["P4"]["material"]
source_lines=p.read_text().splitlines()
review=[]
for r in catalog:
    idx=r["line"]
    end=next(i for i in range(idx,len(source_lines)) if source_lines[i].startswith("] <claim-"))
    body="\n".join(source_lines[idx:end]).strip().split("\n\n")
    status,why=judgment(r["id"])
    review.append({**r,"current_material":output["P4"]["material"],"current_pdf":output["P4"]["pdf"],"published_argument":body[0],"published_individual_duty":" ".join(body[1:]),"reader_status":status,"scope_and_consequence":why,"independent_support":level(r["id"]),"family_matrix":"claim-matrix.md","checks":"controls.md; formal-reading.md; objections.md"})
assert all(x["published_individual_duty"] for x in review)
(HERE/"part4-judgments.json").write_text(json.dumps(review,ensure_ascii=False,indent=2)+"\n")
