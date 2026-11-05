"""Prepare two exact normal repair editions and separate owned companions."""
from pathlib import Path
import copy
import difflib
import hashlib
import json

STAGE=Path(__file__).resolve().parent
ROOT=STAGE.parents[4]
TASK_HELPER='.agents/skills/agent-task/scripts/task_state.py'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def ref(path):return {'path':path.relative_to(ROOT).as_posix(),'sha256':sha(path.read_bytes())}
def encoded(value):return (json.dumps(value,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
def save(name,raw):
    path=STAGE/name;path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('xb') as f:f.write(raw)
    return ref(path)
def save_json(name,value):return save(name,encoded(value))
def bound(binding):
    path=ROOT/binding['path'];assert ref(path)==binding
    return path

candidate=json.loads((STAGE/'candidate-manifest.json').read_bytes())
proposal=json.loads(bound(candidate['proposal']).read_bytes())
for binding in (proposal['task'],proposal['plan']):bound(binding)
for row in candidate['changes']:
    bound(row['candidate']);bound(row['preimage'])
    assert sha((ROOT/row['target']).read_bytes())==row['preimage']['sha256']
checks=['selected-capacity-tests-result.json','current-complexity-tests-result.json',
 'other-selected-capacity-tests-result.json','other-selected-capacity-missing-case-result.json',
 'guard-snapshot-measurement-result.json']
test_values={name:json.loads((STAGE/name).read_bytes()) for name in checks}
assert test_values[checks[0]]['returncode']==0
assert test_values[checks[1]]['status']=='passed_isolated_owner_and_transition_cases'
assert test_values[checks[2]]['returncode']==1
assert test_values[checks[3]]['returncode']==0
assert test_values[checks[4]]['status']=='passed_finite_snapshot_measurement'
verification=save_json('publication-verification.json',{
 'status':'passed_scoped_capacity_pin_transition_and_snapshot_cases',
 'observations':[ref(STAGE/name) for name in checks],
 'actual_terminals':[{'session_id':15847,'terminal_chunk':'30b822','exit_code':0},
  {'session_id':89620,'terminal_chunk':'92d6f0','exit_code':0},
  {'terminal_chunk':'4c6106','exit_code':1,'scope':'Four passed; fifth missing fixture. Preserved.'},
  {'terminal_chunk':'6a42f6','exit_code':0,'scope':'Only missing fixture case.'},
  {'session_id':44350,'terminal_chunk':'73a754','exit_code':0}],
 'limitations':'No installed mutation or production Decision/backend/dispatch yet. The fixture timers are isolated measurement instrumentation: production has ONE shared 5-second decision budget beginning before context and covering snapshots, facts, backend and recheck. No separate/reset production allowance per snapshot is claimed. RSS is separate from inventory-byte limits.',
 'guard_engine_and_rules_unchanged':True})
config=json.loads((ROOT/'ontology-advanced.yaml').read_bytes())
old_selected=copy.deepcopy(config['profiles']['guards'])
for binding in old_selected.values():
    if isinstance(binding,dict):bound(binding)
old_adapters=json.loads(bound(old_selected['adapters']).read_bytes())
old_bootstrap=json.loads(bound(old_selected['bootstrap']).read_bytes())
editions={}
previous_config=(ROOT/'ontology-advanced.yaml').read_bytes()
previous_helper=(ROOT/TASK_HELPER).read_bytes()
for edition in ('bridge','final'):
    operation='ONTGUARD-AETHER-CAPACITY-R1484-'+edition.upper()+'-G5'
    rows=[]
    def change(path,raw,before):
        candidate_ref=save('publication/'+edition+'/'+path,raw)
        prior_ref=save('publication-preimages/'+edition+'/'+path,before) if before is not None else None
        diff=''.join(difflib.unified_diff((before or b'').decode().splitlines(True),raw.decode().splitlines(True),fromfile='before/'+path,tofile=edition+'/'+path))
        row={'path':path,'expected_sha256':sha(before) if before is not None else None,'sha256':sha(raw),
             'candidate':candidate_ref,'preimage':prior_ref,'diff':save('publication-diffs/'+edition+'-'+str(len(rows))+'.diff',diff.encode())}
        rows.append(row)
        return {'path':path,'sha256':sha(raw)}
    helper_raw=bound(candidate[edition+'_helper']).read_bytes()
    change(TASK_HELPER,helper_raw,previous_helper)
    adapters=copy.deepcopy(old_adapters);hits=0
    for family in adapters['families'].values():
        for row in family:
            if row['path']==TASK_HELPER:
                assert row['sha256']==candidate['changes'][1]['preimage']['sha256']
                row['sha256']=sha(helper_raw);hits+=1
    assert hits==1
    adapters_ref=change('control_records/ontology/guard-bootstrap/'+operation+'-adapters.json',encoded(adapters),None)
    bootstrap=copy.deepcopy(old_bootstrap)
    bootstrap.update(operation_id=operation,adapters=adapters_ref,verification=verification)
    bootstrap_ref=change('control_records/ontology/guard-bootstrap/'+operation+'-bootstrap.json',encoded(bootstrap),None)
    next_config=copy.deepcopy(config)
    next_config['profiles']['guards'].update(adapters=adapters_ref,bootstrap=bootstrap_ref)
    change('ontology-advanced.yaml',encoded(next_config),previous_config)
    editions[edition]={'operation_id':operation,'changes':rows}
    previous_config=encoded(next_config);previous_helper=helper_raw

companions=[]
for row in candidate['changes']:
    if row['target']==TASK_HELPER:continue
    companions.append({'path':row['target'],'expected_sha256':row['preimage']['sha256'],
      'sha256':row['candidate']['sha256'],'candidate':row['candidate'],'preimage':row['preimage'],'diff':row['diff'],
      'phase':'policy_between_repairs' if row['target'].endswith('task-capacity-TASK-20261010-66C3AADA.json') else 'post_final_companions'})
installation=ref(ROOT/'control_records/collaboration-installation.json')
installation_copy=save('installation-preimage.json',bound(installation).read_bytes())
derived=['control_records/ontology/publication.lock','control_records/.collaboration-installation.lock',
 installation['path'],'control_records/collaboration-installation-history/'+installation['sha256']+'.json']
for edition in editions.values():
    for suffix in ('intent','receipt'):
        derived.append('control_records/ontology/guard-bootstrap/'+edition['operation_id']+'-'+suffix+'.json')
derived_rows=[{'path':p,'observed_preimage':ref(ROOT/p) if (ROOT/p).exists() else None} for p in derived]
changed={row['path'] for edition in editions.values() for row in edition['changes']}|{row['path'] for row in companions}|set(derived)
def references(value):
    if isinstance(value,dict):
        if isinstance(value.get('path'),str) and isinstance(value.get('sha256'),str):yield {k:value[k] for k in ('path','sha256')}
        for item in value.values():yield from references(item)
    elif isinstance(value,list):
        for item in value:yield from references(item)
common_path=STAGE.parent/'inputs-G5-PROJECTOR-round9.json'
common=json.loads(common_path.read_bytes());common_refs=list(references(common))
matches=[r for r in common_refs if r['path'] in changed]
preserved_paths=['.agents/skills/agent-task/scripts/orchestration_state.py',
 '.agents/skills/ontology/scripts/ontology_guards.py','.agents/skills/ontology/scripts/ontology_guard_setup.py',
 'reference-assets/ONTOLOGY-depo/actions/repair-v1.json',
 'tools/physics/formal_check.py','tools/physics/native_delivery.py','tools/physics/native_pdf.py',
 'tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/run_confined.py']
impact=save_json('publication-impact.json',{'scope':'Finite explicit-path and implementation check; no blanket scientific exemption.',
 'changed_and_derived_paths':sorted(changed),'common_packet':ref(common_path),'common_reference_count':len(common_refs),
 'explicit_common_matches':matches,'derived_outputs':derived_rows,
 'current_provider_effect':'Task helper/policy, collaboration profile/installer/installation record and app exact owner bindings require coherent successor adoption. Guard adapter/config/bootstrap switch twice. No Task events allowed between phases.',
 'retained_science':'Physics implementations and original native runs remain unchanged. Historical admissions remain provenance; every current consumer still needs real current provider/admission and exact affected-input applicability. Direct absence is not a full dependency-graph exemption.',
 'installation_record':'Existing record is a pre-renewal binding, not a post-adoption preservation assertion.',
 'temporary_outputs':'Existing atomic writers may create bounded same-parent temporary files and remove them; no broad lasting destination grant.'})
bundle={'status':'prepared_not_published','candidate_manifest':ref(STAGE/'candidate-manifest.json'),
 'verification':verification,'impact':impact,'task_boundary':proposal['task'],'plan_boundary':proposal['plan'],
 'editions':editions,'companions':companions,'derived_outputs':derived_rows,
 'pre_renewal_installation':installation,'installation_preimage_copy':installation_copy,
 'preserved':[ref(ROOT/p) for p in preserved_paths],
 'order':['Actual normal bridge preview and exact current manager setup grant/apply.',
 'Exact manager-owned policy successor publication while bridge reads both approved hashes.',
 'Actual normal final preview against installed bridge, exact current manager setup grant/apply.',
 'Exact other companions, supported collaboration installation renewal and real coherent provider/app reads.',
 'Only then missing canonical owner reconciliation events under unchanged guard limits.'],
 'preparer':ref(Path(__file__))}
out=save_json('publication-bundle.json',bundle)
print(json.dumps({'bundle':out,'impact':impact,'verification':verification,'changed_and_derived_paths':len(changed),
 'explicit_common_matches':matches,'guard_editions':{k:len(v['changes']) for k,v in editions.items()},'companions':len(companions)}))
