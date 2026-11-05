"""Concrete proposed split-owner publication; no installed writes or grant."""
from pathlib import Path
import ast
import copy
import difflib
import hashlib
import json

STAGE=Path(__file__).resolve().parent
ROOT=STAGE.parents[4]
BASE=STAGE.parent
ORCH='.agents/skills/agent-task/scripts/orchestration_state.py'
OLD='4558413785f2135e4103a18dc7d140059af53a27928cabf71beeba13a3d7fcc9'
NEW='45630fce7fb75ff23719e9120dda5ae8b1ed3ea41b22cb45b233f61b74bd4a70'
OP='ONTGUARD-AETHER-TEXT-SCAN-R1388-DIRECTOR'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def ref(path):return {'path':path.relative_to(ROOT).as_posix(),'sha256':sha(path.read_bytes())}
def save(path,raw):
 path.parent.mkdir(parents=True,exist_ok=True)
 with path.open('xb') as stream:stream.write(raw)
 return ref(path)
def save_json(name,value):return save(STAGE/name,(json.dumps(value,indent=2)+'\n').encode())
task=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
assert sha(task.read_bytes())=='fb8cf614d8002b6fea8f10b6c9bbe2674f4c8b055afb25e7f78b5ba3d2002658'
state=json.loads(task.read_bytes());manager=state['orchestration']['assignments']['MANAGER-G5']
assert ref(ROOT/ORCH)['sha256']==OLD and ref(STAGE/'orchestration_state.candidate.py')['sha256']==NEW
assert ref(STAGE/'whole-module-result.json')['sha256']=='5988b406965f6c06aa9d036731cf71c4ecf0a89fc69748c55f273c9780affdee'
changes=[]
def change(path,raw,owner):
 old=(ROOT/path).read_bytes()
 pre=save(STAGE/'preimages'/path,old);candidate=save(STAGE/'bundle'/path,raw)
 diff=save(STAGE/'diffs'/(str(len(changes))+'.diff'),''.join(difflib.unified_diff(old.decode().splitlines(True),raw.decode().splitlines(True),fromfile='installed/'+path,tofile='proposed/'+path)).encode())
 if path.endswith('.py'):ast.parse(raw)
 changes.append({'path':path,'expected_sha256':sha(old),'sha256':sha(raw),'preimage':pre,'candidate':candidate,'diff':diff,'proposed_owner':owner})
change(ORCH,(STAGE/'orchestration_state.candidate.py').read_bytes(),'Director normal exact guard-repair only if the read-only coordinator boundary is explicitly resolved')
provider_path='.agents/skills/collaborate/scripts/collaboration_task.py';provider=(ROOT/provider_path).read_text()
assert provider.count(OLD)==1
new_provider=provider.replace(OLD,NEW)
change(provider_path,new_provider.encode(),'Existing MANAGER-G5 exact companion publication')
tree=ast.parse(new_provider)
profiles=next(ast.literal_eval(node.value) for node in tree.body if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='OWNER_PROFILES' for t in node.targets))
profiles_hash=sha(json.dumps(profiles,sort_keys=True,separators=(',',':')).encode())
install_path='.agents/skills/collaborate/scripts/collaboration_install.py';install=(ROOT/install_path).read_text();tree=ast.parse(install)
old_profiles_hash=next(ast.literal_eval(node.value) for node in tree.body if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='PROFILES_SHA256' for t in node.targets))
assert install.count(old_profiles_hash)==1
change(install_path,install.replace(old_profiles_hash,profiles_hash).encode(),'Existing MANAGER-G5 exact companion publication and supported renewal')
app_path='.agents/skills/ontology/assets/project-app/owner-compatibility.json';app=(ROOT/app_path).read_bytes()
assert app.count(OLD.encode())==1
change(app_path,app.replace(OLD.encode(),NEW.encode()),'Existing MANAGER-G5 exact app compatibility input publication')
installation=ref(ROOT/'control_records/collaboration-installation.json')
installation_copy=save(STAGE/'collaboration-installation-before.json',(ROOT/installation['path']).read_bytes())
derived=[
 {'path':installation['path'],'purpose':'Supported manager renewal output; not preserved live after renewal'},
 {'path':'control_records/collaboration-installation-history/'+installation['sha256']+'.json','purpose':'Exact previous installation bytes'},
 {'path':'control_records/.collaboration-installation.lock','purpose':'Existing renewal lock'},
 {'path':'control_records/ontology/guard-bootstrap/'+OP+'-intent.json','purpose':'Normal repair immutable intent'},
 {'path':'control_records/ontology/guard-bootstrap/'+OP+'-receipt.json','purpose':'Normal repair actual completion receipt'},
 {'path':'control_records/ontology/publication.lock','purpose':'Existing repair owner lock'}]
for row in derived:
 path=ROOT/row['path'];row['observed_preimage']=ref(path) if path.exists() else None
 if row['purpose'].startswith('Normal repair'):assert row['observed_preimage'] is None
def within(path,prefix):return path==prefix or path.startswith(prefix.rstrip('/')+'/')
manager_covered={row['path']:any(within(row['path'],scope) for scope in manager['fit']['writes']) for row in changes}
assert manager_covered[ORCH] is False and all(covered for path,covered in manager_covered.items() if path!=ORCH)
advanced=json.loads((ROOT/'ontology-advanced.yaml').read_bytes());selected=advanced['profiles']['guards']
bootstrap=json.loads((ROOT/selected['bootstrap']['path']).read_bytes());repair=json.loads((ROOT/bootstrap['repair']['path']).read_bytes())
assert any(within(ORCH,prefix) for prefix in repair['allowed_prefixes'])
adapters=json.loads((ROOT/selected['adapters']['path']).read_bytes())
assert all(row['path']!=ORCH for rows in adapters['families'].values() for row in rows)
core=json.loads((ROOT/'ontology.yaml').read_bytes());binding=core['publication']['binding']
assert binding['actor_id']=='/root'
for row in binding['authority']:assert ref(ROOT/row['path'])==row
def refs(value):
 result=[]
 if type(value) is dict:
  if type(value.get('path')) is str and type(value.get('sha256')) is str:result.append({'path':value['path'],'sha256':value['sha256']})
  for item in value.values():result.extend(refs(item))
 elif type(value) is list:
  for item in value:result.extend(refs(item))
 return result
paths={row['path'] for row in changes+derived}
common_path=BASE/'inputs-G5-FOUNDATIONS-round3.json';common=json.loads(common_path.read_bytes());common_refs=refs(common)
observation_path=BASE/'corpus-round4-common-reader/common-observation.json';observation=json.loads(observation_path.read_bytes());declared={r['path']:r['sha256'] for r in refs(observation)}
identities=[];shards=[]
for i in range(10):
 path=observation_path.parent/('identities-'+f'{i:02d}'+'.json');r=ref(path);assert declared[r['path']]==r['sha256'];shards.append(r);identities.extend(json.loads(path.read_bytes()))
impact=save_json('affected-input-scope.json',{'exact_fixed_and_derived_paths':sorted(paths),'common':ref(common_path),'common_explicit_refs':len(common_refs),'common_matches':[r for r in common_refs if r['path'] in paths],
 'observation':ref(observation_path),'identity_shards':shards,'identity_count':len(identities),'identity_matches':[r for r in identities if r['path'] in paths],
 'scope':'Metadata comparison only. No private candidate/source/diagnostic/export/page body inspected and no shared runtime revalidation.',
 'future_currentness':'Whole physics implementation/runtime profile bytes stay unchanged, but actual current provider coherence and consumer admission remain required after any authorized publication. Prior observations remain attributable history.'})
proposal={'status':'reviewable_proposal_only_no_installation_authority','operation_id':OP,'changes':changes,'derived_outputs':derived,'task_boundary':ref(task),
 'plan_boundary':ref(ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'),
 'pre_renewal_installation':installation,'installation_preimage_copy':installation_copy,'impact':impact,
 'verification':[ref(STAGE/'probe-result.json'),ref(STAGE/'whole-module-result.json')],
 'actual_terminals':[{'session_id':19022,'initial_chunk':'feba8d','terminal_chunk':'c3d6f7','exit_code':0},{'session_id':85341,'initial_chunk':'09eaf7','terminal_chunk':'9945e4','exit_code':0}],
 'authority_analysis':{'manager_current_fit_covers':manager_covered,'manager_assignment_inputs_excludes_manager':'.agents/skills/agent-task/scripts/orchestration_state.py:assignment.inputs explicitly requires previous.function != manager.',
  'director_configured_binding':binding,'normal_repair_contract':bootstrap['repair'],'target_is_in_normal_repair_prefix':True,
  'selected_manager_write_overlap_for_Director_target':False,'all_other_manager_overlap_checks':'Must still pass the actual normal authorizer at publication; no source-only certification.',
  'concrete_gap':'Root is explicitly a read-only coordinator; MANAGER-G5 lacks orchestration_state.py in its current installed write grant. No manager-fit fabrication, Director mutation or new grant is authorized by this proposal.',
  'possible_bounded_resolution':'Explicitly authorize Root to perform one exact Director normal repair of the staged orchestration_state.py and its actual intent/receipt/lock effects, while G5 remains sole Task writer and owns only its already-granted exact three companions/renewal. This is proposed, not selected or approved.'},
 'preserved':[ref(ROOT/path) for path in ['.agents/skills/agent-task/scripts/task_state.py','.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json','.agents/skills/ontology/scripts/ontology_guards.py','.agents/skills/ontology/scripts/ontology_guard_setup.py','ontology-advanced.yaml',selected['adapters']['path'],selected['bootstrap']['path']]],
 'ordering':['Reconcile the actually held reviewers and exact current state without inventing terminal status.','Resolve the explicit Root read-only boundary; obtain exact current normal preview/native grant and existing overlap checks.','One Director repair target only, with exact pre/post/intent/receipt and no guard-disable or limit change.','G5 exact three companion replacements and supported installation renewal with preserved history, then actual pure provider/app checks.','Only missing RB receipt and subsequent read/admission/review events; no replay of committed prefix or successful science.'],
 'limits':'Unchanged5s/128MiB/10k guard protections, all current Task limits, full validation/snapshots; unchanged2,000,000,000-byte native export ceiling and separate PDF128MiB.',
 'limitations':'Predicate proxy speed is not a whole-guard guarantee. No installed change, native/scientific acceptance, candidate verdict or full-plan completion.',
 'preparer':ref(Path(__file__))}
r=save_json('proposal.json',proposal)
print(json.dumps({'status':proposal['status'],'proposal':r,'impact':impact,'fixed_changes':len(changes),'derived_outputs':len(derived),'candidate':changes[0]['candidate']}))
