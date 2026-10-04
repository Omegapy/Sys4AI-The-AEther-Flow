from pathlib import Path
import hashlib,json,sys,time
H=Path(__file__).resolve().parent;P=H.parents[3];sys.path.insert(0,str(P/'tools/physics'))
from validate_delivery import freshness
manifest=P/'Verification/aether-initialization/TASK-20261002-B64A749D/work/AETHER-CORPUS/manifest-v1.json'
source=json.loads(manifest.read_text());start=time.monotonic();result=freshness(manifest,source['owner'],checkpoint='final_delivery');elapsed=time.monotonic()-start
record={'call':'validate_delivery.freshness(actual corpus manifest, retained owner binding, checkpoint=final_delivery)','elapsed_seconds':round(elapsed,6),'result':result,'provider_context':{'task_helper_sha256':hashlib.sha256((P/'.agents/skills/agent-task/scripts/task_state.py').read_bytes()).hexdigest(),'collaboration_reader_sha256':hashlib.sha256((P/'.agents/skills/collaborate/scripts/collaboration_task.py').read_bytes()).hexdigest(),'source_records_sha256':hashlib.sha256((P/'tools/physics/source_records.py').read_bytes()).hexdigest(),'validator_sha256':hashlib.sha256((P/'tools/physics/validate_delivery.py').read_bytes()).hexdigest()},'historical_attribution':'Original accepted record, retained admission and prior attestations remain unchanged. This is separate later read-only freshness evidence using the repaired provider.','mutated':False}
(H/'retained-freshness.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record));sys.exit(0 if result.get('status')=='current' else 78)
