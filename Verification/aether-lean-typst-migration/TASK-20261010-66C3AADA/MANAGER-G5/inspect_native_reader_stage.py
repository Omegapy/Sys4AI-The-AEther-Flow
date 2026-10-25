from operate import *
import datetime
Q=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE/reader-performance-stage'
def rr(p):return ref(str(p.relative_to(ROOT)))
def keep(name,d):
 p=BASE/name
 with p.open('x') as f:json.dump(d,f,indent=2);f.write('\n')
 return rr(p)
s=state();assert s['revision']==886;a=s['orchestration']['assignments']['G5-NATIVE'];h=json.loads((Q/'result.json').read_text());assert rr(Q/'result.json')['sha256']=='78036b22f13b278955b0e56db118bcce5d7290182f13471343a89618732a71e2';assert not h['installed_changes'] and not h['profile_changes'] and h['native_execution_count']==0 and not h['canonical_result_replaced']
refs={}
def walk(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):refs[(x['path'],x['sha256'])]={'path':x['path'],'sha256':x['sha256']}
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for name in ['result.json','result-leaf.json','candidate-manifest.json','protected-after.json','protected-before.json','direct-reference-check.json']:
 walk(json.loads((Q/name).read_text()))
size=0
for r in refs.values():
 b=(ROOT/r['path']).read_bytes();size+=len(b);assert hashlib.sha256(b).hexdigest()==r['sha256'],r
manifest=json.loads((Q/'candidate-manifest.json').read_text());assert len(manifest['changes'])==2
for change in manifest['changes']:
 if change['preimage']:assert rr(ROOT/change['target'])['sha256']==change['preimage']['sha256']
 else:assert not (ROOT/change['target']).exists()
new=json.loads((Q/'candidate-check02.json').read_text());old=json.loads((Q/'baseline-check01.json').read_text());assert new['returncode']==old['returncode']==0
nm=json.loads(new['stdout']);om=json.loads(old['stdout']);assert nm['export_parses']==2 and om['export_parses']==6 and nm['execution_checks']==om['execution_checks']==8
assert all(nm[k]==om[k] for k in ['status','axioms','limits'])
final=json.loads((Q/'final-checkpoint.json').read_text());assert final['remaining']==0
for row in final['pages']:assert row['returncode']==0 and not row['stderr']
completed='Reader-performance staging is complete. Fourteen focused tests passed; synthetic export parses fell from six to two while all eight execution checks remained. The initial defect and failed tests are preserved.\n\n- [Staged result](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE/reader-performance-stage/result.json)\n- [Adoption and dependency-impact proposal](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE/reader-performance-stage/impact.md)\n\nInstalled sources and all 20 native profiles remain unchanged. No native execution occurred. All processes are terminal; writes have stopped. Adoption and genuine current-evidence refresh remain separate gates.\n\n'
term=keep('native-reader-stage-terminal-observation.json',{'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':{'completed':completed}}]}},'actual_native_return_observed':True,'owner_reported_final_packaging':{'session_id':45802,'exit_code':0,'tool_chunk':'dd54da'},'handoff':rr(Q/'result.json'),'scope':'Actual native completed observation; helper return attributed to the original owner, not consumed or fabricated by manager. No current R8 result replacement.'})
ir=keep('native-reader-stage-manager-inspection.json',{'status':'staged_technical_review_passed_pending_genuine_adoption','at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'result':rr(Q/'result.json'),'manifest':rr(Q/'candidate-manifest.json'),'impact':rr(Q/'impact.md'),'terminal':term,'reference_check':{'count':len(refs),'bytes':size,'mismatches':[],'refs':list(refs.values())},'source_review':'Read complete original code paths, stage01 diff, complete stage02 raw reader and exact stage01-to-stage02 delta; full new tests and loader read. No current source finding after dedicated parse_key correction. Source-only reviews initially missed variable shadowing; actual failed stage01 remains preserved.','tests':h['checks'],'metrics':h['metrics'],'coverage_limits':h['fixture_limits'],'six_criterion_impacts':h['criteria'],'protected_current':'All selected source preimages and all20 old native profiles exact; proposed new test destination absent. No installed/native/scientific changes.','adoption_boundary':'No live publication lease from this stage. Genuine same-owner successor must bind exact reviewed two-file manifest; proper current environment/target/approval/formal/result/correspondence/delivery and affected original014 map owners must refresh exact successor references. No silent exemption or unchanged native rerun merely by association.','corpus_impact':'Original014 claims-07 retains exact live results59632cbd, research-manifest8393e199 and correspondence93605785 references. Their future successors require genuine affected inventory/current-map disposition before freezing Foundations.','original_scope':{'requirements':33,'units':34,'papers':9},'learned_proposal':'Retain parse-count plus preflight-count tests and actual stage01 failure for later manager deduplication; no knowledge publication here.'})
print(json.dumps({'inspection':ir,'terminal':term,'refs':len(refs),'bytes':size}),flush=True)
for label,kind,data in [('observe','assignment.observe',{'assignment_id':'G5-NATIVE','receipt':json.loads((ROOT/term['path']).read_text())['receipt'],'changes':[rr(Q/'result-leaf.json'),ir,term]}),('artifact','artifact.register',{'artifact_id':'G5-NATIVE-READER-STAGE-RESULT','assignment_id':'G5-NATIVE','source_path':str((Q/'result-leaf.json').relative_to(ROOT))})]:
 q=keep('native-reader-stage-'+label+'-request.json',{'label':label,'kind':kind,'data':data,'summary':'Preserve actual completed native reader staging and immutable review evidence, without replacing the R8 result or verification.','evidence':[ir['path']+' SHA256 '+ir['sha256'],'Exact two-file staged manifest and14 synthetic tests; all installed files/profiles preserved; live adoption and affected current evidence remain pending.'],'next_step':'Prepare genuine exact adoption successor and complete affected-source/current-owner refresh before new formal inputs.'});r=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),q['path']],capture_output=True,text=True);print(r.stdout,r.stderr,flush=True);assert r.returncode==0
