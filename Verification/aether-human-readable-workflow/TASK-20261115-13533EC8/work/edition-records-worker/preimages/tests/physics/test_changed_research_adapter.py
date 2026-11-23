"""One bounded check of actual-shaped inputs and stale-source rejection."""
import copy
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools/physics'))
import source_records
import validate_research
import research_links
from validate_research import RecordError, validate_family


class ChangedResearchAdapter(unittest.TestCase):
    def test_actual_family_and_stale_source(self):
        manifest = 'Research/manuscript-family.json'
        historical = source_records.reference({
            'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/active-format-guidance-qualification/historical-family-validation-projection-v1.json',
            'sha256': '621996e0f3a6690e9eb182166e53e7be7236034e0ea1c53a6198db49cfe0d768',
        })
        current = json.loads(historical.read_text())
        # The isolated historical inventory keeps the exact archived source
        # paths. Its canonical PDF is deliberately a different edition.
        for row in current['documents']:
            row['current_delivery'] = None
            row['build_status'] = 'not_built_in_initialization'
            row['visual_status'] = 'not_reviewed_in_initialization'
            row['task_status'] = 'no_target_local_execution_link'
        evidence = Path(os.environ['PHYSICS_TEST_WORK'])
        evidence.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='stale-source-', dir=evidence) as temporary:
            fixture = Path(temporary)
            # Copy only exact references used by this actual inventory. Canonical
            # PDFs are not references: changing one must not stale its recovery copy.
            def copy_refs(value):
                if isinstance(value, dict):
                    if 'path' in value and 'sha256' in value:
                        dest = fixture / value['path']
                        dest.parent.mkdir(parents=True, exist_ok=True)
                        source = source_records.reference({key: value[key] for key in ('path', 'sha256')})
                        dest.write_bytes(source.read_bytes())
                    for item in value.values():
                        copy_refs(item)
                elif isinstance(value, list):
                    for item in value:
                        copy_refs(item)
            copy_refs(current)
            path = fixture / manifest
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(current))
            canonical = fixture / current['documents'][0]['pdf_path']
            canonical.parent.mkdir(parents=True, exist_ok=True)
            canonical.write_bytes(b'%PDF-canonical-replacement-for-record-test-only\n')
            with patch.object(source_records, 'ROOT', fixture), \
                 patch.object(validate_research, 'ROOT', fixture), \
                 patch.object(validate_research, 'SCHEMA_PATH', fixture / current['schema']['path']):
                result = validate_family(manifest)
                self.assertEqual(result['status'], 'valid_historical_family_inventory')
                self.assertEqual(result['documents'], 9)
                self.assertEqual(result['current_deliveries'], 0)
                inconsistent = copy.deepcopy(current)
                inconsistent['documents'][0]['build_status'] = 'current_compatible_build'
                path.write_text(json.dumps(inconsistent))
                with self.assertRaisesRegex(RecordError, '^family_lifecycle_mismatch$'):
                    validate_family(manifest)
                stale = copy.deepcopy(current)
                stale['documents'][0]['entrypoint']['sha256'] = '0' * 64
                path.write_text(json.dumps(stale))
                with self.assertRaisesRegex(RecordError, '^changed_reference:'):
                    validate_family(manifest)




class NativeRecords(unittest.TestCase):
    """Bounded native draft checks; these fixtures establish no native admission."""
    def setUp(self):
        import records_v2
        self.v = records_v2
        self.temp = tempfile.TemporaryDirectory(dir=os.environ['PHYSICS_TEST_WORK'], prefix='native-records-')
        self.root = Path(self.temp.name)
        for _, (name, _) in records_v2.SCHEMAS.items():
            dest = self.root/name; dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes((ROOT/name).read_bytes())
        self.patches = [patch.object(m,'ROOT',self.root) for m in (source_records,validate_research,records_v2)]
        for p in self.patches: p.start()
        self.base = 'Research/Problems/draft'
        self.source = self.write(self.base+'/draft.typ', '= Draft <claim>\r\nStill requires specification.\r\n')
        self.provenance = {'kind':'source_span','span':self.span(self.source)}
        labels = self.write(self.base+'/labels.json', {'claim':self.span(self.source)})
        c = dict(schema_version=2,document_id='draft',entrypoint=self.source,includes=[],bibliography=[],
                 figures=[],templates=[],fonts=[],packages=[],data=[],label_inventory=labels)
        self.comp = self.write(self.base+'/composition.json',c)
        self.loc = dict(kind='typst_label',document_id='draft',label='claim',composition=self.comp,span=self.span(self.source))
        self.question = dict(original=self.span(self.source),interpreted=self.provenance,mode='fixed_assumption_audit',
            source_assumptions=[dict(assumption_id='source',statement=self.provenance,origin='source_input',dependencies=[])],
            admissible_models=dict(statement=self.provenance,state='unresolved',evidence=[]),permitted_reconstructions=[],
            target=dict(reference_model='general_relativity',subtarget=self.provenance,recovery_extent='other_declared_subtarget',
                        regime=self.provenance,precision='unresolved',approximation=None),additions=[],
            source_to_target=dict(structural_premises=[],imports_target_as_premise=False,circularity_evidence=[]))
        observation=dict(state='not_run',applicability='unverified',evidence=[],limits=['No formal run.'])
        statuses=dict(argument='incomplete',scientific_review=dict(state='not_reviewed',scope='Draft only',evidence=[],independence='not_assessed'),
            formal=dict(statement=observation,proof=copy.deepcopy(observation),evidence=[],admission=None),
            editorial=dict(state='draft',evidence=[]),build='not_requested',task='linked_canonical_owner',
            distribution=dict(state='private_draft',evidence=[]),computation=dict(state='not_run',evidence=[]),
            visual=dict(state='not_reviewed',evidence=[]),correspondence=dict(state='not_reviewed',evidence=[]))
        self.result=dict(result_id='draft-result',version='v2',document_id='draft',statement=self.provenance,
            assumptions=[self.provenance],support=[dict(kind='gap',locator=self.provenance)],dependencies=[],
            source=dict(kind='supplied',evidence=[self.source]),statuses=statuses,lifecycle=dict(state='current',supersedes=[],evidence=[]),
            outcome=dict(kind='unresolved_search',extent=self.provenance,conditions=[],nonvacuity=dict(state='unresolved',evidence=[]),
                         source_to_target_claim=False,limitations=[self.provenance],continuation=[]),narrative=self.loc,
            disposition='requires_specification',obligations=[dict(kind='specification',description='Supply the source law.',sources=[self.source])])
        self.doc=dict(document_id='draft',entrypoint=self.source,fragments=[],delivery=None,composition=self.comp,
                      formal_evidence=[],correspondence=[],channel='research_draft')

    def tearDown(self):
        for p in reversed(self.patches):p.stop()
        self.temp.cleanup()

    def write(self,name,value):
        p=self.root/name;p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(value.encode() if isinstance(value,str) else (json.dumps(value,indent=2)+'\n').encode())
        return dict(path=name,sha256=source_records.sha(p))

    def span(self,ref):
        import hashlib
        data=(self.root/ref['path']).read_bytes()
        return dict(source=ref,start_line=1,end_line=len(data.splitlines()),span_sha256=hashlib.sha256(data).hexdigest())

    def test_typed_draft_and_no_proof_promotion(self):
        self.assertEqual(self.v.locator(self.loc)['applicability'],'unverified')
        self.v.question(self.question)
        self.assertEqual(self.v.result(self.result,self.question,self.doc)['formal_observation'],'unverified')
        for loc in [self.loc,self.provenance]:
            with self.assertRaisesRegex(RecordError,'is_not_proof'):
                self.v.locator(loc,proof=True)
        promoted=copy.deepcopy(self.result);promoted['statuses']['formal']['proof']['state']='passed'
        promoted['disposition']='formalized_checked'
        with self.assertRaisesRegex(RecordError,'formal_evidence_required'):
            self.v.result(promoted,self.question,self.doc)
        false_current=copy.deepcopy(self.result);false_current['statuses']['formal']['proof']['applicability']='current'
        with self.assertRaisesRegex(RecordError,'unverified_proof_cannot_be_current'):
            self.v.result(false_current,self.question,self.doc)
        (self.root/self.source['path']).write_text('Changed source\n')
        with self.assertRaisesRegex(RecordError,'^changed_reference:'):
            self.v.locator(self.loc)

    def test_modes_cycles_versions_and_exact_json(self):
        q=copy.deepcopy(self.question)
        q['source_assumptions'][0]['dependencies']=['source']
        with self.assertRaisesRegex(RecordError,'circular_premise_support'):
            self.v.question(q)
        q=copy.deepcopy(self.question);q['additions']=[dict(addition_id='new',statement=self.provenance,
            purpose=self.provenance,status='proposed',dependencies=[])]
        with self.assertRaisesRegex(RecordError,'fixed_audit_added_premise'):
            self.v.question(q)
        q=copy.deepcopy(self.question);q['admissible_models']['state']='supported'
        with self.assertRaisesRegex(RecordError,'model_existence_evidence_missing'):
            self.v.question(q)
        for version in (True,2.0,'2',3):
            with self.assertRaises(RecordError):validate_research.record_version({'schema_version':version})
        with self.assertRaisesRegex(RecordError,'unsupported_schema_keyword'):
            validate_research.schema_preflight({'type':'integer','maximum':10})
        for content,code in [('{"a":1,"a":2}','duplicate_json_key'),('{"a":NaN}','nonfinite_json'),('{"a":1e309}','nonfinite_json')]:
            ref=self.write('bad.json',content)
            with self.assertRaisesRegex(RecordError,code):source_records.load_json(self.root/ref['path'])
        finite=self.write('finite.json','{"a":1e300}')
        self.assertEqual(source_records.load_json(self.root/finite['path'])['a'],1e300)
        bad=copy.deepcopy(self.loc);bad['source']=self.source
        with self.assertRaises(RecordError):self.v.locator(bad)

    def test_dependency_typed_identity_and_cycle(self):
        a,b=copy.deepcopy(self.result),copy.deepcopy(self.result);b['result_id']='other-result'
        for row in (a,b):
            row['disposition']='formalized_checked';row['statuses']['formal']['proof']['state']='passed'
        a['dependencies']=[dict(result_id=b['result_id'],version='v2',statement_sha256=self.v.identity(b['statement']),kind='context')]
        self.v.dependency_graph([a,b])
        a['dependencies'][0]['statement_sha256']=b['statement']['span']['source']['sha256']
        with self.assertRaisesRegex(RecordError,'changed_dependency_version'):self.v.dependency_graph([a,b])
        a['dependencies'][0]['statement_sha256']=self.v.identity(b['statement']);a['dependencies'][0]['kind']='proof_support'
        b['dependencies']=[dict(result_id=a['result_id'],version='v2',statement_sha256=self.v.identity(a['statement']),kind='proof_support')]
        with self.assertRaisesRegex(RecordError,'circular_proof_support'):self.v.dependency_graph([a,b])

    def test_complete_draft_record_dispatch(self):
        register=self.write(self.base+'/results.json',dict(schema_version=2,problem_id='draft',version='v2',results=[self.result]))
        task=self.write('Tasks/fixture/task.json',dict(task_id='unit-fixture',status='open',revision=1))
        binding=dict(task_path=task['path'],assignment='fixture',actor='/fixture',execution='fixture',generation=1)
        manifest=dict(schema_version=2,schema=dict(zip(('path','sha256'),self.v.SCHEMAS['research'])),
            problem_id='draft',version='v2',root=self.base,owner=dict(binding=binding,admission=task,baseline='0'*64),
            documents=[self.doc],results=register,related_work=None,update=dict(mode='versioned_replace_preserve_prior',previous=[]),question=self.question)
        ref=self.write(self.base+'/research-manifest.json',manifest)
        # Actual owner admission is exercised separately against the live Task;
        # this fixture isolates every ordinary record branch after that boundary.
        task_status = source_records.load_json(self.root / task['path'])
        with patch.object(self.v, 'owner', return_value={'fit': {'reads': ['Research', 'Tasks', 'tools']}}), \
             patch.object(self.v, 'task_record', return_value=task_status) as task_read:
            checked = validate_research.validate([ref['path']])
        task_read.assert_called_once_with(binding)
        self.assertEqual(checked['status'], 'valid_source_linked_records')
        self.assertEqual(checked['results'][0]['build_observation'], 'unavailable')
        self.assertEqual(checked['results'][0]['formal_observation'], 'unverified')
        self.assertEqual(checked['results'][0]['task_observation'], task_status)

    def lean_statement(self):
        source=self.write(self.base+'/Candidate.lean','-- Synthetic export association fixture; no proof is claimed.\n')
        spec=self.write(self.base+'/Target.lean','-- Independent target specification fixture.\n')
        tool=self.write(self.base+'/tool.json',{'test_fixture':True})
        qref=self.write(self.base+'/question.json',self.question)
        policy=self.write(self.base+'/axioms.json',dict(schema_version=2,policy_id='fixture',toolchain=tool,
            permitted=['propext','Classical.choice','Quot.sound'],forbidden=['sorryAx'],native_trust='forbidden',
            native_mechanism_inventory=tool,trusted_execution_closure=tool,review=tool))
        declared=dict(module='AEtherFlow.GRBenchmark.Fixture',declaration='Fixture.statement',
                      declaration_kind='theorem',target_specification_source=spec,elaborated_type=tool,serializer=tool)
        frozen=self.write(self.base+'/target.json',dict(schema_version=2,target_id='fixture',problem_id='draft',problem_version='v2',
            source_model=tool,question=qref,declarations=[declared],environment_closure=tool,assumptions=[self.source],
            trust_policy=policy,toolchain=tool,exporter=tool,rechecker=tool,scientific_domain='adopted_gr_benchmark'))
        export=self.write(self.base+'/export.json',dict(schema_version=2,target=frozen,module=declared['module'],
            declaration=declared['declaration'],declaration_kind='theorem',source=source,universe_parameters=[],
            elaborated_type=tool,serializer=tool,declaration_dependencies=tool,environment_closure=tool,exporter=tool,run=tool))
        return dict(kind='lean_declaration',source=source,module=declared['module'],declaration=declared['declaration'],
                    declaration_kind='theorem',target=frozen,export=export)

    def test_statement_and_proof_are_independent_and_question_is_bound(self):
        from types import SimpleNamespace
        statement=self.lean_statement()
        prior_question=copy.deepcopy(self.question);prior_question['interpreted']=statement
        self.v.question(prior_question)  # Acyclic prior declarations remain legal question provenance.
        supporting={**statement,'declaration':'Fixture.supportingAxiom','declaration_kind':'axiom','export':None}
        self.assertEqual(self.v.locator(supporting)['applicability'],'unverified')
        with self.assertRaisesRegex(RecordError,'theorem_required'):
            self.v.locator(supporting,proof=True)
        row=copy.deepcopy(self.result);row['statement']=statement;row['disposition']='formal_statement_only'
        row['statuses']['formal']['statement']=dict(state='passed',applicability='current',evidence=[statement['export']],limits=[])
        # Only this dispatch unit is mocked. A fixture never supplies real formal acceptance.
        adapter=SimpleNamespace(validate_statement=lambda loc,reads=None:dict(status='current',statement=loc))
        with patch.object(self.v.importlib,'import_module',return_value=adapter), \
             patch.object(self.v,'formal',side_effect=AssertionError('Proof gate must not run for elaboration only')):
            observed=self.v.result(row,self.question,self.doc)
            self.assertEqual(observed['statement_observation'],'current')
            self.assertEqual(observed['formal_observation'],'unverified')
        changed=copy.deepcopy(self.question);changed['mode']='open_construction'
        with self.assertRaisesRegex(RecordError,'formal_question_mismatch'):
            self.v.result(row,changed,self.doc)
        missing = ModuleNotFoundError(name='formal_check')
        with patch.object(self.v.importlib, 'import_module', side_effect=missing) as importer:
            with self.assertRaisesRegex(RecordError, '^formal_validator_unavailable$'):
                self.v.formal_statement(statement)
        importer.assert_called_once_with('formal_check')

    def test_frozen_packet_context_does_not_upgrade_status(self):
        import research_links
        register=self.write(self.base+'/results.json',dict(schema_version=2,problem_id='draft',version='v2',results=[self.result]))
        manifest=dict(problem_id='draft',version='v2',question=self.question,results=register)
        with patch.object(research_links,'ROOT',self.root):
            packet=research_links.frozen_context(manifest,self.doc,['Research'])
            self.assertEqual(packet['assumptions'],[self.provenance])
            self.assertEqual(packet['targets'],[])
            self.assertEqual(packet['composition'],self.comp)
            self.assertEqual(packet['correspondence'],[])
            self.assertNotIn('statuses',packet)
            prior=self.lean_statement()
            prior_question=copy.deepcopy(self.question)
            prior_question['interpreted']=prior
            different_context=copy.deepcopy(manifest)
            different_context['problem_id']='successor-context'
            different_context['version']='v3'
            different_context['question']=prior_question
            different_context['results']=self.write(self.base+'/successor-results.json',
                dict(schema_version=2,problem_id='successor-context',version='v3',results=[self.result]))
            context=research_links.frozen_context(different_context,self.doc,['Research'])
            self.assertEqual(context['targets'],[])
            self.assertIn(prior['target'],context['dependency_refs'])
            self.assertIn(prior['source'],context['dependency_refs'])
            self.assertIn(prior['export'],context['dependency_refs'])
            check_ref=self.write(self.base+'/prior-check-fixture.json',{'unit_fixture':True})
            reused_doc={**self.doc,'formal_evidence':[check_ref]}
            original_leaf=self.v.leaf
            # Isolate packet classification; this supplies no formal acceptance.
            def packet_leaf(ref,kind,reads=None):
                return {'target':prior['target']} if kind=='formal_check' else original_leaf(ref,kind,reads)
            with patch.object(self.v,'leaf',side_effect=packet_leaf):
                reused=research_links.frozen_context(different_context,reused_doc,['Research'])
            self.assertEqual(reused['targets'],[])
            self.assertIn(check_ref,reused['dependency_refs'])
            self.assertIn(prior['target'],reused['dependency_refs'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
