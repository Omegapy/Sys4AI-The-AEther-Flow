"""Fresh-process read-only verification, also usable in labeled fixtures."""
from pathlib import Path
import hashlib,importlib.util,json,sys
sys.dont_write_bytecode=True
root=Path(sys.argv[1]);name=sys.argv[2]
if not root.is_absolute() or root.resolve()!=root:raise ValueError('root_alias')
sys.path.insert(0,str(root/'.agents/skills/ontology/scripts'))
import ontology_guards as g
raw=g.checked_path(root,name).read_bytes();m=json.loads(raw)
g.fail(m['project_root']==str(root) and m['kind']=='exceptional_native_guard_recovery','guard_schema','Manifest identity mismatch.')
g.read_bound(root,m['task']);g.read_bound(root,m['plan'])
for r in m['changes']:
    g.fail(g.digest(g.checked_path(root,r['path']).read_bytes())==r['content']['sha256'],'guard_stale','Installed postimage mismatch.')
g.fail(hashlib.sha256(Path(__file__).read_bytes()).hexdigest()==m['validator']['sha256'],'guard_stale','Validator bytes mismatch.')
selected=g.profile(root);contract,adapters,context=g._context(root,selected,{})
bootstrap=json.loads(g.read_bound(root,selected['bootstrap']))
g.fail(bootstrap['engine']['sha256']==g.ENGINE_SOURCE_SHA256,'guard_stale','Installed engine binding mismatch.')
from ontology_guard_setup import preview_repair
engine=m['changes'][0]
post=g.checked_path(root,engine['path']).read_text()
# A no-op read-only repair preview exercises the restored old public route.
preview=preview_repair(root,operation_id=m['operation_id']+'-READCHECK',changes=[{'path':engine['path'],'expected_sha256':engine['content']['sha256'],'sha256':engine['content']['sha256'],'content':post}])
print(json.dumps({'status':'passed','manifest_sha256':hashlib.sha256(raw).hexdigest(),'engine_sha256':g.ENGINE_SOURCE_SHA256,'bootstrap':selected['bootstrap'],'repair_preview_sha256':preview['preview_sha256'],'authority_entries':len(context),'native_proof_or_pdf_calls':0},sort_keys=True))
