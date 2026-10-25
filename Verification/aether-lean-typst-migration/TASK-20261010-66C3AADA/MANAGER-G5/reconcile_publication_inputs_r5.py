"""Integrate exact current shared inputs and the bounded actual native probe."""
from team import *
assert state()['revision']==752
w='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PUBLICATION-INPUTS/round5/'
r=json.loads((ROOT/(w+'result.json')).read_bytes());assert ref(w+'result.json')['sha256']=='b2f175447598721773d19a4fcc7bd589771932130cf57b730b80588cfa6c8804'
assert [x['criterion'] for x in r['criteria']]==state()['orchestration']['subtasks']['PUBLICATION-INPUTS']['baseline']['criteria']
assert not r['unresolved_within_assignment'] and len(r['changes'])==3
refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={'path':v['path'],'sha256':v['sha256']}
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
for n in ['result','result-leaf','preservation-final','adoption','probe-result','visual-review','native-shell-terminals']:
 collect(json.loads((ROOT/(w+n+'.json')).read_bytes()))
preimages={x['after']['path']:x['before'] for x in r['exact_before_after']};history=[];current=[]
for rr in refs.values():
 if ref(rr['path'])==rr:current.append(rr)
 else:
  assert rr['path'] in preimages and preimages[rr['path']]['sha256']==rr['sha256'],rr
  assert ref(preimages[rr['path']]['path'])==preimages[rr['path']]
  history.append({'historical':rr,'preserved':preimages[rr['path']]})
assert len(history)==3
for rr in r['changes']:assert ref(rr['path'])==rr
assert (TASKDIR/'task.json').read_bytes()==(ROOT/(w+'admission-task.json')).read_bytes()
d=collab('G5-POLICY-PUBLICATION-INPUTS','digest');save('publication-inputs-r5-final-manager-digest.json',d);assert d['remaining']==0 and d['returned']==4
for x in d['items']:
 assert ref(x['source']['path'])==x['source']
 assert json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
snap=collab('G5-POLICY-PUBLICATION-INPUTS','snapshot',{'operation_id':'publication_inputs_review_r5','selected_ids':[x['message']['message_id'] for x in d['items']]});save('publication-inputs-r5-snapshot-receipt.json',snap)
sp=str((BASE/'boards/PUBLICATION-INPUTS/collaboration/snapshots/publication_inputs_review_r5.json').relative_to(ROOT))
ir=ref(save('publication-inputs-r5-final-inspection.json',{'status':'passed','result':ref(w+'result.json'),'leaf':ref(w+'result-leaf.json'),'current_references':current,'historical_exact_preimages':history,'reference_count':len(refs),'mismatches':[],'criteria':r['criteria'],'snapshot':ref(sp),'prior_manager_inspections':[ref(str((BASE/n).relative_to(ROOT))) for n in ['publication-inputs-r5-staged-inspection.json','publication-inputs-r5-native-page-inspection.json','publication-inputs-r5-adoption-inspection.json']],
 'inspection':'Complete final result/leaf/terminal, all original criteria and prepare/probe/observe/adopt source read. Independent field comparison establishes33text-identical wrappers and2primary-backed given names beyond retained fourtype/vanElst; all16keys/73identities retained. Actual sole PDF-derived page directly viewed at original detail, post-view hashes match; exact capitalA, intended author order, dates/surname, glyphs/eids/links and credit pass. Actual blank author read. All22originals/42pilot copies preserved;40oldlivepilot refs current and2explicitly historical. Three adopted files match tested postimages. All current reference bytes match; only3oldsharedpath digests are mapped to exact retained preimages, never called current.',
 'native':'Actual same native list_agents completed after final result; one compile0.124705s and PDF0.173400s passed/reaped/known, wrapper11.433s/shell97630exit0. No manager native rerun. Four checkpoints and exact recipient acknowledgement read; historical sender uncertainty and prior worker/manager failed wrappers remain attributed.',
 'limits':r['limits'],'downstream':'Current dependency applicability through originating owners, actual affected pilot rebuild and later full corpus remain required; original009 scientific evidence is preserved, not silently relabeled or needlessly rerun.'}))
def record(kind,data):
 x=event(kind,data,evidence=['Exact current R5 source/native/visual handoff directly inspected; all original3criteria and historical/current boundaries retained.']);save('publication-inputs-r5-'+str(state()['revision'])+'-receipt.json',x)
record('assignment.observe',{'assignment_id':'G5-PUBLICATION-INPUTS','receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':r['native_id'],'agent_status':'completed'}]}},'changes':[ref(w+'result-leaf.json')]})
record('artifact.register',{'artifact_id':'G5-PUBLICATION-INPUTS-R5-RESULT','assignment_id':'G5-PUBLICATION-INPUTS','source_path':w+'result-leaf.json'})
record('artifact.register',{'artifact_id':'G5-PUBLICATION-INPUTS-R5-SNAPSHOT','assignment_id':'MANAGER-G5','source_path':sp})
record('result.record',{'result_id':'G5-RESULT-PUBLICATION-INPUTS-R5','assignment_id':'G5-PUBLICATION-INPUTS','baseline':r['current_context'][0]['sha256'],'round':5,'acceptance_id':None,'artifact_ids':['G5-PUBLICATION-INPUTS-R5-RESULT'],'changes':r['changes'],'checks':[ir,*r['checks']],'limitations':r['limits']})
record('subtask.verify',{'subtask_id':'PUBLICATION-INPUTS','baseline':r['current_context'][0]['sha256'],'round':5,'result_id':'G5-RESULT-PUBLICATION-INPUTS-R5','acceptance_id':None,'artifacts':['G5-PUBLICATION-INPUTS-R5-RESULT','G5-PUBLICATION-INPUTS-R5-SNAPSHOT'],'criteria':[{'criterion':x['criterion'],'evidence':x['evidence']} for x in r['criteria']],'inspection':[ir]})
rows=[]
for x in d['items']:
 mid=x['message']['message_id']
 reason=('Original source notice remains history; exact R5 source/native preservation supersedes only changed shared encodings.' if mid.endswith('native_publication_inputs_v1') else 'Exact retained partial finding resolved by source-backed R5 correction and actual whole-page16-reference probe.' if 'apa_probe' in mid else 'Exact tested3postimages adopted and directly reopened; original3criteria verified. Scientific pilot/corpus/current downstream acceptance remains separate.')
 for target in x['message']['targets'] or [None]:rows.append({'message_id':mid,'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':'PUBLICATION-INPUTS','evidence':[ir],'reason':reason})
a=collab('G5-POLICY-PUBLICATION-INPUTS','assess',{'subtask':'PUBLICATION-INPUTS','assessments':rows});save('publication-inputs-r5-manager-assessment.json',a);assert a['eligible'] and not a['pending']
print(json.dumps({'revision':state()['revision'],'inspection':ir,'references':len(refs),'historical':len(history),'eligible':True}),flush=True)
