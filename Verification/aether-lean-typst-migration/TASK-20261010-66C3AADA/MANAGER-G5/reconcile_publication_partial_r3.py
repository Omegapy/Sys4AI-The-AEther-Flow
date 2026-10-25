from team import *
w='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PUBLICATION-INPUTS/round3/'
p=w+'result-partial.json';r=json.loads((ROOT/p).read_bytes());assert ref(p)['sha256']=='49e3277cba58e784346b18df3e64d47d59496e23c1c25436bc22aa3e439cde1d'
refs={}
def visit(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:refs[v['path']]=v['sha256']
  else:
   for x in v.values():visit(x)
 elif isinstance(v,list):
  for x in v:visit(x)
visit(r)
for path,sha in refs.items():assert ref(path)['sha256']==sha,path
for row in r['staged_changes']:assert ref(row['target'])['sha256']==row['before']['sha256']
for rr in r['actual_native']['runs']:
 x=json.loads((ROOT/rr['path']).read_bytes());assert x['status']=='passed' and x['exit_code']==0 and x['terminal_reaped'] and x['descendants_terminal'] and not x['descendant_inventory_unknown'] and not x['errors'] and not x['remaining_processes']
assert r['changes']==[] and r['terminal_ownership']['owned_shells_remaining']==0 and r['terminal_ownership']['owned_native_processes']==0
ir=ref(save('publication-inputs-r3-partial-inspection.json',dict(result=ref(p),references_checked=len(refs),mismatches=[],native='Actual one qualified compile0.123831s and one qualified PDF inspection0.184745s passed/reaped/known; all references and exact candidate inputs match. Actual same native list_agents completed observed.',source='Complete three diffs read; independent byte replacement and inline JSON author identity checks confirm16entries/73same identities with only vanElst representation change; pins only bibliography digest. All three live files remain preimages. Initial optional PyYAML import unavailable; no package installed and exact-byte/JSON comparison succeeded.',visual='Manager directly viewed complete actual PNG12f723c0 at original detail: correct vanElst citation/reference, readable nonscientific status/URLs/diacritics/footer, blank author from actual inspector; Carroll reference visibly(1997,) while citation clean. No all-APA acceptance.',wrapper='Complete original probe and corrected continuation read. Relative dependency normalization corrected without repeating successful compile; missing Path import corrected before PDF runtime. Both failures and actual terminal receipts retained.',disposition='Partial only. Preserve successful surname candidate, staged/preimage/native evidence and exact Carroll defect for a genuine material same-owner successor. No product adoption, source/style/type/date change, promotion or criterion verification.')))
assert state()['revision']==742
event('assignment.observe',dict(assignment_id='G5-PUBLICATION-INPUTS',receipt={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':r['native_id'],'agent_status':'completed'}]}},changes=[ref(p)]),evidence=['Actual native completed observed; owned shells/native work/writes stopped. Exact bounded partial and evidence inspected; all product preimages unchanged.'])
event('artifact.register',dict(artifact_id='G5-PUBLICATION-INPUTS-R3-PARTIAL',assignment_id='G5-PUBLICATION-INPUTS',source_path=p),evidence=['Preserve partial surname success and separate actual Carroll punctuation defect; no current source-input completion.'])
print(json.dumps({'revision':state()['revision'],'inspection':ir}))
