"""Bounded actual final handoff inspection; no native or public validator replay."""
from operate import *
from collections import Counter
from datetime import datetime, timezone

SEN = TASKDIR / 'artifacts/orchestration/work/G5-FOUNDATIONS-SEN/round3'
checked = {}
def check(r):
    assert isinstance(r, dict) and {'path', 'sha256'} <= set(r)
    p = ROOT / r['path']; b = p.read_bytes()
    assert hashlib.sha256(b).hexdigest() == r['sha256'], r
    if 'bytes' in r: assert len(b) == r['bytes']
    checked[(r['path'], r['sha256'])] = len(b)
    return b
def read(r): return json.loads(check(r))
def walk(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str): check(v)
        for x in v.values(): walk(x)
    elif isinstance(v, list):
        for x in v: walk(x)
def keep(name, value):
    p = BASE / name
    with p.open('x') as f: json.dump(value, f, indent=2); f.write('\n')
    return ref(p)

task_ref = ref(TASKDIR / 'task.json'); s = state()
assert s['revision'] == 1400 and task_ref['sha256'] == '4f474b8cfd6be0572007c62cdb5ecfb1de06f9c05928f390c4223345d943634e'
o = s['orchestration']; a = o['assignments']['G5-FOUNDATIONS-SEN']
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5 and o['stage'] == 'active'
assert a['state'] == 'active' and a['round'] == 3 and a['native_id'] == '/root/migration_manager_g5/foundations_senior'
handoff = ref(SEN / 'synthesis.json'); assert handoff['sha256'] == '22f44c8cf83fbdb5081ced7c3ce6866ed90cf5a1dfab77161118151e8a33d59d'
f = read(handoff); walk(f)
term_ref = ref(SEN / 'terminal-handoff.json'); assert term_ref['sha256'] == 'bbb6f36ab830696c972990033bfa9ad86272e4e65084ec4a12fe1c8ebc79896e'
t = read(term_ref); walk(t)
assert t['synthesis'] == handoff and t['actual_final_writer_terminal'] == {'chunk_id':'df7a98','exit_code':0,'pid':4291,'session_id':None}
assert t['unresolved_handles'] == t['remaining_native_children'] == []
assert t['known_prior_writer_and_child_pid_absence']['exit_code'] == 1 and t['known_prior_writer_and_child_pid_absence']['stdout'] == ''
pid_check = subprocess.run(['ps','-p',','.join(map(str,t['known_prior_writer_and_child_pid_absence']['pids']+[4327])),'-o','pid=,stat='],capture_output=True,text=True)
assert pid_check.returncode == 1 and pid_check.stdout == pid_check.stderr == ''
native_final = '''7of9 completed the senior handoff and stopped writes.

- [Synthesis](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/G5-FOUNDATIONS-SEN/round3/synthesis.json) — SHA256 `22f44c8cf83fbdb5081ced7c3ce6866ed90cf5a1dfab77161118151e8a33d59d`
- [Terminal receipt](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/G5-FOUNDATIONS-SEN/round3/terminal-handoff.json) — SHA256 `bbb6f36ab830696c972990033bfa9ad86272e4e65084ec4a12fe1c8ebc79896e`

All three criteria pass **at proposal scope**. The 22-page draft passed all-page review, promotion and final freshness. All 63/41/21 duties, 134 qualifications, failures and exposure limitations remain explicit.

Final writer `df7a98` exited 0; receipt writer `33d495` exited 0. Twenty known prior PIDs are absent; no unresolved handles remain. Manager acceptance and distinct implementation/independent formal-scientific gates remain pending.

'''
terminal = keep('foundations-SEN-round3-native-terminal-observation.json', {
    'source':handoff, 'owner_terminal':term_ref,
    'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':{'completed':native_final}}]}},
    'receipt_provenance':'Actual manager narrow list_agents observation after the received native final, not a synthetic status inference.',
    'writer_terminal':t['actual_final_writer_terminal'], 'receipt_writer_terminal':{'chunk_id':'33d495','exit_code':0,'pid':4327,'attribution':'Actual owner native final'},
    'owner_completion_message':{'artifact':handoff,'terminal_chunk':'df7a98','exit_code':0},
    'manager_known_pid_check':{'argv':pid_check.args,'exit_code':pid_check.returncode,'stdout':pid_check.stdout,'stderr':pid_check.stderr},
    'limits':'PID absence is supplemental; actual writer exits and native joined descendants remain separate evidence.'})

pres = read(f['preservation']); walk(pres)
assert len(pres['direct_required_refs']) == 204 and len(pres['donor_sources']) == 21
assert pres['task'] == task_ref and pres['all15_proposed_destinations_still_absent'] is True
inv = read(f['file_inventory']); files=[]
for r in inv['shards']: files.extend(read(r)['files'])
assert len(files) == inv['count'] == 355 and len({r['path'] for r in files}) == 355
walk(files); assert sum(r['bytes'] for r in files) == inv['bytes'] == 51036975

idx = read(f['declaration_map']); rows=[]
for r in idx['shards']: rows.extend(read(r)['declarations'])
mods = read(ref(SEN/'data/module-index.json')); module_rows={}
for r in mods['modules']:
    m=read(r); module_rows[r['path']]=m
assert len(rows) == idx['declaration_count'] == 239
assert sum(r['selected_component'] is not None for r in rows) == idx['selected_donor_count'] == 137
seen=set()
for r in rows:
    walk(r); leaf=r['source_statement_and_context']['module_leaf']; m=module_rows[leaf['path']]
    assert r['source'] == m['source'] and r['donor_module'] == m['module_key']
    ds=[d for d in m['declarations'] if (d['start_line'],d['end_line']) == (r['start_line'],r['end_line'])]
    assert len(ds)==1; d=ds[0]
    assert d['kind']==r['kind'] and d['exact_source_span_sha256']==r['span_sha256']
    assert r['declaration'].endswith(d['name_as_written'])
    identity=(leaf['path'],r['start_line'],r['end_line']); assert identity not in seen; seen.add(identity)
expected={(p,d['start_line'],d['end_line']) for p,m in module_rows.items() for d in m['declarations']}
assert seen==expected
assert [r['selected_component'] for r in rows if r['declaration']=='FoundationsB.Examples.explicit_gamma']==['relative']
selection=read(f['selected_proposal']); contract=read(f['selected_implementer_contract']); walk(selection);walk(contract)
assert f['target_premise_addendum']['sha256']=='ab368e5f4781aed8f0c210f79b56a42787207ede296e918212994272b089ebad'
assert f['selected_implementer_contract']['sha256']=='6740fd956445c3641ede691b2d7b99d326c039f8c2e2fb82b54734223f091a93'
assert f['native_research_draft']['manifest']['sha256']=='43cdaaa4be2337aa916641c4e177aff852360e5a4c9f0ce3f04d55a18b07e2b8'

native=f['native_research_draft']; c=read(native['candidate']); accepted=read(native['accepted_layout_record']);walk(c);walk(accepted)
assert c['state']=='pending_review' and accepted['state']=='accepted'
assert accepted['candidate']==native['candidate'] and accepted['layout_review']==native['all_page_review']
for k in c:
    if k not in ('state','candidate','layout_review'): assert c[k]==accepted[k],k
layout=read(native['all_page_review']); pages=layout['documents'][0]['pages']
assert c['documents'][0]['page_count']==22 and c['documents'][0]['page_previews']==pages and len(pages)==22
assert native['pdf']==c['documents'][0]['outputs'][0]
visual=keep('foundations-SEN-round3-manager-page-inspection.json',{
    'candidate':native['candidate'],'accepted':native['accepted_layout_record'],'pdf':native['pdf'],'layout':native['all_page_review'],'pages':pages,
    'pages_inspected':list(range(1,23)),'method':'Manager actually viewed every current PNG with view_image detail original; pages1-12 before context continuation and13-22 after. No image generation or rebuilt artifact.',
    'findings':'No material clipping, overlap, missing glyph or scientific notation defect. Original account pages1-6, selected synthesis7-10, complete63-claim register11-22 and four references remain readable. Corrected reciprocal denominator and aligned timelike bridge are explicit. Short page10 continuation whitespace is nonmaterial; machine-linked claim statements retain deliberate ASCII notation.',
    'all_selected_pages_inspected':True,'scope':'Proposal visual/source correspondence inspection; not new formal or physics acceptance.'})
resource=read(f['resource_and_terminal_summary']);walk(resource)
for r in resource['runs']:
    raw=read(r['record'])
    for k in ('status','exit_code','terminal_reaped','descendants_terminal'):assert raw[k]==r[k]
    assert raw['status']=='passed' and raw['exit_code']==0 and raw['terminal_reaped'] and raw['descendants_terminal']
for key,status in [('promotion_execution','accepted'),('freshness_execution','current')]:
    e=read(native[key]);walk(e)
    assert e['exit_code']==0 and e['child_joined'] and e['actual_return']['status']==status
    assert e['actual_return']['record']==native['accepted_layout_record']
    if key=='freshness_execution':assert e['actual_return']['checkpoint']=='final_delivery'
cp=read(f['final_checkpoint']);walk(cp)
assert cp['task_revision']==1400 and cp['task_unchanged']==task_ref
for name in ('list','digest'):
    page=cp['checkpoint'][name];assert page['items']==[] and page['remaining']==0
    for pr in page['pages']:
        value=read(pr['result']); ex=read(pr['execution'])
        assert value['items']==[] and value['remaining']==0 and ex['exit_code']==0 and ex['process_joined']
assert read(cp['pending']['result'])['requests']==[]
assert read(cp['pending']['execution'])['exit_code']==0
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
st=owner.current_subtask(o,'FOUNDATIONS',s,ROOT,TASKDIR)
assert [r['criterion'] for r in f['criteria_proposal_assessment']]==st['baseline']['criteria']
assert all(r['status']=='passed_at_proposal_scope' for r in f['criteria_proposal_assessment'])
for p in st['baseline']['writes']:
    if p.startswith('aether-flow-ontology/'): assert not (ROOT/p).exists(),p
prior=[ref(BASE/n) for n in ['foundations-SEN-round3-data-inspection/result.json','foundations-SEN-round3-selection-semantic-observation.json','foundations-reviewer-final-inspections-round3.json','foundations-SEN-round3-admission-inspection.json']]
walk(prior)
dispositions={
 'retained':['All63 frozen claims,41 home-owner claims,21 individual open-owner obligations and134 source qualifications; both arguments, exact candidate/reviewer/native outcomes and original sources remain retained.','Selected11 components/137 donor declarations have finite one-home integration instructions; all239 donor declarations have explicit attribution.'],
 'omitted':['102 alternative declarations are retained in immutable donors and omitted only from duplicate canonical port; source laws and undefined source mechanism remain unconstructed.'],
 'differences':['A source arena/state-dependent model/logic/transport and B tangent geometry/parameter-dependent correspondence/rate/observer/rest results are composed only through stated finite adapters.'],
 'assumptions':['Preserve every selected premise, domain, regularity and units; pointwise cone bridge requires timelike orientation and test vector plus frame alignment or proved time flip. No global smooth preferred frame, null extension or new source law.'],
 'interfaces':['Selected contract6740fd95 and premise addendumab368e5f take explicit precedence over earlier bridge shorthand. StrongGeometry/state geometry, parameter-dependent transport, relative conjunction and Examples split remain actual integration duties.'],
 'requirements':['All original3 criteria and six functions retained; no original015 or full-plan completion. All33 requirements/34 units/nine papers remain.'],
 'risks':['Every RSS/raw-line refusal, historical replay limit, corrected caller failure and early/global-memory exposure is retained with exact observed scope and unknowns. No pristine independence or universal resource-fit claim.'],
 'verification':['Both current mapped passes, exact63/134 row inspection,239 donor coverage, all22 current pages, actual native draft promotion/freshness and owner/writer stop inspected. Proposal acceptance does not grant theorem credit; independent targets, current integrated full export/replay/typed closure, scientific/nonvacuity/formal acceptance remain.'],
 'unresolved':[]}
assert ref(TASKDIR/'task.json')==task_ref
result={'status':'passed_for_current_proposal_acceptance_only','handoff':handoff,'terminal_observation':terminal,'task_revision':1400,'task':task_ref,'owned_processes_stopped':True,'all_selected_pages_inspected':True,'visual_inspection':visual,'prior_substantive_inspections':prior,'canonical_dispositions':dispositions,'criteria':f['criteria_proposal_assessment'],'selected_contract':f['selected_implementer_contract'],'target_premise':f['target_premise_addendum'],'declaration_coverage':{'total':239,'selected':137,'omitted_alternatives':102,'all_source_spans_exact':True,'component_counts':dict(Counter(r['selected_component'] or 'alternative' for r in rows))},'file_inventory':{'count':355,'bytes':51036975,'all_exact':True},'checked_references':len(checked),'checked_bytes':sum(checked.values()),'checked':[{'path':p,'sha256':h,'bytes':b} for (p,h),b in sorted(checked.items())],'caller_read_limits':['44bb1c preservation display truncated; all204 references verified programmatically, scalar scope recovered b1687d.','b1687d read-only projection ended on wrong rows key; no state mutation or evidence failure. Actual declarations schema inspected270fb8.','6360f9 declaration display truncated; middle shards3/4 recovered compactlycc881c, all239 exact source spans checked here.'],'new_native_or_public_validation_calls':0,'remaining_gates':f['remaining_gates'],'created_at':datetime.now(timezone.utc).isoformat()}
out=keep('foundations-manager-SEN-round3-inspection.json',result)
print(json.dumps({'inspection':out,'terminal':terminal,'visual':visual,'refs':len(checked),'bytes':sum(checked.values()),'declarations':239,'selected':137,'pages':22,'revision':1400}),flush=True)
