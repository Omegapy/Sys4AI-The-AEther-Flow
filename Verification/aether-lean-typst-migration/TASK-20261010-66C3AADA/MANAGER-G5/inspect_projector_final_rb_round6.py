from team import *
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==972
w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-RB';folder=w/'round6-integrated';rp=w/'integrated-review-round6.json';rr=ref(rp)
assert rr['sha256']=='80a49178bce6a93d464151fde517e78491d0549aeb023859e575335718aa0a1a'
d=json.loads(rp.read_bytes());assert d['assignment_id']=='G5-PROJECTOR-RB' and d['round']==6 and not d['mandatory_defects']
assert d['acceptance']=='G5-ACCEPTANCE-PROJECTOR-R6' and d['baseline']['sha256']==s['orchestration']['subtasks']['PROJECTOR']['digest']
assert d['handoff']['all_owned_handles_terminal'] and d['handoff']['active_handles']==[] and not d['handoff']['original_TASK_009_complete']
seen={}
def walk(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:
   key=(v['path'],v['sha256'])
   if key not in seen:assert ref(v['path'])==v,v;seen[key]=v
  else:
   for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
walk(rr);walk(d)
for n in ['scientific_review.json','nonvacuity_review.json','scientific-assessment.json','current-check.json','final-current-check.json','shell-returns.json','native-delivery-summary.json','prior-namespace-preservation.json','read-provenance.json']:
 p=folder/n;walk(ref(p));walk(json.loads(p.read_bytes()))
for name in ['projector-final-rb-source-inspection-round6.json','projector-final-rb-page-inspection-round6.json']:
 p=BASE/name;walk(ref(p));walk(json.loads(p.read_bytes()))
audit=json.loads((folder/'current-check.json').read_bytes());assert d['performed_checks']['checks']==audit['checks'] and len(audit['checks'])==13 and all(x['status']=='passed' for x in audit['checks']) and not audit['formal_acceptance'] and not audit['native_entry_attempts']
assert d['performed_checks']['public_statement_results']==audit['statements']
assert len(d['criterion_findings'])==3 and [x['criterion'] for x in d['criterion_findings']]==[1,2,3]
full=json.loads((folder/'final-current-check.json').read_bytes());assert full['status']=='passed' and full['own_review_handoff_freshness']['status']=='current' and not full['native_entry_attempts']
positive=json.loads((ROOT/d['positive_handoff']['path']).read_bytes())
for key,scopes in [('scientific_review',{'assumptions','definitions','instances','coercions','origin','domain','noncircularity'}),('nonvacuity_review',{'admissible_model','hypotheses_satisfied'})]:
 leaf=json.loads((ROOT/d[key]['path']).read_bytes());assert leaf['owner']==d['owner'] and leaf['owner']['binding']['assignment']=='G5-PROJECTOR-RB' and leaf['decision']=='approved' and not leaf['recovery_claim']
 assert leaf['target']==positive['target'] and leaf['source_model']==positive['source_model'] and leaf['exports']==positive['exports'] and set(leaf['scope'])==scopes
 assert leaf['owner']['binding']!=positive['binding']
assert d['source']==positive['source'] and d['exports']==positive['exports']
shell=json.loads((folder/'shell-returns.json').read_bytes())
for name,session,chunk in [('pure_audit',87641,'caabe0'),('draft_build',42978,'e2668c'),('draft_promotion',34048,'e0e006'),('final_current_check_and_leaves',28804,'2b7c51')]:
 row=shell[name];assert row['session']==session and row['observed_exit_code']==0 and row['terminal_tool_chunk']==chunk
assert shell['active_handles']==[]
for r in d['collaboration']['checkpoints']:
 v=json.loads((ROOT/r['path']).read_bytes());assert v['exit_code']==0 and not v['stderr'];cp=json.loads(v['stdout']);assert cp['total']==cp['returned']==cp['remaining']==0
accepted=json.loads((ROOT/d['review_delivery']['accepted']['path']).read_bytes());candidate=json.loads((ROOT/d['review_delivery']['candidate_build']['path']).read_bytes());expected=copy.deepcopy(candidate);expected.update(state='accepted',candidate=d['review_delivery']['candidate_build'],layout_review=d['review_delivery']['layout_review']);assert accepted==expected
assert d['review_delivery']['handoff_freshness']==full['own_review_handoff_freshness']
walk(accepted);detail=json.loads((ROOT/accepted['documents'][0]['detail']['path']).read_bytes());walk(detail)
summary=json.loads((folder/'native-delivery-summary.json').read_bytes())
for run in summary['runs']:
 actual=json.loads((ROOT/run['reference']['path']).read_bytes());assert all(actual[k]==v for k,v in run['observed'].items())
assert (TASKDIR/'task.json').read_bytes()==raw
roster={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/projector_impl','agent_status':'completed'},{'agent_name':'/root/migration_manager_g5/projector_rb','agent_status':'completed'}]}}
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
tr=keep('projector-final-rb-round6-terminal-roster.json',{'actual_receipt':roster,'normalization':'Actual current path-filtered list_agents return; completed status objects normalized, no omitted handle invented.','final_packet':rr,'final_writer_observed_by_owner':{'exit_code':0,'chunk_id':'234ca8'},'owned_helper_returns':d['handoff']['shell_receipts'],'limits':'Owner reports actual shell returns; manager directly observes native completion, not owner stdout handles.'})
result=keep('projector-final-rb-manager-inspection-round6.json',{'status':'passed_within_final_integrated_review_scope','task_revision':972,'task_sha256':hashlib.sha256(raw).hexdigest(),'review':rr,'scientific_review':d['scientific_review'],'nonvacuity_review':d['nonvacuity_review'],'terminal':tr,'source_inspection':ref(BASE/'projector-final-rb-source-inspection-round6.json'),'page_inspection':ref(BASE/'projector-final-rb-page-inspection-round6.json'),'criteria':d['criterion_findings'],'semantic_read':'Full aggregate read; the initially truncated13-check array recovered separately and compared exactly to fully read audit. Entire current assessment, both typed review leaves, full source and all3existing PNGs inspected. Full retained-native raw exports were not reparsed by manager.','current_approval_scope':'Genuine sameRB current972 owner binds exact integrated exports/TargetR8/model, distinct from IMPL, required scopes and recoveryfalse. Mapped current proposal pass/firsts and prior approvals remain separate unchanged history.','actual_operations':'Both real public statements current/proofunverified. Audit0nativeattempts. All3current draft native runs passed/reaped/known/emptyerrors. Actual87641/42978/34048/28804 exited0; finalwriter234ca8 and direct nativecompleted.','collaboration':'All4actual checkpoints empty0/0/0; no new material objection or claimed participant post. Historical timing disposition retained through accepted synthesis.','reference_check':{'distinct_refs':len(seen),'bytes':sum((ROOT/v['path']).stat().st_size for v in seen.values()),'mismatches':[]},'checked_refs':list(seen.values()),'remaining':['Same distinct IMPL current positive formal publication/validation with genuine current review leaves','Both actual current intended causal-negative validations with truthful variant gates','Retained same-file restoration and12-operation resource applicability/finalpositivecurrentness','Manager original009verification and all later originalfullscope'],'native_or_public_validation_repeated_by_manager':False})
print(json.dumps({'inspection':result,'terminal':tr,'refs':len(seen)}),flush=True)
