"""Validate saved actual embeddings at current context; redirect only index read to evidence."""
from pathlib import Path
from unittest.mock import patch
import json,sys
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
import ontology_semantic as s
from ontology_core import load_project,canonical_bytes,sha256
p=load_project(ROOT)
value=json.loads((OUT/'actual-index-compact.json').read_bytes())
rows,docs=s._corpus(p)
assert value['rows']==rows and value['documents']==docs
value['context']=p.context()
value['companion_sha256']=sha256(ROOT/'ontology-advanced.yaml')
data=(json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n').encode()
preview=OUT/'actual-index-current-preview.json'
preview.write_bytes(data)
original=s.safe_path
def selected(root,path,**kwargs):
    return preview if Path(root)==ROOT and path==s.INDEX else original(root,path,**kwargs)
with patch('ontology_semantic.safe_path',side_effect=selected):
    reopened=s.load_index(p)
assert reopened==value
assert not (ROOT/s.INDEX).exists()
assert load_project(ROOT).context()==p.context()
report={'status':'passed','scope':'Actual production corpus, saved real offline embeddings, current installed reader; only index path redirected to assigned evidence.',
        'records':len(rows),'components':sum(map(len,value['vectors'])),'bytes':len(data),'sha256':sha256(data),
        'approved_rows_exact':True,'all_values_exact':True,'current_reader_accepted':True,'root_index_remained_absent':True,
        'root_context_unchanged':True,'production_build_performed':False,'helper_sha256':sha256(s.PACKAGE/'scripts/ontology_semantic.py')}
(OUT/'current-reader-verification.json').write_bytes(canonical_bytes(report))
print(json.dumps(report))
