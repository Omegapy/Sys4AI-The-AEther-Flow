"""Inspect actual administrative evidence and issue the first substantive RA release."""
from pathlib import Path
import datetime
import hashlib
import json

ROOT=Path.cwd()
BASE=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
TASK=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
WORK=TASK.parent/'artifacts/orchestration/work/G5-FOUNDATIONS-RA/round3'
def ref(path):return {'path':path.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
def save(name,value):
 path=BASE/name
 with path.open('x') as stream:json.dump(value,stream,indent=2);stream.write('\n')
 return ref(path)
summary_path=WORK/'admission/admission-checkpoint-summary.json';receipt_path=WORK/'admission/admission-checkpoint-receipt.json'
assert ref(summary_path)['sha256']=='12c2bdd193ee2c841447dc86e579a10c0f6bc443855f29524030a3504a428b05'
assert ref(receipt_path)['sha256']=='82e61fb15971b96af451974bb15c3c7bfa7d921cc28c8d0b6a93ec3047032b55'
summary=json.loads(summary_path.read_bytes());receipt=json.loads(receipt_path.read_bytes())
state=json.loads(TASK.read_bytes());assert state['revision']==1390 and ref(TASK)==summary['task_reference']
a=state['orchestration']['assignments']['G5-FOUNDATIONS-RA'];st=state['orchestration']['subtasks']['FOUNDATIONS']
assert a['state']=='active' and a['native_id']=='/root/migration_manager_g5/foundations_ra' and a['role_reads']
assert a['round']==st['round']==3 and a['baseline']==st['digest']=='474c9923906f3d65f21695fd9f4d616c4b9d40e2f0d24b82ed21542c900df111'
assert receipt['summary']==ref(summary_path) and receipt['open_handles']==[] and receipt['review_started'] is False
assert receipt['actual_summary_writer']['exit_code']==receipt['actual_admission_outer']['exit_code']==receipt['actual_interface_outer']['exit_code']==0
assert receipt['actual_admission_outer']['terminal_chunk']=='9e0625' and receipt['actual_interface_outer']['terminal_chunk']=='3057f5'
assert summary['native_calls']==summary['scientific_reader_calls']==0 and summary['live_exec_handles']==[]
assert summary['candidate_body_opened'] is False and summary['peer_private_material_opened'] is False
checked={}
def walk(value):
 if type(value) is dict:
  if type(value.get('path')) is str and type(value.get('sha256')) is str:
   path=ROOT/value['path'];binding={key:value[key] for key in ('path','sha256')}
   assert ref(path)==binding;checked[value['path']]={**binding,'bytes':path.stat().st_size}
  for item in value.values():walk(item)
 elif type(value) is list:
  for item in value:walk(item)
walk(summary);walk(receipt)
start=json.loads((ROOT/summary['public_admission_result']['path']).read_bytes())
interface=json.loads((ROOT/summary['interface_result']['path']).read_bytes())
walk(start);walk(interface)
assert len(start['public_calls'])==6 and all(row['passed'] is True for row in start['public_calls'])
assert start['binding']==interface['binding']==summary['task_binding']
assert interface['fresh_context_current_passed'] and interface['current_provider_profile']=='current'
assert (ROOT/summary['public_snapshot']['path']).read_bytes()==TASK.read_bytes()
for phase,result,key in [('start',start,'start_checkpoint'),('interface',interface,'interface_checkpoint')]:
 coverage=result[key]
 for kind in ('unread','current'):
  pages=coverage[kind]['pages'];assert len(pages)==1
  page=json.loads((ROOT/pages[0]['path']).read_bytes())
  assert page['offset']==page['remaining']==page['returned']==page['total']==0 and page['items']==[]
 pending=json.loads((ROOT/coverage['pending']['path']).read_bytes())
 assert pending['requests']==[] and pending['remaining']==0 and pending['wake'] is False and pending['persistence_is_delivery'] is False
assert len(summary['processes'])==7
for row in summary['processes']:
 process=json.loads((ROOT/row['reference']['path']).read_bytes())
 assert process['returncode']==0 and process['joined'] is True and process['stderr']==''
 name=Path(row['reference']['path']).name.removesuffix('-process.json')+'.json'
 assert json.loads(process['stdout'])==json.loads((WORK/'admission'/name).read_bytes())
for name in ('start-content-reading-and-terminal.json','interface-content-reading-and-terminal.json'):
 value=json.loads((WORK/'admission'/name).read_bytes());walk(value)
 assert value['status']=='complete' and value['messages']==value['remaining']==0 and value['actual_outer_terminal']['exit_code']==0
contract_path=BASE/'contract-G5-FOUNDATIONS-RA-round3.json';contract=json.loads(contract_path.read_bytes())
assert ref(contract_path)['sha256']=='341db84b353d2fdbb815835c178cca99946ce5d1d7c44b29d1745b9e4d91724f'
for binding in a['context']:assert ref(ROOT/binding['path'])==binding
assert contract['criteria']==st['baseline']['criteria'] and len(contract['criteria'])==3
inspection=save('foundations-RA-round3-admission-inspection.json',{
 'status':'passed_current_administrative_gates_only','summary':ref(summary_path),'receipt':ref(receipt_path),'source':ref(Path(__file__)),
 'task':ref(TASK),'revision':1390,'checked_references':list(checked.values()),'mismatches':[],
 'manual_reads':['955c42 complete summary/receipt and both actual source scripts','e7ac7a complete actual start/interface results, all four empty digest pages, both empty pending and interface content-reading record'],
 'actual_terminals':summary['actual_outer_terminals']+[{'writer':'summary','terminal_chunk':'570e79','exit_code':0},{'writer':'receipt','terminal_chunk':'a82063','exit_code':0}],
 'authority':'Genuine current scope/task_record/public snapshot/reopen/Context observed, distinct from retained provenance. Seven child returns joined/0 and actual content reading complete.',
 'limitations':'No candidate proof/scientific/native qualification or reviewer outcome credit.'})
release=save('foundations-RA-round3-NEW-substantive-release.json',{
 'kind':'NEW_substantive_mapped_reviewer_release','assignment_id':'G5-FOUNDATIONS-RA','native_id':a['native_id'],'task_id':state['task_id'],
 'execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'round':3,'baseline':st['digest'],'contract':ref(contract_path),
 'current_release_task':ref(TASK),'release_revision':1390,'public_admission':summary['public_snapshot'],'administrative_inspection':inspection,
 'required_read_inspection':ref(BASE/'foundations-RA-round3-read-inspection.json'),'read_acknowledgment':summary['read_acknowledgement'],
 'criteria':contract['criteria'],'writes':contract['writes'],'scope':'Complete original mapped A review,63selected/41home-owner/21open-owner obligations and original3criteria. Full33requirements/34units/ninepapers remain later.',
 'instructions':[
  'Begin the complete assigned-only substantive review under the exact unchanged contract. Fulfill every explicit before-use source/qualification/applicability reading before relying on its result or interface.',
  'Preserve a substantive immutable first assessment with actual read scope, concrete reasoning and limitations before other current verdicts or comparative feedback. Send only its exact path/hash and administrative status until manager confirms the first-assessment barrier.',
  'Examine actual claims/proof attempts, source domains, models/nonvacuity and individually unresolved obligations. Preserve original meaning and all required attempts; no invented laws, weakened theorem or blanket deferral. A proposal-stage pass is not integrated scientific/formal acceptance.',
  'Reuse exact unchanged successful evidence only where the contract permits and applicability is established; do not repeat a long common reader just because ownership changed. Retain failures and current uncovered duties individually.',
  'Produce your real current native research_draft review, inspect every page, perform actual promotion/freshness and preserve exact terminal evidence. Use genuinely current public producer/native routes at actual use; the immutable1390 snapshot is provenance, not a perpetual current lease.',
  'Keep all current limits: native export2,000,000,000decimal bytes,4GiB memory/300seconds/16processes/64KiB diagnostics/4096entries and separatePDF128MiB; no automatic increase, profile workaround or qualification-only substitute.',
  'Complete remaining before-revision and final collaboration checkpoints. Return exact mandatory findings with finite correction scope or current complete review; optional cleanup does not prolong the assignment. Stop actual processes/writes and return immutable final artifacts/actual terminals.'
 ],'separation':'No peer candidate/verdict or private source/diagnostic/export/page access before its permitted gate; no canonical/shared/profile/knowledge/Git write or nested delegation.',
 'timestamp':datetime.datetime.now(datetime.timezone.utc).isoformat()})
assert ref(TASK)==summary['task_reference']
print(json.dumps({'inspection':inspection,'release':release,'checked_references':len(checked),'task_revision':1390}),flush=True)
