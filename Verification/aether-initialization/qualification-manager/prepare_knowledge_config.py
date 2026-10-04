from event_call import *
import json,copy
# This stores exact reviewable independent configuration candidates. It does not publish source-bound knowledge.
t=json.loads(T.read_text());o=t['orchestration'];assert o['writer']==ACTOR and o['stage']=='active'
f=json.loads((E/'corpus-family-prepublication.json').read_text());sources=[r['entrypoint']['path'] for r in f['documents']];pdfs=[r['pdf_path'] for r in f['documents']]
changes=[]
for name in ['memory.yaml','ontology.yaml','document-ownership.json']:
 p=ROOT/name;before=p.read_bytes();v=json.loads(before);new=copy.deepcopy(v)
 if name=='memory.yaml':
  new['corpus']['include']=['README.md','docs/**/*.md','Research/**/*.md','Research/**/*.tex','Research/**/*.pdf']+sources
  assert new['publication']==v['publication'] and new['integration']==v['integration'] and new['corpus']['exclude']==v['corpus']['exclude']
 elif name=='ontology.yaml':
  selected=sources+pdfs+['Policies/physics-research-policy.md','Policies/physics-delivery-policy.md']
  selected=[x for x in selected if (ROOT/x).is_file()]
  new['source_allowlist']+= [x for x in selected if x not in v['source_allowlist']]
  assert all(new[k]==v[k] for k in v if k!='source_allowlist')
 else:
  for ident,path,pattern in [('project-soul','SOUL.md',False),('project-role','ROLE.md',False),('project-specifications','SPECS.md',False),('scientific-manuscripts','aether-flow-ontology/*',True),('scientific-records','Research/*',True)]:
   assert not any(r['id']==ident for r in v['entries'])
   new['entries'].append({'id':ident,'path':path,'pattern':pattern,'sha256':None,'class':'governance','owner':'project','generator':None,'sources':[],'sections':[],'interfaces':[]})
 content=json.dumps(new,indent=2,ensure_ascii=False)+'\n';(E/(name+'.preparation-before')).write_bytes(before);(E/(name+'.preparation-candidate')).write_text(content)
 changes.append({'path':name,'expected_sha256':hashlib.sha256(before).hexdigest(),'candidate':ref(E/(name+'.preparation-candidate'))})
record={'schema_version':1,'status':'reviewed_independent_configuration_candidates','authority':ref(E/'independent-preparation-steering.json'),'task':ref(T),'changes':changes,'source_selection':sources,'preserved':['All SOUL/AGENTS/ROLE stored authority references','Ontology identity/context/import locks and publication binding','Memory automatic_capture true, backend disabled and all private/excluded paths','Enabled bounded curator session and disabled unattended service/schedule'],'gate':'Apply memory candidate only after compatible local validator/walker are admitted. Publish final knowledge/source bindings only after current corpus acceptance. No scientific completion claim.'}
(E/'knowledge-config-preparation.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps({'receipt':ref(E/'knowledge-config-preparation.json'),'changes':changes},indent=2))
