"""Native-authored bounded proposal; semantic content comes only from frozen request."""
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path.cwd()
OUT = ROOT / 'Verification/aether-complete-initialization/work/W-KNOWLEDGE-G2'
REQUEST_PATH = 'control_records/ontology/generation/ONTGEN-c9fb70166785406a90af979e474c73a6/request.json'
raw = (ROOT / REQUEST_PATH).read_bytes()
assert hashlib.sha256(raw).hexdigest() == '110507e90f65a3dcbc23dd15f26a8a2bee9bdec73b1960a69cce6ed817934912'
request = json.loads(raw)

def canon(x):
    return (json.dumps(x, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + '\n').encode()
def sha(x):
    return hashlib.sha256(x).hexdigest()
def save(name, x):
    p = OUT/name
    p.write_bytes(canon(x))
    return {'path':str(p.relative_to(ROOT)), 'sha256':sha(p.read_bytes())}
def source(i):
    return {k:request['sources'][i][k] for k in ('path','sha256','locator')}
def refs(*indices):
    return [source(i) for i in dict.fromkeys(indices)]
N = 'urn:sys4ai:ontology:project:sys4ai-the-aether-flow:'
C = 'urn:sys4ai:ontology:core:'
def ident(x):
    return x if x.startswith('urn:') else N+x

targets = {t['path']:t for t in request['target_documents']}
project_path = 'ONTOLOGY/modules/project/project.jsonld'
binding_path = 'ONTOLOGY/bindings/bindings.jsonld'
graph = json.loads(targets[project_path]['content'])
bindings = json.loads(targets[binding_path]['content'])
old_ids = {r['@id'] for r in graph['@graph']+bindings['@graph']}
new_records = []
coverage = {'family':[], 'concepts':[], 'processes':[], 'representative_traversals':[]}

def add(key,label,definition,sources,typ='OntologyConcept',kind='concept',scope=None,examples=None,bind=False):
    r={'@id':ident(key),'@type':[C+typ], 'kind':kind,'label':label,'definition':definition,
       'lifecycle':'approved','module':'project','fact_kind':'asserted','sources':sources}
    if scope: r['scope_note']=scope
    if examples: r['examples']=examples
    graph['@graph'].append(r);new_records.append(r)
    if bind:
        b={'@id':ident('binding-'+key),'@type':[C+'SourceBinding'],'kind':'binding','label':label+' evidence',
           'definition':'Exact selected source evidence describing '+label+'.','lifecycle':'approved',
           'module':'project','fact_kind':'asserted','entity':ident(key),
           'binding_type':'skill' if typ=='Skill' else 'artifact','sources':copy.deepcopy(sources)}
        bindings['@graph'].append(b);new_records.append(b)
    return ident(key)

def rel(key,subject,predicate,obj,label,definition,sources,scope=None):
    r={'@id':ident(key),'@type':[C+'Relationship'],'kind':'relation','label':label,
       'definition':definition,'lifecycle':'approved','module':'project','fact_kind':'asserted',
       'subject':ident(subject),'predicate':ident(predicate),'object':ident(obj),'sources':sources}
    if scope:r['qualifiers']={'scope':scope}
    graph['@graph'].append(r);new_records.append(r)
    return r['@id']

def pred(key,label,definition,domain,ranges,sources,acyclic=False):
    r={'@id':ident(key),'@type':[C+'RelationshipType'],'kind':'predicate','label':label,
       'definition':definition,'lifecycle':'approved','module':'project','fact_kind':'asserted',
       'domain':[C+t for t in domain],'range':[C+t for t in ranges],'acyclic':acyclic,
       'cardinality':{'min':0,'max':None},'qualifiers':{'scope':{'required':False,'type':'string'}},'sources':sources}
    graph['@graph'].append(r);new_records.append(r)

pred('manuscript-in-family','Manuscript belongs to family','An identified manuscript is one of the nine documents in the selected family inventory.',['Artifact'],['OntologyConcept'],refs(9))
pred('has-pdf-companion','Has PDF companion','An editable manuscript has the corresponding named PDF reading companion recorded by the family inventory. This relation alone does not establish current build or visual acceptance.',['Artifact'],['Artifact'],refs(9,11),True)
pred('build-requires','Build requires','A standalone manuscript requires the selected shared preamble or bibliography listed as a build dependency. This is a document-build dependency, not a physical implication.',['Artifact'],['Artifact'],refs(9,11,12),True)
pred('contains-scientific-content-of','Contains scientific content of','The comprehensive manuscript contains the corresponding standalone scientific content according to the reading guide and inventory; no new byte-for-byte equivalence audit is asserted.',['Artifact'],['Artifact'],refs(9,10,11),True)
pred('reports-research-outcome','Reports research outcome','A retained research artifact records the named outcome category under its exact assumptions and limits.',['Artifact'],['OntologyConcept'],refs(19,20))

add('research-purpose','Æther-Flow research purpose','Investigate whether a precisely specified development of the source ontology recovers a declared part of General Relativity or admits a scoped negative result, and evaluate independently checkable AI-assisted research progress.',refs(15,10),scope='The source proposal is not established physical reality. The manuscripts report neither a source-to-GR derivation, a universal impossibility theorem nor completed AI evaluation results.',bind=True)
add('manuscript-family','Æther-Flow manuscript family','The canonical comprehensive manuscript and eight standalone manuscripts contain the project scientific starting point, adopted GR calculations, stated limitations and proposed research protocol.',refs(9,10,11),scope='Nine manuscript identities; the comprehensive source contains eight scientific chapters and an embedded bibliography. The standalone papers share a preamble and bibliography. Scientific claims remain in TeX.',bind=True)
rel('purpose-family','research-purpose',C+'relatedTo','manuscript-family','Research purpose and manuscript family','The manuscript family is the reference set for the project research purpose.',refs(10,15),'Research reference set, not completed evaluation evidence')
add('shared-manuscript-preamble','Shared manuscript preamble','The eight standalone manuscripts use this shared package, formatting and notation source, including biblatex with the Biber backend and APA style.',refs(12,11),typ='Artifact',kind='instance',scope='Notation macros do not supply physical assumptions or laws.',bind=True)
add('shared-manuscript-bibliography','Shared manuscript bibliography','The selected bibliography is the shared bibliographic dependency for the eight standalone manuscripts; the comprehensive source embeds the bibliography.',refs(13,12,9,17),typ='Artifact',kind='instance',scope='Bibliography membership does not independently establish support for a scientific claim.',bind=True)
family = json.loads(request['sources'][9]['content'])
labels = ['Æther-flow Ontology and Relativistic Framework','Gravitational Degrees of Freedom and Perturbative Consistency','Effective Dynamics and Matter Coupling','Æther-flow as an Interpretation of General Relativity','The Exact-GR Benchmark','Overview of the Æther-flow Framework','Ontology: Foundations','Observer Congruences and the Geometry of Flow','Relativistic Recovery and Operational Predictions']
for i,d in enumerate(family['documents']):
    key='manuscript-'+d['document_id'];pdf=key+'-pdf'
    add(key,labels[i],d['role'],refs(i,9,10 if i==0 else 11),typ='Artifact',kind='instance',scope='Scientific content is retained in the selected TeX. Inventory scientific_status is '+d['scientific_status']+'; a readable or built document does not prove its scientific claims.',examples=['TeX: '+d['entrypoint']['path'],'TeX SHA-256: '+d['entrypoint']['sha256']],bind=True)
    delivery=d['current_delivery']
    add(pdf,labels[i]+' — PDF companion','The family inventory identifies this manuscript PDF companion and records separate historical and delivery-edition references.',refs(9),typ='Artifact',kind='instance',scope='The PDF location and edition hash are inventory facts. Per-document build and visual status are reported as '+d['build_status']+' and '+d['visual_status']+'; the inventory-level delivery_limit also withholds a current-delivery assertion. This proposal does not resolve that disclaimer or requalify the PDF.',examples=['Canonical companion: '+d['pdf_path'],'Recorded delivery edition: '+delivery['pdf']['path'],'Recorded delivery PDF SHA-256: '+delivery['pdf']['sha256'],'Historical original: '+d['original_pdf']['path'],'Historical original SHA-256: '+d['original_pdf']['sha256'],'Historical original status: '+d['original_pdf_status']],bind=True)
    rel('family-member-'+d['document_id'],key,'manuscript-in-family','manuscript-family',labels[i]+' family membership','The exact family inventory lists this manuscript among its nine documents.',refs(9))
    rel('companion-'+d['document_id'],key,'has-pdf-companion',pdf,labels[i]+' companion','The inventory pairs the selected TeX entrypoint with the named canonical PDF and separately recorded delivery edition.',refs(9))
    dep_edges=[]
    if i:
        for dep in ['shared-manuscript-preamble','shared-manuscript-bibliography']:
            dep_edges.append(rel('dependency-'+d['document_id']+'-'+dep,key,'build-requires',dep,labels[i]+' dependency','The inventory explicitly records this shared build dependency for the standalone manuscript.',refs(9,11,12),'Build dependency only'))
        rel('overlap-'+d['document_id'],'manuscript-aether-flow-ontology','contains-scientific-content-of',key,'Comprehensive overlap with '+labels[i],'The reading guide identifies the comprehensive manuscript as containing the same scientific content as the eight standalone papers, organized into chapters.',refs(9,10,11),'Reading-guide assertion retained; no new equivalence audit')
    coverage['family'].append({'document_id':d['document_id'],'ontology_id':ident(key),'pdf_id':ident(pdf),'source':d['entrypoint'],'pdf_path':d['pdf_path'],'recorded_delivery_pdf':delivery['pdf'],'role':d['role'],'dependencies':d['dependencies'],'dependency_edges':dep_edges,'sources':refs(i,9,10 if i==0 else 11)})

concepts=[
('source-manifold','Smooth source manifold','The source assumption is a smooth four-dimensional manifold A, explicitly distinct from physical spacetime.',refs(25,15),'Source premise; four-dimensionality does not supply a metric, dynamics or clocks.'),
('source-order','Unresolved source order','Phi_src is a placeholder for source order or evolution whose mathematical type, parameter domain, composition law, generator, stochastic rule, gauge interpretation and physical clock are not specified.',refs(25),'Unresolved source notion; it is not identified with the GR observer velocity.'),
('missing-source-dynamics','Missing source dynamics','The current source assumptions do not specify a source evolution law or a complete source dynamical theory.',refs(25,14),'A gap in the supplied source proposal; it is not a no-go theorem for all completions.'),
('missing-source-metric','Missing source metric reconstruction','A rule reconstructing physical spacetime geometry and its metric from the source assumptions is not supplied.',refs(25,27,15),'Adopted benchmark geometry cannot silently fill this gap.'),
('missing-source-clock','Missing source clock rule','S-time expresses an intended account of ordered change and temporal experience, but is not calibrated to benchmark proper time; a physical source clock rule is absent.',refs(26,15),'The benchmark proper-time relation is a target, not a source derivation.'),
('source-action-ingredients','Source action obligations','A source action would require specified source configurations, an integrable density or top-degree form, admissible variations and boundary assumptions; the schematic action supplies none of these by itself.',refs(27),'No metric or volume measure may be silently imported as a source premise.'),
('observer-flow','Observer flow in the benchmark','A normalized timelike congruence has expansion, shear, vorticity and acceleration within the adopted GR geometry; these quantities presuppose its metric and selected observers.',refs(14,7),'No identification with the untyped source order and no extra source mode count or source consistency result follows.'),
('exact-closure','Exact closure benchmark choice','Exact closure adopts the classical GR effective gravitational model as the comparison target; it does not construct the missing source-to-spacetime bridge.',refs(26,15),'Observational equivalence also fixes matter, constants, allowed solutions, initial/boundary data and measurement rules.'),
('causal-reconstruction-target','Causal reconstruction target','A source investigation may seek a causal relation under declared assumptions, reconstruction and validity conditions.',refs(27,16),'A local causal result does not automatically recover a clock, metric dynamics or full GR.'),
('metric-reconstruction-target','Metric reconstruction target','A source investigation may seek a spacetime metric from its defined source data and map.',refs(27,15),'Constructing a metric alone does not derive its Einsteinian dynamics or universal matter coupling.'),
('clock-reconstruction-target','Clock reconstruction target','A source investigation must explain operational durations and relate source order or S-time to the benchmark proper-time rule under stated conditions.',refs(26,27),'Causal structure or a renamed clock formula is insufficient without its specified source support.'),
('dynamics-reconstruction-target','Gravitational dynamics target','A dynamics-recovery claim must derive its declared Einsteinian gravitational dynamics from independently specified source assumptions, with any approximations and additions stated.',refs(2,27),'Consequences of the separately adopted Einstein–Hilbert action are benchmark calculations.'),
('matter-coupling-target','Universal matter coupling target','Source recovery must separately address the specified ordinary matter sector and its common metric coupling.',refs(26,27),'Merely naming a matter action does not fix predictions or guarantee healthy propagation for arbitrary choices.'),
('full-gr-recovery-target','Full specified GR recovery target','Full recovery must name the GR model, matter sector, constants, admissible solution class, initial/boundary data and operational measurement rules that are to agree.',refs(26,8,16),'A selected solution or finite comparison does not establish the full specified target; exact, approximate and asymptotic claims retain their regimes.'),
('fixed-assumption-audit','Fixed-assumption audit','An investigation checks what follows from the frozen source assumptions and declared methods while keeping those premises unchanged.',refs(27,16,15),'Missing source laws remain missing; importing a metric or target action changes the assumptions.'),
('open-construction','Open construction','An authorized investigation may add definitions or laws, recording each addition, its source, purpose, status and dependencies and stating the strengthened assumptions of the resulting claim.',refs(27,16,15),'A new assumption creates a new affected baseline and must not silently import the target as its derivation.'),
('verified-derivation','Verified derivation','The named target follows from the declared assumptions with relevant checks and nonvacuity support, at the stated recovery extent and conditions.',refs(16,27,15),'Outcome category, not a claim that source-to-GR recovery has occurred.'),
('counterexample-to-entailment','Counterexample to entailment','An admissible example satisfies the hypotheses and violates the stated conclusion, showing that the assumptions do not force it.',refs(16,27,15),'It does not exclude every compatible completion.'),
('scoped-obstruction','Scoped obstruction','A supported exclusion argument rules out the specified model or reconstruction class under explicit conditions.',refs(16,27,15),'It does not automatically exclude every future source ontology.'),
('unresolved-search','Unresolved search','No verified derivation or valid negative argument has been obtained within the actual investigation bounds.',refs(16,27,15,19,20),'Search failure is not impossibility. In the retained textual audit this classification means unresolved source recovery; no search campaign occurred.'),
('source-nonvacuity','Source nonvacuity obligation','A source specification must admit models or explicitly retain model existence as unresolved; inconsistent or unspecified premises earn no physical recovery credit.',refs(15,16,19),'The retained audit realizes the smooth-manifold clause with R^4 but leaves full source existence and consistency unresolved.'),
('scientific-status-separation','Independent research and delivery statuses','Source origin, argument/outcome, scientific review, computation, formal checking, editorial review, build, visual review, Task lifecycle and distribution are separately tracked dimensions.',refs(16,17,18),'A graph validation, Task acceptance, compiled PDF or agent agreement does not strengthen the scientific claim.'),
('research-system-case-study','AI-assisted research case study','The research-system objective is independently checkable progress on the declared physics question with actual sources, assumptions, settings, resources, independent checking and human intervention recorded.',refs(15,16,3),'One ontology does not establish general scientific competence; the manuscripts report no benchmark scores or completed system evaluation.')]
for key,label,definition,ss,scope in concepts:
    add(key,label,definition,ss,scope=scope,bind=True)
    coverage['concepts'].append({'id':ident(key),'sources':ss,'status':scope})

for key in ['source-manifold','source-order']:
    rel(key+'-source-structure',key,C+'broader','source-structure','Source premise within source structure','This is a named part of the manuscript source proposal.',refs(25),'Premise description, not established physics')
for key in ['missing-source-dynamics','missing-source-metric','missing-source-clock','source-action-ingredients']:
    rel(key+'-source-structure',key,C+'relatedTo','source-structure','Source obligation for '+key.replace('-',' '),'The selected source proposal explicitly leaves this obligation unfilled.',refs(14,15,27),'Unresolved source obligation')
for key in ['causal-reconstruction-target','metric-reconstruction-target','clock-reconstruction-target','dynamics-reconstruction-target','matter-coupling-target','full-gr-recovery-target']:
    rel(key+'-reconstruction',key,C+'broader','source-target-reconstruction','Target within reconstruction scope','The manuscripts and research policy distinguish this target from other recovery claims.',refs(27,16),'Target distinction only')
    rel(key+'-benchmark',key,C+'relatedTo','effective-gr-benchmark','Recovery target and adopted benchmark','The separately adopted GR model provides the declared comparison target under its stated scope.',refs(26,27,16),'No source-to-target implication asserted')
for key in ['verified-derivation','counterexample-to-entailment','scoped-obstruction','unresolved-search']:
    rel(key+'-category',key,C+'broader','bounded-research-outcome','Outcome category '+key.replace('-',' '),'This is one of the four distinct outcome categories in the source note and policy.',refs(16,27))
rel('exact-closure-benchmark','exact-closure',C+'relatedTo','effective-gr-benchmark','Exact closure and adopted GR','Exact closure is the stated choice of effective GR benchmark.',refs(26,15),'Benchmark choice, not derived recovery')
rel('observer-flow-benchmark','observer-flow',C+'relatedTo','effective-gr-benchmark','Observer congruence within adopted GR','Observer-flow quantities use the adopted metric and observers.',refs(14,7),'Effective interpretation only')
rel('research-mode-comparison','fixed-assumption-audit',C+'relatedTo','open-construction','Research-mode boundary','Fixed-assumption work preserves frozen premises; open construction separately records authorized additions.',refs(16,27,15),'Neither mode may silently import the target')
rel('reconstruction-nonvacuity','source-target-reconstruction',C+'relatedTo','source-nonvacuity','Reconstruction existence obligation','Physical recovery requires admissible source models or an explicitly unresolved existence obligation.',refs(15,16,19),'Nonvacuity requirement')
rel('purpose-research-use','research-purpose',C+'relatedTo','research-system-case-study','Research purpose and system evaluation','The source documents pair the physics inquiry with a proposed assessment of checkable AI-assisted progress.',refs(15,3))

discussion = {0:['source-structure','effective-gr-benchmark','bounded-research-outcome'],1:['effective-gr-benchmark','scoped-obstruction','counterexample-to-entailment'],2:['effective-gr-benchmark','dynamics-reconstruction-target','matter-coupling-target'],3:['source-structure','fixed-assumption-audit','open-construction','research-system-case-study'],4:['source-structure','effective-gr-benchmark','source-target-reconstruction','bounded-research-outcome'],5:['research-purpose','manuscript-family','fixed-assumption-audit','open-construction'],6:['source-manifold','source-order','source-target-reconstruction','counterexample-to-entailment'],7:['observer-flow','metric-reconstruction-target'],8:['full-gr-recovery-target','clock-reconstruction-target','effective-gr-benchmark']}
for i,keys in discussion.items():
    doc='manuscript-'+family['documents'][i]['document_id']
    for key in keys:
        rel(doc+'-describes-'+key,doc,C+'describes',key,labels[i]+' discusses '+key.replace('-',' '),'The selected manuscript abstract or family reading guide explicitly describes this concept or research distinction.',refs(10 if i==0 else i),'Source-described subject; no new scientific validation')

add('retained-source-boundary-audit','Retained source-boundary audit','The retained fixed-assumption textual audit identifies the displayed Einstein equation as a consequence within the adopted effective benchmark and identifies the missing source reconstruction. It leaves source recovery unresolved.',refs(19,20),typ='Artifact',kind='instance',scope='The result record reports checked_within_stated_scope scientific review, supported independence, unresolved_search outcome, unresolved nonvacuity and source_to_target_claim=false. No source theory counterexample, universal obstruction, empirical validation, search campaign, computation or formal check is claimed.',examples=['Editable statement: Research/Problems/source-boundary-audit/source-v1/audit.tex','Result record: Research/Problems/source-boundary-audit/results.json'],bind=True)
for key in ['source-structure','effective-gr-benchmark','fixed-assumption-audit','source-nonvacuity','source-target-reconstruction']:
    rel('audit-describes-'+key,'retained-source-boundary-audit',C+'describes',key,'Audit describes '+key.replace('-',' '),'The retained audit explicitly assesses this premise, target or obligation under its unchanged source boundary.',refs(19,20),'Bounded textual audit only')
rel('audit-reports-unresolved','retained-source-boundary-audit','reports-research-outcome','unresolved-search','Audit records unresolved source recovery','The exact result record classifies the retained audit as unresolved_search; the TeX explains that no search campaign occurred and no source derivation or negative theorem was established.',refs(19,20),'Scoped result, not physical impossibility')
rel('note-audit','manuscript-aether-flow-exact-closure-note',C+'relatedTo','retained-source-boundary-audit','Benchmark note and retained audit','The retained audit investigates the unchanged source assumptions and target-origin boundary of The Exact-GR Benchmark.',refs(19,20),'Exact manuscript version named in the audit')
coverage['representative_traversals']=[
 {'ids':[ident('manuscript-aether-flow-exact-closure-note'),ident('source-structure'),ident('retained-source-boundary-audit'),ident('unresolved-search')],'directions':['outgoing describes','incoming describes','outgoing reports-research-outcome'],'claim':'The manuscript states source assumptions; the retained audit describes the same assumptions and records unresolved source recovery. No source-to-GR derivation or universal obstruction is asserted.'},
 {'ids':[ident('manuscript-aether-flow-dynamics'),ident('dynamics-reconstruction-target'),ident('source-target-reconstruction'),ident('retained-source-boundary-audit'),ident('unresolved-search')],'directions':['outgoing describes','outgoing broader','incoming describes','outgoing reports-research-outcome'],'claim':'The dynamics paper supplies a target; the audit identifies the missing source reconstruction and its unresolved outcome.'}]

# Source artifacts let process entries resolve current supported documentation.
for key,label,idx,typ in [
 ('physics-workflow-source','Physics workflow entry',18,'Artifact'),
 ('physics-research-policy-source','Physics research policy source',16,'Artifact'),
 ('physics-publication-policy-source','Physics publication policy source',17,'Artifact'),
 ('memory-owner-source','Memory owner instruction source',21,'Artifact'),
 ('memory-owner-skill','Memory owner skill',21,'Skill'),
 ('ontology-owner-source','Ontology owner instruction source',22,'Artifact'),
 ('ontology-owner-skill','Ontology owner skill',22,'Skill'),
 ('session-maintenance-source','Curator session maintenance entry',23,'Artifact')]:
    add(key,label,'The selected project-local source describes its existing workflow, scope and ownership boundaries.',refs(idx),typ=typ,kind='instance',scope='Discovery grants no execution, write or publication authority.',bind=True)
processes=[
 ('research-workflow','Physics research intake and execution','An explicitly authorized research Task freezes question, exact source, assumptions, mode, reconstruction, target, regime, outputs, methods and resource bounds. The Director and activated manager preserve current ownership, role fit, native receipts, equal settings and independent contexts.',refs(18,16),'The existing Task owner controls activation and current canonical ownership. A bounded investigation and a proof-required objective have different completion conditions.','physics-workflow-source'),
 ('research-review','Physics review and outcome handoff','Category-required independent reviewers and senior assess exact current candidates; the manager directly checks the integrated result and its supported outcome. Handoffs retain editable TeX, current PDFs, evidence, partial results, failed routes, objections and justified continuation.',refs(18,16),'Review, synthesis, acceptance and scientific outcome remain separate; material changes stale affected gates. The existing category team cannot be reduced by discussion or a graph entry.','physics-research-policy-source'),
 ('manuscript-delivery','Manuscript build, visual review and promotion','Build from declared exact inputs in dedicated staging with compatible bibliography and Biber handling, bounded execution and diagnosed recovery. A successful build remains pending until every delivered page is visually reviewed; current-writer promotion binds exact source, dependency, build, PDF and rendered-page versions.',refs(17,18),'Build success does not establish scientific correctness or distribution permission. Preserve the last good PDF as historical when current delivery fails.','physics-publication-policy-source'),
 ('memory-knowledge','Memory finding review and publication','Workers return evidence-backed draft findings within their assignments. The current Director or confirmed manager reviews and publishes only under the memory owner’s exact grant, current authority and source/version checks; lookup remains read-only.',refs(21,16),'Capture preference, current authority and exact publication receipts remain separate. Draft proposals do not enter active recall and no backend or service is provisioned by lookup.','memory-owner-skill'),
 ('ontology-knowledge','Ontology meaning review and publication','Prepare a source-backed candidate, use the ontology owner’s read-only preview and validation, and publish only after exact review with the current ontology-specific grant. The ordinary child returns evidence; approved retrieval, candidate storage, publication and exact-operation recovery remain distinct.',refs(22,16),'A prepared native request, captured candidate or accepted review alone is not publication. Locked imports and existing meanings remain protected; ontology does not prove physical claims.','ontology-owner-skill'),
 ('session-maintenance','Session Curator maintenance','At session start or return, bounded catch-up observations retain pending work. The live Director evaluates eligible work through existing owners within the selected session budget, reuses current ownership and consumes a delivery only after a completed owner outcome and attributable receipt.',refs(23,24),'Enabled project-session maintenance allows no unattended background AI or persistent service. Session-off wins; unavailable owners or exhausted bounds preserve pending work.','session-maintenance-source')]
for key,label,definition,ss,scope,owner_source in processes:
    add(key,label,definition,ss,typ='Capability',kind='instance',scope=scope,bind=True)
    rel(key+'-defined-by',key,C+'definedBy',owner_source.replace('-skill','-source'),label+' current entry','This selected project-local entry defines the existing process and its current boundaries.',ss)
    if key in ['research-workflow','research-review','manuscript-delivery']:
        rel(key+'-governance',key,C+'governedBy','physics-research-policy-source',label+' research boundary','The physics research policy supplies the applicable duties and preserves existing owner authority.',refs(16))
    if key in ['memory-knowledge','ontology-knowledge']:
        rel(key+'-uses-owner',key,C+'relatedTo',owner_source,label+' owner interface','The selected installed owner retains its lookup, review, publication and recovery interfaces.',ss,'Owner discovery only')
    coverage['processes'].append({'id':ident(key),'sources':ss,'current_entry_id':ident(owner_source.replace('-skill','-source')),'scope':scope})
rel('research-review-delivery','research-review',C+'relatedTo','manuscript-delivery','Review handoff and current delivery','Research handoffs require current editable TeX and context-sufficient PDF companions with separate all-page visual review.',refs(17,18),'Delivery acceptance does not replace scientific review')
rel('session-memory-owner','session-maintenance',C+'relatedTo','memory-knowledge','Session maintenance and memory owner','Session maintenance routes eligible memory work through its existing separately authorized owner and retains pending obligations.',refs(23,21))
rel('session-ontology-owner','session-maintenance',C+'relatedTo','ontology-knowledge','Session maintenance and ontology owner','Session maintenance routes eligible ontology work through its existing separately authorized owner and retains pending obligations.',refs(23,22))

# Exact tuple hashes and contained source excerpts, as required by Explorer.
def source_selector(owner,index,locator=None):
    src=source(index)
    identity={'owner_id':ident(owner),'binding_id':None,'path':src['path'],'locator':src['locator'],'recorded_sha256':src['sha256']}
    return {'owner_id':ident(owner),'reference_id':sha(canon(identity)),'extract_locator':locator}
def mapping(key,fields,ordered=False):
    result={'id':ident(key),'field_relations':{'related_documents':[{'predicate_id':C+'definedBy','direction':'outgoing'}]},'field_sources':{},'ordered_source':None}
    for field,items in fields.items():result['field_sources'][field]=[source_selector(key,*i) for i in items]
    if ordered:
        result['ordered_source']={k:v for k,v in source_selector(key,18).items() if k!='extract_locator'}
        result['ordered_source']['steps']=[{'number':i+1,'locator':loc} for i,loc in enumerate(['lines:9-11','lines:12-15','lines:16-19','lines:20-23','lines:24-27','lines:28-31','lines:32-35','lines:36-38'])]
    return result
# Select exact line passages only from each process's own admitted source reference.
process_views=[
 mapping('research-workflow',{'applicability':[(18,'lines:3-7')],'roles':[(18,'lines:16-19')],'inputs':[(18,'lines:12-15')],'outputs':[(18,'lines:20-23')],'related_skills':[(18,'lines:3-7')],'prerequisites':[(18,'lines:9-15')]},True),
 mapping('research-review',{'applicability':[(18,'lines:28-38')],'roles':[(18,'lines:28-31')],'inputs':[(18,'lines:24-31')],'outputs':[(18,'lines:32-38')],'prerequisites':[(16,'lines:95-107')] }),
 mapping('manuscript-delivery',{'applicability':[(17,'lines:31-45')],'inputs':[(17,'lines:49-63')],'outputs':[(17,'lines:72-79')],'roles':[(17,'lines:72-79')],'prerequisites':[(17,'lines:49-70'),(17,'lines:90-101')] }),
 mapping('memory-knowledge',{'applicability':[(21,'lines:8-14')],'inputs':[(21,'lines:30-34')],'outputs':[(21,'lines:53-59')],'roles':[(21,'lines:53-59')],'related_skills':[(21,'lines:15-28')],'prerequisites':[(21,'lines:45-51')] }),
 mapping('ontology-knowledge',{'applicability':[(22,'lines:8-12')],'inputs':[(22,'lines:14-16')],'outputs':[(22,'lines:16-24')],'roles':[(22,'lines:16-16')],'related_skills':[(22,'lines:10-10')],'prerequisites':[(22,'lines:16-22')] }),
 mapping('session-maintenance',{'applicability':[(23,'lines:3-14')],'inputs':[(23,'lines:16-27')],'outputs':[(23,'lines:59-67')],'roles':[(23,'lines:29-36')],'prerequisites':[(23,'lines:38-52'),(24,None)] })]
explorer={'schema_version':1,'project_id':request['project_id'],'presentation_version':1,
 'starting_ids':[ident(k) for k in ['research-purpose','manuscript-family','source-structure','effective-gr-benchmark','source-target-reconstruction','bounded-research-outcome','retained-source-boundary-audit','research-system-case-study','research-workflow','manuscript-delivery','memory-knowledge','session-maintenance']],
 'categories':[{'id':'manuscripts','label':'Manuscripts and companions','type_ids':[],'entry_ids':[x[k] for x in coverage['family'] for k in ['ontology_id','pdf_id']]},
 {'id':'physics','label':'Assumptions, targets and outcomes','type_ids':[],'entry_ids':[ident(k) for k in ['source-structure','effective-gr-benchmark','source-target-reconstruction','bounded-research-outcome']]+[x['id'] for x in coverage['concepts']]},
 {'id':'research-processes','label':'Research and operating processes','type_ids':[],'entry_ids':[x['id'] for x in coverage['processes']]}],
 'predicate_labels':[{'predicate_id':ident(k),'forward':f,'inverse':i} for k,f,i in [('manuscript-in-family','belongs to manuscript family','includes manuscript'),('has-pdf-companion','has recorded PDF companion','is the recorded PDF companion of'),('build-requires','requires build dependency','is a build dependency of'),('contains-scientific-content-of','contains scientific content of','has scientific content included in'),('reports-research-outcome','reports research outcome','is the research outcome reported by')]],
 'process_views':process_views,'limits':{}}
assert len(explorer['categories'][1]['entry_ids'])<=32
changes=[]
for path,doc in [(project_path,graph),(binding_path,bindings)]:
    content=canon(doc).decode();assert len(content.encode())<=250000,(path,len(content.encode()))
    changes.append({'path':path,'expected_sha256':targets[path]['sha256'],'content':content,'sha256':sha(content.encode())})
candidate={'schema_version':1,'operation_id':'ONTOP-AETHER-KNOWLEDGE-G2-20261003','operation':'publish',
 'reason':'Add exact source-backed nine-manuscript family, central physics assumptions/targets/outcomes, retained audit limits and existing operating-process descriptions for the approved complete initialization plan. Preserve existing graph and all locked/Curator records.', 'changes':changes}
used={json.dumps(s,sort_keys=True) for r in new_records for s in r['sources']}
support=[source(i) for i in range(len(request['sources'])) if json.dumps(source(i),sort_keys=True) in used]
uncertainty=[
 'This proposal models source statements and current selected policies. It does not independently establish physical reality, a source-to-GR derivation, a universal impossibility theorem, empirical results or general AI competence.',
 'The family inventory reports per-document current delivery, compatible build and every-page review while its global delivery_limit says no current delivery assertion is made. Companion paths and edition hashes are preserved as inventory evidence; authoritative delivery reconciliation belongs to the manager.',
 'PDF binary contents, external references, full manuscript scientific validity and all-page rendering were not re-audited in this proposal. Exact PDF paths and hashes are supported by the admitted family inventory, not new raw-PDF bindings.',
 'The retained audit uses unresolved_search for unresolved source recovery after a textual audit; it explicitly reports no search campaign and no counterexample to a defined source theory or obstruction to all completions.',
 'The selected source packet gives full source files with bounded selected locators; all new references preserve those exact locator tuples. Existing source records remain unchanged.',
 'New records request the approved lifecycle only as an inspectable candidate. Owner capture, validation, decision, publication, Explorer configuration adoption and live browser verification remain separate.']
result={'request_sha256':request['request_sha256'],'candidate':candidate,
 'rationale':'The existing graph has a small source/benchmark vocabulary. Exact selected manuscript titles/abstracts, the nine-document inventory, source note, retained audit and current policies support additive meanings and typed family/build/companion/outcome links. Definitions distinguish source premises, imported benchmark, declared targets, bounded outcomes and operational ownership. Existing project and binding records are copied without semantic change; locked imports and Curator documents are not selected for mutation.',
 'uncertainty':uncertainty,'supporting_references':support,'affected_ids':sorted(r['@id'] for r in new_records),'addressed_findings':[]}
assert len(result['affected_ids'])==len(set(result['affected_ids']))
assert not old_ids & set(result['affected_ids'])
outputs={'generation_result':save('generation-result.json',result),'candidate':save('candidate.json',candidate),'explorer_config':save('ontology-explorer.candidate.json',explorer),'coverage':save('coverage.json',coverage)}
for change in changes: (OUT/Path(change['path']).name).write_text(change['content'])
save('preparation-summary.json',{'request':{'path':REQUEST_PATH,'sha256':sha(raw)},'request_sha256':request['request_sha256'],'outputs':outputs,'record_count':len(new_records),'graph_record_count':len(graph['@graph']),'binding_record_count':len(bindings['@graph']),'target_sizes':{c['path']:len(c['content'].encode()) for c in changes},'source_count':len(support),'limitations':uncertainty})
print(json.dumps({'outputs':outputs,'added_records':len(new_records),'target_sizes':{c['path']:len(c['content'].encode()) for c in changes}},indent=2))
