"""Bounded exact-reference inspection, without repeating native/formal validators."""
from team import *

q=ROOT/('Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PILOT-DELIVERY/round2')
p=q/'handoff-stage012.json'
assert ref(str(p.relative_to(ROOT)))['sha256']=='d914d42c1fcb4d262a54546fd68f0381985b6b9e36e9a36352c1b9b7ae8d4e09'
h=json.loads(p.read_bytes());s=state();a=s['orchestration']['assignments']['G5-PILOT-DELIVERY']
assert s['revision']==809 and a['state']=='active' and a['round']==2
assert a['native_id']==h['native_id']=='/root/migration_manager_g5/pilot_delivery'
assert not h['all_six_criteria_complete'] and h['stage']=='original012'
assert [r['criterion'] for r in h['criteria']]==s['orchestration']['subtasks']['PILOT-DELIVERY']['baseline']['criteria']
refs={}
def collect(x):
    if isinstance(x,dict):
        if set(x)=={'path','sha256'} and all(isinstance(v,str) for v in x.values()):
            refs[(x['path'],x['sha256'])]=x
        else:
            for v in x.values():collect(v)
    elif isinstance(x,list):
        for v in x:collect(v)
collect(h)
selected=['semantic-review-stage012.json','manifest-stage012.json','layout-review-stage012.json','linked-stage012.json','incomplete-note-boundary-current.json','read-provenance.json']
for name in selected:collect(json.loads((q/name).read_bytes()))
for row in h['documents']:collect(json.loads((ROOT/row['detail']['path']).read_bytes()))
contract=json.loads((ROOT/h['contract']['path']).read_bytes());collect(contract['sources'])
pres=json.loads((q/'preservation-before.json').read_bytes());collect(pres['old_own_files'])
for row in pres['research_preimages']:
    assert row['preserved']['sha256']==row['original']['sha256'];collect(row['preserved'])
accepted=json.loads((ROOT/h['current_draft_delivery']['record']['path']).read_bytes());collect(accepted)
pointer=json.loads((ROOT/h['current_draft_delivery']['current_pointer']['path']).read_bytes())
assert pointer['state']=='current' and pointer['record']==h['current_draft_delivery']['record'] and pointer['publication'] is None
manifest=json.loads((q/'manifest-stage012.json').read_bytes());assert all(d['channel']=='research_draft' for d in manifest['documents'])
research=json.loads((ROOT/h['current_research_manifest']['path']).read_bytes());collect(research)
old_manifest=json.loads((q/'research-manifest-before-draft-delivery.json').read_bytes())
assert set(k for k in research if research[k]!=old_manifest[k])=={'documents','update'}
for before,after in zip(old_manifest['documents'],research['documents']):
    assert {k:v for k,v in before.items() if k!='delivery'}=={k:v for k,v in after.items() if k!='delivery'}
assert research['update']['previous']==[h['historical_binding']['source_links_before_build_manifest_preimage']]
total=0
for r in refs.values():
    file=ROOT/r['path'];assert not file.is_symlink() and file.resolve().is_relative_to(ROOT)
    assert ref(r['path'])==r,r;total+=file.stat().st_size
for name in ['exposition.typ','incomplete-note.typ']:
    assert (ROOT/'Research/Problems/observer-rest-projector'/name).read_bytes()==(q/'preimages'/name).read_bytes()
for name in ['checkpoint-before-resume.json','checkpoint-before-shared-interface.json','checkpoint-before-candidate-revision.json','checkpoint-before-stage012-handoff.json']:
    envelope=json.loads((q/name).read_bytes());assert envelope['returncode']==0 and not envelope['stderr']
    d=json.loads(envelope['stdout']);assert d['remaining']==0 and len(d['items'])==1
    assert d['items'][0]['message']['message_id']=='G5-PILOT-DELIVERY.apa_particle_pilot01'
pending=json.loads(json.loads((q/'checkpoint-stage012-handoff-pending.json').read_bytes())['stdout'])
assert not pending['requests'] and pending['remaining']==0
terminal=json.loads((q/'stage012-shell-terminal-observations.json').read_bytes())
assert all(terminal[k]['exit_code']==0 for k in ['promotion','link','checkpoint'])
assert h['processes']['remaining_owned_delivery_helpers_at_capture']==[]
out=dict(handoff=ref(str(p.relative_to(ROOT))),task_revision=809,owner=a['native_id'],round=2,
    reference_check={'unique_refs':len(refs),'bytes':total,'mismatches':[],'refs':list(refs.values()),'scope':'Direct exact handoff/current selected records, documents, protected contract sources and preserved old evidence; not recursive revalidation of every historical JSON ancestor.'},
    source_inspection='Complete unchanged exposition/note read; complete current semantic sidecar, correspondence mapping, two-result dependency register, native composition, all current manifest fields and source-preserving driver read. The two mathematical statements, assumptions, ordered pairing, exact proof expansions, concrete witness/nonzero attribution, units interpretation and excluded claims remain intact.',
    criteria=[{'criterion':x['criterion'],'outcome':'passed within original012','evidence':x['evidence']} for x in h['criteria'][:3]],
    writing_reads=ref(str((q/'read-provenance.json').relative_to(ROOT))),
    pages=ref(str((BASE/'pilot-stage012-manager-page-observations-round2.json').relative_to(ROOT))),
    native_and_delivery='Six actual qualified Typst compile/eval and PDF-inspection observations passed, reaped and known-terminal; actual unique labels15+4. Build665.048897s and promotion938.906251s include pure validation; whole-document11983/11747ms remain distinct. Actual supported draft promotion is current, publication:null. No manager duplicate native or full formal validation.',
    preservation={'old_own_files_unchanged':len(pres['old_own_files']),'research_preimages_preserved':len(pres['research_preimages']),'new_discovery_manifest':'Exact pre-delivery a5a6a6bb retained, current1524324f changes only delivery and predecessor metadata.','history':'Original failed APA draft, uncertain sender notification, initial read-display failures and all exact older science/native provenance retained.'},
    board={'four_checkpoints':'Actual complete single APA thread, no remaining pages; pending empty.','current_attributable_source_owner_assessment':ref(str((BASE/'pilot-r2-manager-apa-assessment.json').relative_to(ROOT))),'new_pilot_observation':'Corrected van Elst is directly visible in the actual current pilot; no new scientific or shared-source change.'},
    terminal={'native_observation':'Actual list_agents shows same pilot running; it has explicitly stopped writes/native work and remains live in wait_agent for the expected stage gate. Not marked completed.','handoff_helper':'Actual native message reports3f4581 exit0 after exactd914d42c save; no remaining owned delivery helpers.','shells':ref(str((q/'stage012-shell-terminal-observations.json').relative_to(ROOT)))},
    disposition='Original012 three criteria supported. Register exact stage artifact, record original012 evidence/completion and activate013 through owners. Same assignment remains active; original013 and all-six verification are pending. No new user permission or changed scope.',
    full_scope='All33requirements/34originalunits/nine-paper scope retained; no corpus or external-publication completion.')
ir=ref(save('pilot-stage012-manager-inspection-round2.json',out))
print(json.dumps({'inspection':ir,'unique_refs':len(refs),'bytes':total,'task_revision':state()['revision']}),flush=True)
