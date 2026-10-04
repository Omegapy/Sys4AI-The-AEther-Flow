"""Read actual approved corpus and offline model; write only assigned evidence."""
from pathlib import Path
import json,sys,time,hashlib
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
import ontology_semantic as s
from ontology_core import load_project,canonical_bytes,sha256
p=load_project(ROOT)
rows,docs=s._corpus(p)
before=p.context()
started=time.monotonic()
vectors,runtime=s._embed(ROOT,[r['text'] for r in rows],timeout=120)
assert load_project(ROOT).context()==before
value={'schema_version':1,'kind':'ontology-semantic-index','version':s.VERSION,
       'project_id':p.project_id,'context':before,
       'companion_sha256':sha256(ROOT/'ontology-advanced.yaml'),
       'documents':docs,'rows':rows,'vectors':vectors,'runtime':runtime,
       'semantics':'Similarity is a retrieval hint, never equivalence, approval or authority.'}
pretty=canonical_bytes(value)
compact=(json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n').encode()
assert json.loads(compact)==json.loads(pretty)==value
assert all(x.hex()==y.hex() for a,b in zip(vectors,json.loads(compact)['vectors']) for x,y in zip(a,b))
(OUT/'actual-index-compact.json').write_bytes(compact)
report={'project_records':len(p.records),'corpus_records':len(rows),'vector_components':sum(map(len,vectors)),
        'pretty_bytes':len(pretty),'compact_bytes':len(compact),'bound_bytes':2_000_000,
        'complete_value_equality':True,'float_bitwise_roundtrip':True,'root_context_unchanged':True,
        'root_index_absent':not (ROOT/s.INDEX).exists(),'elapsed_seconds':time.monotonic()-started,
        'actual_index_compact_sha256':sha256(compact),'original_helper_sha256':sha256(s.PACKAGE/'scripts/ontology_semantic.py'),
        'runtime':runtime}
(OUT/'measurement.json').write_bytes(canonical_bytes(report))
print(json.dumps({k:v for k,v in report.items() if k!='runtime'}))
