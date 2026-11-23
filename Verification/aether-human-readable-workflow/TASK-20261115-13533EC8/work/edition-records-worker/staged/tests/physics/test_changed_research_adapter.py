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




class NativeRecordFixture(unittest.TestCase):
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


class NativeRecords(NativeRecordFixture):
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
        for version in (True,2.0,'2',4):
            with self.assertRaises(RecordError):validate_research.record_version({'schema_version':version})
        self.assertEqual(validate_research.record_version({'schema_version':3}), 3)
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


class EditionRecords(NativeRecordFixture):
    """Exercise successor records with isolated files and no native authoring lease."""

    def setUp(self):
        super().setUp()
        import edition_records
        import validate_delivery

        self.e = edition_records
        self.d = validate_delivery
        schema_root = Path(self.e.__file__).resolve().parents[2]
        for path, _ in self.e.SCHEMAS.values():
            target = self.root / path
            target.write_bytes((schema_root / path).read_bytes())
        for owner in (self.e, self.d):
            binding = patch.object(owner, 'ROOT', self.root)
            binding.start()
            self.patches.append(binding)
        self.serial = 0
        self.binding = dict(task_path='Tasks/fixture/task.json', assignment='fixture',
                            actor='/fixture', execution='fixture', generation=1)
        self.scope = self.root / self.base

    def leaf(self, value):
        self.serial += 1
        return self.write(f'{self.base}/record-{self.serial}.json', value)

    def table(self, kind, subject, rows):
        children = []
        for start in range(0, len(rows), 32):
            records = rows[start:start + 32]
            leaf = self.leaf(dict(kind='leaf', first=start + 1, count=len(records), rows=records))
            children.append(dict(first=start + 1, count=len(records), node=leaf))
        root = None
        if len(children) == 1:
            root = children[0]['node']
        elif children:
            root = self.leaf(dict(kind='branch', first=1, count=len(rows), children=children))
        return self.leaf(dict(schema_version=2, kind='ordered_table', row_kind=kind,
                              subject=subject, root_node=root, count=len(rows)))

    def indexed(self, kind, key, subject, rows, *, reverse=None):
        table = self.table(kind, subject, rows)
        if reverse is None:
            reverse = [dict(position=index, key=row[key], target_position=row['position'])
                       for index, row in enumerate(sorted(rows, key=lambda row: row[key]), 1)]
        return self.leaf(dict(schema_version=2, kind='indexed_table', subject=subject,
                              table=table, key=key, index=self.table('identity', table, reverse)))

    def explanation(self, composition):
        sources = self.table('source', composition, [])
        profile = self.leaf(dict(audience='Physicists', field='Mathematical physics',
                                 mathematical_preparation='Linear algebra', prerequisites=sources))
        question = self.leaf(self.question)
        continuation = self.leaf(dict(schema_version=2, kind='continuation', subject=composition,
                                      question=question, reader_profile=profile, modules=sources,
                                      ordered_parts=sources, definitions=sources, assumptions=sources,
                                      notation=sources, established_results=sources,
                                      open_obligations=sources, review_defects=sources,
                                      completed_units=sources, pending_units=sources,
                                      next_operation='Check the next evidence entry.'))
        argument = [dict(position=1, section_locator=self.provenance, claim_id='claim-1',
                         purpose='Describe the recorded question.', prerequisites=sources,
                         support=sources, consequence='The question remains open.', status='unresolved')]
        correspondence = [dict(position=1, assertion_id='assertion-1',
                               narrative_locator=self.provenance, claim_id='claim-1',
                               classification='unresolved_work', support=sources,
                               dependencies=self.table('dependency', composition, []))]
        explanation = dict(schema_version=3, kind='explanation', question=question,
                           reader_profile=profile, logical_composition=composition,
                           argument_map=self.indexed('argument', 'claim_id', composition, argument),
                           correspondence=self.indexed('correspondence', 'assertion_id',
                                                       composition, correspondence),
                           content_map=self.indexed('content', 'unit_id', composition, []),
                           decisions=sources, continuation=continuation, companions=sources,
                           limitations=['Fixture record.'])
        return self.leaf(explanation), profile, sources

    def edition(self, count):
        work = 'aether-flow-foundations'
        root = self.e.package_root('manuscript', work, 'a' * 32)
        base = source_records.load_json(self.root / self.comp['path'])
        shared = self.write(self.base + '/shared.typ', '= A declared local input\n')
        c = {**base, 'document_id': work, 'includes': [shared], 'templates': [shared]}
        logical = self.leaf(c)
        explanation, profile, companions = self.explanation(logical)
        declarations = []
        for position in range(1, count + 1):
            source = self.write(f'{self.base}/part{position}.typ', '= Scoped test source\n')
            labels = self.leaf({'claim': self.span(source)})
            part = self.e.part_identifier(position)
            composition = self.leaf({**c, 'entrypoint': source, 'label_inventory': labels})
            inputs = [dict(position=1, source=source, logical_path=source['path'],
                           role='source', non_secret=True),
                      dict(position=2, source=shared, logical_path=shared['path'],
                           role='template', non_secret=True)]
            declarations.append(dict(position=position, part_id=part, title=f'Part {position}',
                                     composition=composition, label_inventory=labels,
                                     inputs=self.table('input', composition, inputs),
                                     prerequisites=self.table('source', composition, []),
                                     content_map=self.indexed('content', 'unit_id', composition, []),
                                     destination=f'{root}/{part}.pdf'))
        value = dict(schema_version=3, kind='edition_manifest', schema=self.e.schema_ref('artifact'),
                     owner=self.binding, work_kind='manuscript', work_id=work, edition_id='a' * 32,
                     title='Scoped edition fixture', reader_profile=profile,
                     stage_root=self.base + '/stage', logical_composition=logical,
                     explanation=explanation, guide=self.source, companions=companions,
                     predecessor_edition=None, runtime_profile=self.leaf({'fixture': True}),
                     parts=self.table('part', logical, declarations))
        return value, declarations

    def load_manifest(self, ref):
        task = {'orchestration': {'assignments': {'fixture': {'fit': {'reads': ['Research', 'tools']}}}}}
        with patch.object(self.d, 'admitted_scope', return_value=self.scope), \
             patch.object(source_records, 'task_record', return_value=task):
            return self.d.load_manifest(self.root / ref['path'], self.binding)

    def test_successor_edition_manifest_membership_and_destination(self):
        for count in (1, 2):
            value, declarations = self.edition(count)
            manifest = self.leaf(value)
            observed, scope = self.load_manifest(manifest)
            self.assertEqual((observed['work_id'], scope), ('aether-flow-foundations', self.scope))
            reader = self.d.freshness(self.root / manifest['path'], self.binding)
            self.assertEqual(reader['status'], 'stale_or_blocked')
            self.assertEqual(reader['code'], 'edition_delivery_owner_unavailable')
        for work, legacy in self.v.FAMILY_OUTPUTS.items():
            expected = f'aether-flow-ontology/editions/{work}/' + 'a' * 32
            self.assertEqual(self.e.package_root('manuscript', work, 'a' * 32), expected)
            self.assertTrue(legacy.endswith('.pdf'))
        subject = value['logical_composition']
        invalid = self.table('part', subject, [{**declarations[0], 'destination': 'Research/extra.pdf'}])
        with self.assertRaisesRegex(RecordError, '^edition_part_destination$'):
            self.load_manifest(self.leaf({**value, 'parts': invalid}))
        invalid = self.table('part', subject, [declarations[0], {**declarations[1], 'position': 1}])
        with self.assertRaisesRegex(RecordError, '^edition_table_row_position$'):
            self.load_manifest(self.leaf({**value, 'parts': invalid}))
        first = declarations[0]
        current = self.e.table_binding(manifest, self.base)
        inputs = list(self.e.iter_rows(first['inputs'], current))
        extra = self.write(self.base + '/unselected.typ', '= Unselected\n')
        inputs.append(dict(position=3, source=extra, logical_path=extra['path'],
                           role='include', non_secret=True))
        invalid_part = {**first, 'inputs': self.table('input', first['composition'], inputs)}
        invalid = self.table('part', subject, [invalid_part, declarations[1]])
        with self.assertRaisesRegex(RecordError, '^edition_part_undeclared_input$'):
            self.load_manifest(self.leaf({**value, 'parts': invalid}))
        with self.assertRaisesRegex(RecordError, '^unknown_field$'):
            self.load_manifest(self.leaf({**value, 'extra': 'forbidden'}))

    def test_draft_research_dispatch_reuses_claim_semantics(self):
        explanation, _, _ = self.explanation(self.comp)
        document = {key: value for key, value in self.doc.items() if key != 'delivery'}
        document.update(explanation=explanation, edition=None)
        register = self.leaf(dict(schema_version=2, problem_id='draft', version='v3', results=[self.result]))
        admission = self.leaf({'fixture': 'retained authority boundary'})
        manifest = dict(schema_version=3, kind='research_manifest', schema=self.e.schema_ref('research'),
                        problem_id='draft', version='v3', root=self.base, question=self.question,
                        update=dict(mode='versioned_replace_preserve_prior', previous=[]),
                        owner=dict(binding=self.binding, admission=admission, baseline='0' * 64),
                        results=register, related_work=None, documents=[document])
        path = self.base + '/research-manifest-v3.json'
        with patch.object(self.v, 'owner', return_value={'fit': {'reads': ['Research', 'tools']}}), \
             patch.object(self.v, 'task_record',
                          return_value={'task_id': 'fixture', 'status': 'open', 'revision': 1}):
            self.write(path, manifest)
            observed = validate_research.validate([path])
            self.assertEqual(observed['schema_version'], 3)
            self.assertEqual(observed['results'][0]['formal_observation'], 'unverified')
            self.assertEqual(observed['results'][0]['build_observation'], 'unavailable')
            self.write(path, {**manifest, 'documents': [{**document, 'channel': 'accepted_result'}]})
            with self.assertRaisesRegex(RecordError, '^accepted_edition_missing$'):
                validate_research.validate([path])

    def test_ordered_windows_and_reverse_index_reject_incomplete_membership(self):
        owner = self.leaf({'selected': 'one exact owner record'})
        current = self.e.table_binding(owner, self.base)
        destinations = self.table('source', self.comp, [])
        rows = [dict(position=position, unit_id=f'unit-{42-position:02d}', original=self.provenance,
                     destinations=destinations, disposition='retained', reason='Scope retained.', review=None)
                for position in range(1, 42)]
        indexed = self.indexed('content', 'unit_id', self.comp, rows)
        descriptor = self.e.read_record(indexed, 'indexed_table')
        table = descriptor['table']
        page = self.e.read_table(table, current)
        self.assertEqual((page['first'], page['returned'], page['total']), (1, 20, 41))
        self.assertEqual(self.e.read_table(table, current, cursor=page['next'])['first'], 21)
        self.assertEqual(list(self.e.indexed_rows(indexed, current, row_kind='content',
                                                 key='unit_id', subject=self.comp)), rows)
        with self.assertRaisesRegex(RecordError, '^edition_table_stale_cursor$'):
            self.e.read_table(self.table('content', self.comp, rows[:1]), current, cursor=page['next'])
        self.write(owner['path'], {'selected': 'changed version'})
        with self.assertRaisesRegex(RecordError, '^changed_reference:'):
            self.e.read_table(table, current, cursor=page['next'])
        current = self.e.table_binding(self.leaf({'selected': 'fresh binding'}), self.base)
        examples = [
            ([dict(position=1, key='unit-41', target_position=1)], 'edition_index_coverage'),
            ([dict(position=1, key='unit-40', target_position=1),
              dict(position=2, key='unit-41', target_position=2)], 'edition_index_target'),
            ([dict(position=1, key='unit-41', target_position=1),
              dict(position=2, key='unit-41', target_position=1)], 'edition_index_key_order'),
        ]
        for reverse, code in examples:
            with self.subTest(code=code):
                invalid = self.indexed('content', 'unit_id', self.comp, rows[:2], reverse=reverse)
                with self.assertRaisesRegex(RecordError, code):
                    list(self.e.indexed_rows(invalid, current, row_kind='content',
                                             key='unit_id', subject=self.comp))

    def test_shared_exact_dependency_closure(self):
        current = self.e.table_binding(self.leaf({'selected': 'dependency graph'}), self.base)
        shared = self.write(self.base + '/notation.typ', 'original notation\n')
        destinations = {kind: self.leaf({'consumer': kind}) for kind in
                        ('scientific', 'explanatory', 'reconstruction', 'fidelity', 'build', 'layout', 'delivery')}
        edges = [dict(position=1, dependency=shared, consumer=destinations['scientific'], kind='scientific')]
        for position, (kind, consumer) in enumerate(list(destinations.items())[1:], 2):
            edges.append(dict(position=position, dependency=destinations['scientific'],
                              consumer=consumer, kind=kind))
        disjoint = self.leaf({'consumer': 'independent'})
        edges.append(dict(position=8, dependency=self.source, consumer=disjoint, kind='scientific'))
        table = self.table('dependency', self.comp, edges)
        changed = self.write(shared['path'], 'new notation\n')
        observed = self.e.affected_dependencies(table, current, [shared], subject=self.comp)
        self.assertEqual({row['kind']: row['ref'] for row in observed}, destinations)
        with self.assertRaisesRegex(RecordError, '^edition_dependency_version$'):
            self.e.affected_dependencies(table, current, [changed], subject=self.comp)

    def test_candidate_coverage_and_exact_review_relationships(self):
        manifest, declarations = self.edition(2)
        manifest_ref = self.leaf(manifest)
        pointer = self.e.table_binding(manifest_ref, self.base)
        check = self.leaf({'fixture': 'ordinary exact evidence operand'})
        result_rows, pdf_rows = [], []
        for declaration in declarations:
            position = declaration['position']
            selected = self.leaf(declaration)
            pdf_bytes = f'%PDF-structural-fixture-{position}\n'
            pdf = self.write(f'{self.base}/part{position}.pdf', pdf_bytes)
            inputs = list(self.e.iter_rows(declaration['inputs'], pointer))
            observed = self.table('input', selected, inputs)
            part = self.leaf(dict(schema_version=2, kind='part_candidate', owner=self.binding,
                                  owner_admission=check, manifest=manifest_ref, position=position,
                                  part_id=declaration['part_id'], declaration=selected,
                                  implementation=check, runtime=manifest['runtime_profile'],
                                  observed_inputs=observed, compile_run=check, label_query_run=check,
                                  pdf=pdf, pdf_bytes=len(pdf_bytes), page_count=1, page_index=check,
                                  accounting=check, state='pending_review', failure=None))
            result_rows.append(dict(position=position, part_id=declaration['part_id'], candidate=part))
            pdf_rows.append(dict(position=position, part_id=declaration['part_id'], pdf=pdf))
        candidate = dict(schema_version=2, kind='edition_candidate', owner=self.binding,
                         owner_admission=check, manifest=manifest_ref, work_id=manifest['work_id'],
                         edition_id=manifest['edition_id'], accounting=check,
                         part_results=self.table('part_result', manifest_ref, result_rows))
        candidate_ref = self.leaf(candidate)
        self.assertEqual(self.e.inspect_candidate(candidate_ref, manifest_ref), candidate)
        missing_part = self.table('part_result', manifest_ref, result_rows[:1])
        with self.assertRaisesRegex(RecordError, '^edition_result_coverage$'):
            self.e.inspect_candidate(self.leaf({**candidate, 'part_results': missing_part}), manifest_ref)
        package_ref = self.leaf(dict(schema_version=2, kind='review_package', manifest=manifest_ref,
                                    candidate=candidate_ref, reader_profile=manifest['reader_profile'],
                                    ordered_pdfs=self.table('ordered_pdf', candidate_ref, pdf_rows),
                                    guide=manifest['guide'], companions=manifest['companions'],
                                    declared_context=check))
        note = self.write(self.base + '/assessment.typ', '= Scoped assessment\nRead the stated assumptions.\n')
        findings = self.table('source', package_ref, [])
        accounts = [dict(position=1, locator=self.provenance, basis='paper',
                         source=self.source, account=note, finding=None)]
        reconstruction = dict(schema_version=2, kind='review', function='reconstruction',
                              package=package_ref, candidate=candidate_ref,
                              reviewer={**self.binding, 'actor': '/reader-a'}, admission=check,
                              role_reads=dict(agents_sha256='1' * 64, role_sha256='2' * 64,
                                              evidence='Fixture records only.'),
                              prior_review=None, context_isolation=check, findings=findings,
                              coverage=self.table('reconstruction', package_ref, accounts),
                              corrections_rechecked=findings, note=note, disposition='passed', limitations=[])
        review = self.leaf(reconstruction)
        self.assertEqual(self.e.inspect_review(review, 'reconstruction', package_ref, candidate_ref)['note'], note)
        defect = [{**accounts[0], 'basis': 'reviewer_supplied', 'finding': note}]
        invalid = self.leaf({**reconstruction, 'coverage': self.table('reconstruction', package_ref, defect)})
        with self.assertRaisesRegex(RecordError, '^edition_reviewer_supplied_repair$'):
            self.e.inspect_review(invalid, 'reconstruction', package_ref, candidate_ref)
        fidelity = self.leaf({**reconstruction, 'function': 'fidelity', 'prior_review': review,
                             'reviewer': {**self.binding, 'actor': '/reader-b'},
                             'coverage': self.table('fidelity', package_ref,
                                [dict(position=1, locator=self.provenance, check='Check the recorded assumptions.',
                                      evidence=note, finding=None, disposition='passed')])})
        self.assertEqual(self.e.inspect_review(fidelity, 'fidelity', package_ref,
                                               candidate_ref, prior=review)['prior_review'], review)
        with self.assertRaisesRegex(RecordError, '^edition_review_binding$'):
            self.e.inspect_review(fidelity, 'fidelity', package_ref, candidate_ref)
        layout_rows = [{**row, 'page': 1, 'preview': check, 'observer': self.binding,
                        'findings': note, 'disposition': 'passed'} for row in pdf_rows]
        layout = self.leaf({**reconstruction, 'function': 'layout', 'reviewer': self.binding,
                           'coverage': self.table('layout', package_ref, layout_rows)})
        internal = self.leaf(dict(schema_version=2, kind='internal_acceptance',
                                  manager={**self.binding, 'actor': '/manager'},
                                  manager_admission=check, package=package_ref, candidate=candidate_ref,
                                  reconstruction=review, fidelity=fidelity, layout=layout, criteria=check))
        accepted = self.leaf(dict(schema_version=2, kind='accepted_edition', owner=self.binding,
                                  owner_admission=check, manifest=manifest_ref, work_id=manifest['work_id'],
                                  edition_id=manifest['edition_id'], part_results=candidate['part_results'],
                                  reconstruction=review, fidelity=fidelity, layout=layout,
                                  internal_acceptance=internal, reading_guide=manifest['guide'],
                                  companions=manifest['companions']))
        installed = []
        for row, declaration in zip(pdf_rows, declarations, strict=True):
            data = (self.root / row['pdf']['path']).read_text()
            pdf = self.write(declaration['destination'], data)
            installed.append({**row, 'pdf': pdf, 'bytes': len(data),
                              'mode': (self.root / pdf['path']).stat().st_mode & 0o777})
        root = self.e.package_root('manuscript', manifest['work_id'], manifest['edition_id'])
        published = dict(schema_version=2, kind='published_edition', owner=self.binding,
                         accepted_edition=accepted, work_id=manifest['work_id'],
                         edition_id=manifest['edition_id'], package_root=root,
                         installed_parts=self.table('installed_part', accepted, installed),
                         reading_guide=manifest['guide'], companions=manifest['companions'],
                         predecessor_edition=None)
        path = f'{root}/published.json'
        exact = self.write(path, published)
        self.assertEqual(self.e.inspect_publication(exact, 'manuscript', manifest['work_id'])[2],
                         installed[0]['pdf'])
        incomplete = self.table('installed_part', accepted, installed[:1])
        with self.assertRaisesRegex(RecordError, '^edition_installed_coverage$'):
            self.e.inspect_publication(self.write(path, {**published, 'installed_parts': incomplete}),
                                       'manuscript', manifest['work_id'])
        self.write(note['path'], '= Changed assessment\n')
        with self.assertRaisesRegex(RecordError, '^changed_reference:'):
            self.e.inspect_review(fidelity, 'fidelity', package_ref, candidate_ref, prior=review)


if __name__ == '__main__':
    unittest.main(verbosity=2)
