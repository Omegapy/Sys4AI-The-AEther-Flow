"""Metadata-only persistence regression using actual retained output locators.

No manuscript is compiled and no missing corpus telemetry is reconstructed.
"""
from pathlib import Path
import hashlib,json,sys,tempfile
ROOT=Path.cwd();W=ROOT/'Verification/aether-initialization/TASK-20261002-B64A749D/work/AETHER-DELIVERY'
sys.path.insert(0,str(ROOT/'tools/physics'))
from build import persist_run,persist_document,persist_failure,write_json,encoded_json,reference,observed_dependencies
from validate_delivery import DeliveryError,document_detail,load_delivery_record,read_leaf,check_reference,relocate_references,LEAF_BYTES_MAX
inventory_path=ROOT/'Verification/aether-initialization/TASK-20261002-B64A749D/work/AETHER-CORPUS/produced-output-inventory-v5.json'
inventory=json.loads(inventory_path.read_text());assert hashlib.sha256(inventory_path.read_bytes()).hexdigest()=='26d13510430d14a588ae987561ff53745e622303bb969d0075e22705142ad1f6'
manifest_path=ROOT/'Verification/aether-initialization/TASK-20261002-B64A749D/work/AETHER-CORPUS/manifest-v1.json';manifest=json.loads(manifest_path.read_text());profile=json.loads((ROOT/'control_records/physics/tool-profile.json').read_text());declared={d['id']:d for d in manifest['documents']}
actual_run=json.loads((W/'biber-real-input-v7.json').read_text())['run']
checks={};sizes={}
with tempfile.TemporaryDirectory(prefix='persistence-v8-',dir=W) as temporary:
 base=Path(temporary);attempt=base/'attempt';attempt.mkdir();run_job=attempt/'run-storage';run_job.mkdir()
 receipt=persist_run(dict(actual_run,record_purpose='Storage-only copy of exact prior Biber receipt; no new execution.'),run_job,1)
 saved=read_leaf(receipt['record'],run=True)
 assert check_reference(saved['stdout']).read_text()==actual_run['stdout']
 assert check_reference(saved['stderr']).read_text()==actual_run['stderr']
 checks['actual_prior_run_and_diagnostics_round_trip']=True
 context={'schema_version':1,'state':'building','owner':{'test':'metadata storage only; no native execution claim'},'manifest':reference(manifest_path),'owner_admission':inventory['admission'],'documents':[],'tools':profile['tools'],'trusted_configuration':profile['packages_formats_and_trusted_config'],'staging_accounting':{'shared_known_input_bytes':0}}
 write_json(attempt/'context.json',context)
 summaries=[]
 for row in inventory['documents']:
  d=declared[row['document_id']];original_job=ROOT/row['pdf']['path'];original_job=original_job.parent
  observed,seen=observed_dependencies(original_job,d,profile)
  job=attempt/'documents'/d['id'];job.mkdir(parents=True)
  full={'id':d['id'],'kind':d['kind'],'audience':'Storage regression only: retained unqualified output metadata.', 'owner':d['owner'],'source_version':d['source_version'],'expected_pdf':d['expected_pdf'],'argument_status':'UNQUALIFIED: no recovered run measurements','scientific_review_refs':[],'editorial_review_refs':[],'sources':[{'path':x['path'],'sha256':x['sha256']} for x in d['dependencies']],'page_count':row['rendered_count'],'page_previews':row['pages'],'bounds_observed':{'status':'not reconstructed'},'outputs':[row['pdf']],'document_contract':d,'observed_dependencies':observed,'declared_observed_logical_paths':seen,'editable_source_bundle':[],'runs':[],'final_diagnostics':{'scope':'Metadata serialization only; no runtime or visual assertion.'}}
  summary=persist_document(full,job);assert document_detail(summary)['observed_dependencies']==observed;summaries.append(summary);sizes[d['id']]=(job/'document-record.json').stat().st_size
 aggregate={**context,'state':'storage_test_only','documents':summaries};write_json(attempt/'record.json',aggregate)
 sizes['aggregate']=(attempt/'record.json').stat().st_size
 assert all(n<=LEAF_BYTES_MAX for n in sizes.values())
 checks['nine_document_113_page_metadata_fits_existing_evidence_bound']=True
 oversized={**aggregate,'oversize_storage_probe':'x'*1_000_001}
 try:write_json(attempt/'oversized.json',oversized)
 except DeliveryError as exc:
  assert str(exc)=='bounded_record_size'
  failure=persist_failure(attempt,oversized,exc,[receipt])
 else:raise AssertionError('Expected bounded serialization rejection')
 recovered=load_delivery_record(check_reference(failure));assert [d['id'] for d in recovered['documents']]==[d['id'] for d in summaries]
 sizes['failure']=check_reference(failure).stat().st_size;assert sizes['failure']<LEAF_BYTES_MAX
 checks['small_failure_survives_oversized_aggregate_and_preserves_document_refs']=True
 old=str(attempt.relative_to(ROOT));moved=base/'edition';attempt.rename(moved);new=str(moved.relative_to(ROOT));relocate_references(aggregate,old,new);relocate_references(receipt,old,new)
 for summary in aggregate['documents']:assert document_detail(summary)['page_count']==summary['page_count']
 relocated=read_leaf(receipt['record'],run=True);assert check_reference(relocated['stdout']).read_text()==actual_run['stdout']
 checks['immutable_document_and_run_leaves_resolve_after_edition_move']=True
 assert not (moved/'oversized.json').exists();checks['oversized_file_not_partially_written']=True
result={'status':'passed','checks':checks,'serialized_bytes':sizes,'evidence_limit_unchanged':LEAF_BYTES_MAX,'owner_snapshot_limit_unchanged':1000000,'runner_unchanged_sha256':hashlib.sha256((ROOT/'tools/physics/run_confined.py').read_bytes()).hexdigest(),'scope':'Metadata-only check with nine retained document inventories and exact previous Biber receipt copied solely for storage testing. Lost corpus telemetry is explicitly not reconstructed. No engine, Biber, renderer, fixture paper or boundary suite executed.'}
p=W/'persistence-check-v8.json';p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
