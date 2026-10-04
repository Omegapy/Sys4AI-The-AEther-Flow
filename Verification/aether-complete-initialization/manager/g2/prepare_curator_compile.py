"""Prepare/execute one real admitted Curator compile after canonical publication."""
from task_ops import *
from datetime import datetime,timezone
import time
for sub in ['ontology','curate','agent-task']:sys.path.insert(0,str(ROOT/'.agents/skills'/sub/'scripts'))
import task_state,ontology_build
from ontology_core import load_project
from ontology import health as ontology_health
from curator import Application
from curator_session import effective_policy,dispatch,collect
from curator_policy import digest as cdigest
from curator_events import make_event
from curator_queue import DeliveryQueue


def run(native_path):
 observed=json.loads((ROOT/native_path).read_text());now=datetime.now(timezone.utc).isoformat();assert (datetime.fromisoformat(now)-datetime.fromisoformat(observed['observed_at'])).total_seconds()<60
 # Fresh owner-produced Git metadata, retaining every prior queue obligation.
 session=collect(ROOT);save(OUT/'curator-compile-session.json',session)
 project=load_project(ROOT);product=ontology_health(ROOT,required=('compile',))['generated']['compile'];assert product['status']!='current',product
 need=save(OUT/'curator-compile-need.json',{'operation':'ontology.compile','observed_at':now,'product':product,'context':project.context(),'reason':'Canonical reviewed family/domain/process publication makes the required compiled ontology product stale; explicit owner rebuild is necessary.'})
 context=session['context'];queue=DeliveryQueue(ROOT,context['project_id'],context['repository_id']);before=queue.status();opid='aether-g2-current-compile';event_=make_event(context,'stale_product',opid,{'product_id':'ontology-compiled','owner':'ontology','input_sha256':project.context()['snapshot_sha256']},created_at=now,causal_parent=before[-1]['event']['event_id'] if before else None,sources=[{'owner':'ontology',**need}]);queue.enqueue(event_)
 state_=state();payload={'product':'ontology-compiled','context_sha256':project.context()['snapshot_sha256'],'reason':'Required current knowledge projection after accepted canonical publication'};args={'project_or_root':str(ROOT)};active=sum(x['agent_status']=='running' for x in observed['result']['agents']);usage={'model_calls':0,'work_seconds':0,'candidate_bytes':0,'concurrent_agents':active};cost={'model_calls':0,'work_seconds':10,'candidate_bytes':0,'concurrent_agents':active};policy=effective_policy(ROOT)
 usage_ref=save(OUT/'curator-compile-usage-before.json',{'native_observation':ref(native_path),'operation_id':opid,'usage':usage,'reserved_cost':cost,'basis':'One deterministic product-owner operation at this checkpoint; no new model invocation. Actual active native count comes from current list_agents. Prior session checkpoints dispatched no maintenance.'})
 selection={'tool':'ontology.compile','automatic':True,'payload_sha256':cdigest(payload),'owner_arguments_sha256':cdigest(args),'task_binding':{'task_id':TASK,'revision':state_['revision'],'execution_id':'EXEC-AETHER-COMPLETE-20261003','generation':2},'operation':{'cost':cost}}
 app=Application(None,policy_path=ROOT/'curator.yaml',accepted_operations={opid:selection},task_owner=task_state,task_folder=ROOT/FOLDER,product_owners={'ontology_build':ontology_build},product_arguments={opid:args});observation={'policy_sha256':cdigest(policy),'branch':context['branch'],'observed_at':now,'pending_since':now,'last_catch_up':None,'last_dependency':None,'usage':usage,'iterations':0,'iteration_limit':1,'runtime_current':True,'evidence':[{'root':str(ROOT),**ref(native_path)},{'root':str(ROOT),**usage_ref}]};started=time.monotonic();result=dispatch(app,'update',{'operation_id':opid,'payload_sha256':cdigest(payload),'payload':payload},root=ROOT,actor=ACTOR,observation=observation,now=now);elapsed=time.monotonic()-started
 assert result['state']=='dispatched' and result['outcome']['status']=='complete',result;assert elapsed<=10;outcome=result['outcome'];reopened=[]
 for path,expected in outcome['outputs'].items():actual=ref(path);assert actual['sha256']==expected;reopened.append(actual)
 assert ref(outcome['manifest']['path'])==outcome['manifest'];receipt=save(OUT/'curator-compile-completed.json',{'result':result,'exact_task_before':ref(FOLDER/'task.json'),'operation_selection':selection,'observation':observation,'elapsed_seconds':elapsed,'reopened_outputs':reopened,'manifest':outcome['manifest'],'outcome_at':datetime.now(timezone.utc).isoformat(),'boundary':'Actual live owner through admitted session Application; independent of later rebuilds and broad queue catch-up.'});consumed=queue.record_delivery(event_['event_id'],None,receipt_id='aether-g2-compile-consumed',status='consumed',reference={'owner':'ontology',**receipt},reason='Exact completed ontology compile owner result and all generated output hashes reopened; consumes only this selected required product obligation.',created_at=datetime.now(timezone.utc).isoformat());save(OUT/'curator-compile-consumption.json',{'consumed':consumed,'before_statuses':[{'event_id':r['event']['event_id'],'status':r['status']} for r in before],'after_statuses':[{'event_id':r['event']['event_id'],'status':r['status']} for r in queue.status()],'preserved_pending':'Prior broad catch-up deliveries remain pending because metadata coverage alone cannot establish completed source validation.','unattended_background_ai':False});print('Curator compile complete',elapsed,event_['event_id'])
if __name__=='__main__':run(sys.argv[1])
