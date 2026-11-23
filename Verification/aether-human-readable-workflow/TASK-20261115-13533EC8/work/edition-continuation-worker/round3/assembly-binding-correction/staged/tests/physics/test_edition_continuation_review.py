"""Focused structural and current-byte controls. No fixture grants native authority."""
import base64
from contextlib import redirect_stdout
import importlib.util
from io import StringIO
import json
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import research_links as links
import test_changed_research_adapter as fixtures
import build as build_cli
import edition_delivery as builds
import edition_records as ed
import edition_review as review
import native_delivery as native
import source_records as sources
import validate_delivery
from collaboration_task import task_module


class EditionContinuationReview(fixtures.NativeRecordFixture):
    leaf = fixtures.EditionRecords.leaf
    table = fixtures.EditionRecords.table
    indexed = fixtures.EditionRecords.indexed
    explanation = fixtures.EditionRecords.explanation

    def setUp(self):
        super().setUp()
        self.e = ed
        self.serial = 0
        for path, _ in ed.SCHEMAS.values():
            (self.root / path).write_bytes((fixtures.ROOT / path).read_bytes())
        for owner in (ed, builds, review, native, links):
            self.patches.append(patch.object(owner, 'ROOT', self.root))
            self.patches[-1].start()
        self.context = SimpleNamespace(
            root=self.root, assignment='reader', folder=self.root / 'Tasks/fixture', current=Mock(), call=Mock(),
            task={}, o={'execution_id': 'fixture', 'generation': 1},
            orch=task_module(fixtures.ROOT).orch,
            a={'fit': {'reads': ['Research', 'tools']}, 'context': [], 'baseline': 'a' * 64, 'round': 1},
            scope=lambda path: path.startswith(('Research/', 'tools/')),
        )
        self.binding = {'task_path': 'Tasks/fixture/task.json', 'assignment': 'reader',
                        'actor': '/reader', 'execution': 'fixture', 'generation': 1}

    def packet(self, parts):
        draft = fixtures.EditionRecords.explanation(self, self.comp)[0]
        explanation = ed._read_ref(draft)
        continuation = ed._read_ref(explanation['continuation'])
        continuation['modules'] = self.table('source', self.comp, [
            {'position': pos, 'source': ref} for pos, ref in enumerate(parts, 1)
        ])
        continuation['ordered_parts'] = continuation['modules']
        continuation['pending_units'] = self.table('source', self.comp, [
            {'position': 1, 'source': parts[-1]}
        ])
        explanation['continuation'] = self.leaf(continuation)
        document = {key: value for key, value in self.doc.items() if key != 'delivery'}
        document.update(explanation=self.leaf(explanation), edition=None)
        register = self.leaf({'schema_version': 2, 'problem_id': 'draft', 'version': 'v2',
                              'results': [self.result]})
        manifest = {'schema_version': 3, 'kind': 'research_manifest', 'schema': ed.schema_ref('research'),
                    'problem_id': 'draft', 'version': 'v2', 'root': self.base, 'results': register,
                    'question': self.question, 'documents': [document], 'related_work': None,
                    'owner': {'binding': self.binding, 'admission': self.leaf({'scope': 'fixture'}),
                              'baseline': 'a' * 64},
                    'update': {'mode': 'versioned_replace_preserve_prior', 'previous': []}}
        manifest_ref = self.leaf(manifest)
        links.read_manifest(manifest_ref, self.context.a['fit']['reads'])
        frozen = links.frozen_context(manifest, document, self.context.a['fit']['reads'])
        packet = self.leaf({'schema_version': 3, 'research_manifest': manifest_ref,
                            'document_id': 'draft', 'frozen_context': frozen})
        self.context.a['context'] = [packet]
        return packet, frozen

    def test_open_actual_sources_and_keep_exact_pending_window(self):
        parts = [self.write(f'{self.base}/module-{pos:02d}.typ', f'= Module {pos}\n')
                 for pos in range(1, 24)]
        packet, frozen = self.packet(parts)
        first = links.continuation_window(self.context, packet, 'modules')
        self.assertEqual((first['status'], len(first['opened'])), ('pending', 20))
        opened = links.continuation_source(self.context, packet, 'modules', 21)
        self.assertEqual(base64.b64decode(opened['base64']), b'= Module 21\n')
        missing = self.root / parts[-1]['path']
        original = missing.read_bytes()
        missing.unlink()
        pending = links.continuation_window(self.context, packet, 'modules', cursor=first['next'])
        self.assertEqual([row['position'] for row in pending['opened']], [21, 22])
        self.assertEqual(pending['blocked']['position'], 23)
        self.assertEqual(pending['next']['next_position'], 23)
        with self.assertRaisesRegex(sources.RecordError, 'continuation_pending:modules:23:'):
            links.bound_frozen_contexts(self.context)
        missing.write_bytes(original)
        rest = links.continuation_window(self.context, packet, 'modules', cursor=pending['next'])
        self.assertEqual((rest['status'], rest['opened'][0]['source']), ('window_end', parts[-1]))
        result = links.bound_frozen_contexts(self.context)[0]
        self.assertEqual(result['opened_source_counts']['modules'], 23)
        self.assertEqual(result['opened_source_counts']['pending_units'], 1)
        self.assertIn('next_operation', frozen['source_recovery'])
        with self.assertRaisesRegex(sources.RecordError, 'continuation_stale_cursor'):
            links.continuation_window(self.context, packet, 'definitions', cursor=first['next'])
        self.context.a['round'] = 2
        with self.assertRaisesRegex(sources.RecordError, 'continuation_stale_cursor'):
            links.continuation_window(self.context, packet, 'modules', cursor=first['next'])

    def test_emitted_window_includes_metadata_within_byte_limit(self):
        parts = [self.write(f'{self.base}/module-{pos:02d}.typ', f'Module {pos}')
                 for pos in range(1, 25)]
        packet, _ = self.packet(parts)
        opened, cursor = [], None
        with patch.object(ed, 'WINDOW_BYTES', 1800):
            while True:
                page = links.continuation_window(self.context, packet, 'modules', cursor=cursor)
                self.assertLessEqual(len(ed._encode(page)) + 1, ed.WINDOW_BYTES)
                self.assertIsNone(page['blocked'])
                opened.extend(row['source'] for row in page['opened'])
                cursor = page['next']
                if cursor is None:
                    break
        self.assertEqual(opened, parts)

    def test_shared_and_part_changes_preserve_only_unaffected_closure(self):
        assumption = self.write(self.base + '/assumption.typ', 'Earlier assumption')
        source = self.write(self.base + '/part.typ', 'Earlier section')
        review_ref = self.leaf({'edition': 'reconstruction'})
        fidelity = self.leaf({'edition': 'technical check'})
        layout = self.leaf({'edition': 'observed page'})
        build = self.leaf({'edition': 'build record'})
        proof = self.write(self.base + '/stable.lean', 'def fixture := 1')
        trust = self.leaf({'edition': 'check of stable statement and its trust'})
        consumer_rows = [(assumption, review_ref, 'reconstruction'), (review_ref, fidelity, 'fidelity'),
                         (source, build, 'build'), (build, layout, 'layout'),
                         (proof, trust, 'scientific')]

        def selection(edges):
            rows = [{'position': pos, 'dependency': first, 'consumer': second, 'kind': kind}
                    for pos, (first, second, kind) in enumerate(edges, 1)]
            return {'table': self.table('dependency', self.comp, rows), 'subject': self.comp,
                    'binding': ed._record_binding(self.comp)}

        previous = selection(consumer_rows)
        changed_assumption = self.write(assumption['path'], 'Revised assumption')
        changed_source = self.write(source['path'], 'Revised section')
        current = selection([
            (changed_assumption, review_ref, 'reconstruction'), (review_ref, fidelity, 'fidelity'),
            (changed_source, build, 'build'), (build, layout, 'layout'), (proof, trust, 'scientific'),
        ])
        result = links.dependency_impact(self.context, previous, current)
        self.assertEqual({row['kind'] for row in result['affected']},
                         {'build', 'layout', 'reconstruction', 'fidelity'})
        self.assertEqual(result['unaffected'], [{'kind': 'scientific', 'ref': trust}])
        self.write(proof['path'], 'Changed untracked formal source')
        with self.assertRaisesRegex(sources.RecordError, '^changed_reference:'):
            links.dependency_impact(self.context, previous, current)

    def test_native_role_lineage_requires_the_real_running_observation_and_exact_inputs(self):
        manager = 'manager'
        actor = {'assignment_id': 'reader', 'context': [self.comp], 'round': 1,
                 'baseline': 'a' * 64, 'native_id': self.binding['actor'],
                 'native_receipt': {'tool': 'collaboration.spawn_agent', 'result': {'task_name': '/reader'}}}
        roster = {'tool': 'collaboration.list_agents',
                  'result': {'agents': [{'agent_name': '/reader', 'agent_status': 'running'}]}}
        packet, declared = self.leaf({'packet': True}), self.leaf({'context': True})
        value = {'schema_version': 1, 'kind': 'edition_review_dispatch', 'reviewer': self.binding,
                 'function': 'reconstruction', 'package': packet, 'declared_context': declared,
                 'baseline': actor['baseline'], 'round': 1, 'inputs': actor['context'],
                 'native_receipt': actor['native_receipt'], 'roster': self.leaf(roster),
                 'context_mode': 'empty_native_start', 'observation': 'Fixture scope only.'}
        record = {'reviewer': self.binding, 'function': 'reconstruction', 'package': packet,
                  'context_isolation': self.leaf(value)}
        events = [
            {'revision': 2, 'kind': 'assignment.reserve',
             'data': {'assignment_id': 'reader', 'context': actor['context']}},
            {'revision': 4, 'kind': 'assignment.observe', 'generation': 1,
             'data': {'assignment_id': 'reader', 'receipt': roster}},
        ]
        ledger = SimpleNamespace(reads=['Research'], o={'manager_id': manager, 'generation': 1},
                                 orch=self.context.orch, artifact=Mock(return_value=('dispatch', {'revision': 5})),
                                 call=lambda function, *args, **kwargs: function(*args, **kwargs))
        admission = {'orchestration': {'events': events}}
        chosen = {'declared_context': declared}
        review._dispatch(ledger, record, actor, admission, chosen, {'revision': 7})
        for change, expected in (
            ({'inputs': [packet]}, 'dispatch_binding'),
            ({'function': 'fidelity'}, 'dispatch_binding'),
            ({'roster': self.leaf({**roster, 'result': {'agents': []}})}, 'dispatch_observation'),
        ):
            with self.subTest(expected=expected):
                ref = self.leaf({**value, **change})
                with self.assertRaisesRegex(sources.RecordError, expected):
                    review._dispatch(ledger, {**record, 'context_isolation': ref},
                                     actor, admission, chosen, {'revision': 7})

    def test_preview_substitution_and_incomplete_page_observation(self):
        manifest, package, candidate, part_ref = [self.leaf({'identity': pos}) for pos in range(4)]
        pdf = self.write(self.base + '/candidate.pdf', '%PDF-fixture\n')
        correct, substituted = self.leaf({'preview': 'selected'}), self.leaf({'preview': 'wrong'})
        period = self.table('coverage_interval', self.comp, [
            {'position': 1, 'first': 1, 'count': 2, 'receipt': self.leaf({'interval': True})}])
        part = {'part_id': 'part-0001', 'page_index': period, 'declaration': self.comp,
                'page_count': 2, 'pdf': pdf}
        candidate_value = {'manifest': manifest, 'part_results': self.table('part_result', manifest, [
            {'position': 1, 'part_id': 'part-0001', 'candidate': part_ref}])}
        note = self.write(self.base + '/page-note.typ', '= Layout fixture\nNo actual visual assessment.')
        pages = [{'position': i, 'part_id': 'part-0001', 'page': i, 'pdf': pdf,
                  'preview': correct, 'observer': self.binding, 'findings': note, 'disposition': 'passed'}
                 for i in range(1, 3)]
        ledger = SimpleNamespace(reads=['Research'])
        reader = ed.read_record
        with (
            patch.object(ed, 'read_record', side_effect=lambda ref, kind, *args: (
                part if kind == 'part_candidate' else reader(ref, kind, *args))),
            patch.object(review, '_range', return_value={'pages': [
                {'page': i, 'render': {'source': correct}} for i in range(1, 3)]}),
        ):
            for rows, error in ((pages, None), (pages[:-1], 'edition_layout_page_coverage'),
                                ([pages[0], {**pages[1], 'preview': substituted}],
                                 'edition_layout_preview_binding')):
                layout = {'package': package, 'coverage': self.table('layout', package, rows)}
                layout_ref = self.leaf(layout)
                if error is None:
                    review._layout_matches(ledger, layout_ref, layout, {'candidate': candidate},
                                           candidate_value, ['Research'])
                else:
                    with self.assertRaisesRegex(sources.RecordError, error):
                        review._layout_matches(ledger, layout_ref, layout, {'candidate': candidate},
                                               candidate_value, ['Research'])

    def test_first_readers_open_order_and_neutral_locators_before_acceptance(self):
        candidate = self.leaf({'fixture': 'bounded ordered PDF anchor'})
        pdfs = [self.write(f'{self.base}/reader-part-{i}.pdf', f'%PDF-test fixture {i}\n') for i in (1, 2)]
        order = self.table('ordered_pdf', candidate, [
            {'position': i, 'part_id': ed.part_identifier(i), 'pdf': ref}
            for i, ref in enumerate(pdfs, 1)])
        anchor = self.leaf({'position': 1, 'locator': self.loc})
        anchors = self.table('source', candidate, [{'position': 1, 'source': anchor}])
        declared = self.leaf({'section_anchors': anchors})
        withheld = {'path': 'Private/author-answers.json', 'sha256': 'f' * 64}
        package = self.leaf({'schema_version': 2, 'kind': 'review_package', 'manifest': withheld,
                             'candidate': candidate, 'reader_profile': self.comp, 'ordered_pdfs': order,
                             'guide': self.source, 'companions': withheld, 'declared_context': declared})
        ledger = SimpleNamespace(
            reads=['Research'], actor={'context': [package]}, orch=self.context.orch, unchanged=Mock(),
            call=lambda function, *args, **kwargs: function(*args, **kwargs),
        )
        with patch.object(review, '_Ledger', return_value=ledger):
            selected = review.reading_window(self.binding, package)
            self.assertEqual([row['pdf'] for row in selected['pdfs']['records']], pdfs)
            self.assertEqual(review.reconstruction_anchor(self.binding, package, 1)['locator'], self.loc)
        self.assertNotIn(withheld['path'], json.dumps(selected))

    def _fixture_companion(self):
        copy = self.root / 'tools/physics/edition_review.py'
        copy.write_bytes(Path(review.__file__).read_bytes())
        spec = importlib.util.spec_from_file_location('edition_review', copy)
        companion = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(companion)
        return companion

    def _part(self, manifest_ref, owner, source, position=1):
        return self.leaf(builds._value(
            'part_candidate', owner=owner, owner_admission=self.comp, manifest=manifest_ref,
            position=position, part_id=ed.part_identifier(position), declaration=self.comp,
            implementation=self.comp, runtime=self.comp, observed_inputs=self.comp, compile_run=self.comp,
            label_query_run=self.comp, pdf=source, pdf_bytes=20, page_count=1, page_index=self.comp,
            accounting=self.comp, state='pending_review', failure=None))

    def test_public_review_handoff_opens_separately_prepared_package_as_builder(self):
        manifest, _ = fixtures.EditionRecords.edition(self, 1)
        builder = manifest['owner']
        preparer = {**builder, 'assignment': 'preparer', 'actor': '/preparer'}
        manifest_ref = self.leaf(manifest)
        pdf = self.write(self.base + '/fixture.pdf', '%PDF-controlled fixture\n')
        part_ref = self._part(manifest_ref, builder, pdf)
        part_results = self.table('part_result', manifest_ref, [
            {'position': 1, 'part_id': 'part-0001', 'candidate': part_ref}])
        collected = builds._value('edition_candidate', owner=builder, owner_admission=self.comp,
                                  manifest=manifest_ref, work_id=manifest['work_id'],
                                  edition_id=manifest['edition_id'], part_results=part_results,
                                  accounting=self.comp)
        candidate = self.leaf(collected)
        scope = self.root / self.base / 'preparer'
        task_packet = {'orchestration': {'assignments': {'preparer': {
            'function': 'worker', 'subtask_id': 'prepare', 'context': [candidate]
        }}, 'subtasks': {'prepare': {
            'baseline': {'requirements': [review.PLAN_STEP + '012']}
        }}}}

        def authority(binding):
            return SimpleNamespace(binding=binding, reads=['Research', 'tools'],
                                   actor={'context': [candidate]}, stage=Mock(return_value=scope),
                                   unchanged=Mock(), historical=Mock(return_value=task_packet))

        def snapshot(binding, folder):
            return self.write((folder / 'admission.json').relative_to(self.root).as_posix(),
                              {'fixture': 'separate preparer admission'})

        companion = self._fixture_companion()
        path = self.root / manifest_ref['path']
        with (
            patch.dict(sys.modules, {'edition_review': companion}),
            patch.object(companion, '_Ledger', side_effect=authority),
            patch.object(companion, '_inspect_build', return_value=(manifest, collected)),
            patch.object(companion, '_snapshot', side_effect=snapshot),
            patch.object(sources, 'retained_scope', return_value=scope),
        ):
            prepared = companion.prepare_package(path, preparer, candidate)
            reply = validate_delivery.freshness(
                path, builder, checkpoint='review_handoff', record_path=self.root / prepared['record']['path'])
            self.assertEqual(reply['status'], 'current', reply)
            self.assertEqual(reply['review_state'], 'ready_for_assigned_review')
            self.assertEqual(reply['record'], prepared['record'])
            with self.assertRaisesRegex(sources.RecordError, 'edition_review_stage_separation'):
                companion.prepare_package(path, builder, candidate)
            rejected = validate_delivery.freshness(
                path, preparer, checkpoint='review_handoff', record_path=self.root / prepared['record']['path'])
            self.assertEqual(rejected['code'], 'manifest_schema_or_owner')

    def test_published_assembly_binds_original_builder_at_public_facade(self):
        manifest, declarations = fixtures.EditionRecords.edition(self, 1)
        builder = manifest['owner']
        promoter = {**builder, 'assignment': 'promoter', 'actor': '/promoter'}
        publisher = {**builder, 'assignment': 'publisher', 'actor': '/publisher'}
        manifest_ref = self.leaf(manifest)
        accepted = self.leaf(builds._value(
            'accepted_edition', owner=promoter, owner_admission=self.comp, manifest=manifest_ref,
            work_id=manifest['work_id'], edition_id=manifest['edition_id'], part_results=self.comp,
            reconstruction=self.comp, fidelity=self.comp, layout=self.comp, internal_acceptance=self.comp,
            reading_guide=manifest['guide'], companions=manifest['companions']))
        pdf = self.write(self.base + '/published-part.pdf', '%PDF-assembly fixture\n')
        published = builds._value(
            'published_edition', owner=publisher, accepted_edition=accepted, work_id=manifest['work_id'],
            edition_id=manifest['edition_id'], package_root=self.base, installed_parts=self.comp,
            reading_guide=manifest['guide'], companions=manifest['companions'], predecessor_edition=None)
        edition = self.leaf(published)
        subject = manifest['logical_composition']
        source = ed._read_ref(declarations[0]['composition'])['entrypoint']
        order = self.table('source', subject, [{'position': 1, 'source': source}])
        frozen = {'source_recovery': {'source_tables': {'ordered_parts': order}}}
        doc = {'edition': edition, 'document_id': manifest['work_id'], 'composition': subject,
               'explanation': manifest['explanation'], 'entrypoint': self.source, 'fragments': [],
               'channel': 'accepted_result'}
        result = {'result_id': 'fixture-result', 'assignment_id': 'source-owner', 'round': 1, 'baseline': 'a'*64}
        self.context.o['assignments'] = {'source-owner': {'native_id': '/source-owner'}}
        observations = []

        def delivery_reader(path, binding, *, checkpoint, record_path):
            self.assertEqual(Path(path), self.root / manifest_ref['path'])
            self.assertEqual(binding, builder)
            self.assertEqual(checkpoint, 'final_delivery')
            self.assertEqual(Path(record_path), self.root / edition['path'])
            self.assertEqual(ed.read_record(edition, 'published_edition')['owner'], publisher)
            observations.append(edition)
            return {'status': 'current', 'record': edition}

        with (
            patch.object(links, '_complete_sources', return_value={'ordered_parts': 1}),
            patch.object(ed, 'inspect_publication', return_value=(published, manifest, pdf)),
            patch.object(native, '_edition_delegate', return_value=delivery_reader) as delegate,
        ):
            assembled = links._edition_assembly(self.context, self.comp, doc, frozen, result, 'fixture-subtask')
            self.assertEqual(assembled['build_observation'], 'current')
            self.assertEqual(assembled['published_edition'], edition)
            self.assertEqual(assembled['PDF'], pdf)
            stale = validate_delivery.freshness(self.root / manifest_ref['path'], publisher,
                                                 checkpoint='final_delivery', record_path=edition['path'])
            self.assertEqual(stale['code'], 'manifest_schema_or_owner')
        self.assertEqual(observations, [edition])
        delegate.assert_called_once_with('edition_publication', 'freshness')

    def _family_fixture(self, function, native_function):
        """Use exact schema and registry joins with isolated canonical decision gates."""
        folder = self.root / 'Tasks/fixture'
        ledger = review._Ledger.__new__(review._Ledger)
        ledger.binding = self.binding
        ledger.folder = folder
        ledger.reads = ['Research', 'Tasks']
        orchestrated = {'manager_id': 'manager', 'generation': 1, 'execution_id': 'fixture',
                        'artifacts': {}, 'events': [], 'candidates': {}, 'reviews': {}, 'assignments': {}}
        ledger.o = orchestrated
        ledger.task = {'orchestration': orchestrated}
        actor = {'assignment_id': 'reader', 'function': native_function, 'subtask_id': 'family',
                 'context': [], 'fit': {'reads': ['Research', 'Tasks'], 'writes': [self.base + '/reviews']}}
        faults = {}

        def register(ref, aid, by):
            path = f'artifacts/orchestration/{aid}.json'
            registered = self.write(f'Tasks/fixture/{path}', (self.root / ref['path']).read_text())
            self.assertEqual(registered['sha256'], ref['sha256'])
            orchestrated['artifacts'][aid] = {'path': path, 'sha256': ref['sha256'],
                                              'assignment_id': by, 'generation': 1}
            orchestrated['events'].append(
                {'kind': 'artifact.register', 'revision': len(orchestrated['events']) + 1,
                 'generation': 1, 'execution_id': 'fixture',
                 'data': {'artifact_id': aid, 'assignment_id': by, 'source_path': ref['path']}})
            return registered

        def state(operation, *arguments):
            if operation in faults:
                raise sources.RecordError(faults[operation])
            if operation == 'evidence_current':
                artifact = orchestrated['artifacts'][arguments[0]]
                sources.reference({'path': 'Tasks/fixture/' + artifact['path'], 'sha256': artifact['sha256']})
                return artifact
            if operation == 'producer':
                return orchestrated['assignments'][arguments[0]]
            return {'candidate_set': list(orchestrated['candidates']), 'review_set': list(orchestrated['reviews']),
                    'verified_current': {'fixture': 'verified canonical result'}}[operation]

        ledger.state = state
        template, _ = fixtures.EditionRecords.edition(self, 1)
        rows = []
        prior_rows = []
        solver = {**self.binding, 'assignment': 'solver', 'actor': '/solver'}
        solver_scope = self.base + '/first-review'
        for work in review.records.FAMILY_OUTPUTS:
            manifest = self.leaf({**template, 'work_id': work})
            candidate = self.leaf(builds._value(
                'edition_candidate', owner=template['owner'], owner_admission=self.comp,
                manifest=manifest, work_id=work, edition_id=template['edition_id'],
                part_results=self.comp, accounting=self.comp))
            package = self.write(f'{self.base}/review-packages/{candidate["sha256"]}/package.json', builds._value(
                'review_package', manifest=manifest, candidate=candidate, reader_profile=self.comp,
                ordered_pdfs=self.comp, guide=self.source, companions=self.comp, declared_context=self.comp))
            assessment_record = builds._value(
                'review', function=function, package=package, candidate=candidate,
                reviewer=self.binding, admission=self.comp,
                role_reads={'role_sha256': 'a' * 64, 'agents_sha256': 'b' * 64, 'evidence': 'Fixture role reads.'},
                prior_review=None, context_isolation=self.comp,
                coverage=self.comp, findings=self.comp, corrections_rechecked=self.comp,
                note=self.source, disposition='passed', limitations=['Fixture scope.'])
            if function == 'fidelity':
                first = self.write(f'{solver_scope}/{work}.json',
                                   {**assessment_record, 'function': 'reconstruction', 'reviewer': solver})
                register(first, 'first-' + work, 'solver')
                prior_rows.append({'work_id': work, 'package': package, 'review': first})
                assessment_record['prior_review'] = first
            assessment = self.write(f'{self.base}/reviews/{work}.json', assessment_record)
            register(assessment, 'review-' + work, 'reader')
            rows.append({'work_id': work, 'package': package, 'review': assessment})
        roster = self.leaf({'schema_version': 1, 'kind': 'edition_family_package_roster',
                            'rows': [{key: row[key] for key in ('work_id', 'package')} for row in rows]})
        roster_ref = register(roster, review.FAMILY_ROSTER_PREFIX + 'fixture', 'manager')
        subtask = {'baseline': {'inputs': [roster_ref], 'requirements': [review.PLAN_STEP + '022']}}
        actor['context'] = [self.source, roster_ref, *(row['package'] for row in rows)]
        valid = {'schema_version': 1, 'kind': 'edition_family_review_set', 'roster': roster_ref,
                 'reviewer': self.binding, 'function': function, 'rows': rows}
        domain_candidate = {'assignment_id': 'reader'}
        collection, key = (('candidates', 'artifact_id') if native_function == 'solver'
                           else ('reviews', 'findings'))
        orchestrated[collection]['selected'] = domain_candidate
        if prior_rows:
            prior_index = self.write(f'{solver_scope}/index.json', {
                **valid, 'function': 'reconstruction', 'reviewer': solver, 'rows': prior_rows,
            })
            register(prior_index, 'matched-index', 'solver')
            orchestrated['assignments']['solver'] = {'assignment_id': 'solver', 'native_id': '/solver',
                                                     'fit': {'writes': [solver_scope]}}
            orchestrated['candidates']['matched'] = {'assignment_id': 'solver', 'artifact_id': 'matched-index'}
            domain_candidate['candidate_id'] = 'matched'
            actor['context'].extend(row['review'] for row in prior_rows)

        def select_index(value):
            aid = f'fixture-index-{len(orchestrated["events"])}'
            register(self.write(f'{self.base}/reviews/{aid}.json', value), aid, 'reader')
            domain_candidate[key] = aid

        select_index(valid)
        selected_ref = rows[0]['review']
        selected = ed.read_record(selected_ref, 'review')
        return SimpleNamespace(ledger=ledger, actor=actor, subtask=subtask, rows=rows, valid=valid,
                               select_index=select_index, selected_ref=selected_ref, selected=selected,
                               faults=faults, candidate=domain_candidate, key=key, prior_rows=prior_rows)

    def test_coordinated_family_uses_one_current_index_per_candidate_or_assigned_review(self):
        for function, native_function in (('reconstruction', 'solver'), ('fidelity', 'reviewer')):
            fixture = self._family_fixture(function, native_function)
            event = review._canonical_review(fixture.ledger, fixture.actor, fixture.selected_ref,
                                             fixture.selected, fixture.subtask)
            self.assertEqual(event['data']['source_path'], fixture.selected_ref['path'])
            for name in ('candidate_set', 'review_set', 'verified_current'):
                fixture.faults[name] = f'fixture_stale_{name}'
                with self.assertRaisesRegex(sources.RecordError, f'fixture_stale_{name}'):
                    review._canonical_review(fixture.ledger, fixture.actor, fixture.selected_ref,
                                             fixture.selected, fixture.subtask)
                fixture.faults.clear()
            if native_function == 'reviewer':
                misplaced = fixture.actor['context'].pop()
                with self.assertRaisesRegex(sources.RecordError, 'edition_family_review_matched_prior'):
                    review._canonical_review(fixture.ledger, fixture.actor, fixture.selected_ref,
                                             fixture.selected, fixture.subtask)
                fixture.actor['context'].append(misplaced)

    def test_coordinated_family_holds_missing_wrong_mixed_or_detached_members(self):
        fixture = self._family_fixture('reconstruction', 'solver')
        rows = fixture.rows

        def check(code):
            with self.assertRaisesRegex(sources.RecordError, code):
                review._canonical_review(fixture.ledger, fixture.actor, fixture.selected_ref,
                                         fixture.selected, fixture.subtask)

        cases = (
            (rows[:-1], 'edition_family_review_membership'),
            ([rows[1], rows[0], *rows[2:]], 'edition_family_review_order'),
            ([*rows[:-1], {**rows[-1], 'work_id': 'different-work'}], 'edition_family_review_order'),
            ([*rows[:-1], {**rows[-1], 'package': rows[0]['package']}], 'edition_family_review_package_binding'),
            ([*rows[:-1], {**rows[-1], 'review': rows[0]['review']}], 'edition_family_review_member_scope'),
        )
        for selected, code in cases:
            with self.subTest(code=code):
                fixture.select_index({**fixture.valid, 'rows': selected})
                check(code)
        original = ed.read_record(rows[-1]['review'], 'review')
        mixed = self.write(self.base + '/reviews/different-reader.json',
                           {**original, 'reviewer': {**self.binding, 'actor': '/different-reader'}})
        fixture.select_index({**fixture.valid, 'rows': [*rows[:-1], {**rows[-1], 'review': mixed}]})
        check('edition_family_review_member_binding')
        detached = self.write(self.base + '/reviews/detached.json', original)
        fixture.select_index({**fixture.valid, 'rows': [*rows[:-1], {**rows[-1], 'review': detached}]})
        check('edition_review_artifact_lineage')
        fixture.select_index(fixture.valid)
        fixture.subtask['baseline']['requirements'] = [review.PLAN_STEP + '014']
        check('edition_review_step')
        fixture.subtask['baseline']['requirements'] = [review.PLAN_STEP + '022']
        for disposition in ('incomplete', 'defect'):
            held = self.write(self.base + f'/reviews/{disposition}.json', {**original, 'disposition': disposition})
            fixture.select_index({**fixture.valid, 'rows': [*rows[:-1], {**rows[-1], 'review': held}]})
            check('edition_family_review_member_pending')
        fixture.select_index(fixture.valid)
        fixture.actor['context'].pop()
        check('edition_family_review_assigned_packages')
        fixture.actor['context'].append(rows[-1]['package'])
        old_candidate = original['candidate']
        (self.root / old_candidate['path']).write_text('{}')
        check('changed_reference:')

    def test_single_logical_work_can_still_select_the_original_review_artifact(self):
        for function, native_function in (('reconstruction', 'solver'), ('fidelity', 'reviewer')):
            fixture = self._family_fixture(function, native_function)
            fixture.actor['context'] = [fixture.rows[0]['package']]
            fixture.subtask['baseline']['inputs'] = []
            work = fixture.rows[0]['work_id']
            fixture.candidate[fixture.key] = 'review-' + work
            if fixture.prior_rows:
                fixture.actor['context'].append(fixture.prior_rows[0]['review'])
                fixture.ledger.o['candidates']['matched']['artifact_id'] = 'first-' + work
            actual = review._canonical_review(fixture.ledger, fixture.actor, fixture.selected_ref,
                                              fixture.selected, fixture.subtask)
            self.assertEqual(actual['data']['source_path'], fixture.selected_ref['path'])
            with self.assertRaisesRegex(sources.RecordError, 'edition_review_task_function'):
                review._canonical_review(fixture.ledger, fixture.actor, fixture.selected_ref,
                                         {**fixture.selected, 'function': 'layout'}, fixture.subtask)

    def test_public_promote_cli_retains_success_status_in_isolated_owner_fixture(self):
        """Load the exact staged companion through the real fixed module-origin check."""
        manifest = self.leaf({'schema_version': 3})
        candidate, layout, package, approval, reconstruction, fidelity, admission = [
            self.leaf({'fixture': position}) for position in range(7)]
        packet = self.leaf({'schema_version': 2, 'kind': 'edition_evidence', 'package': package,
                            'reconstruction': reconstruction, 'fidelity': fidelity,
                            'internal_acceptance': approval})
        missing = ed._read_ref(packet)
        missing.pop('reconstruction')
        incomplete_packet = self.leaf(missing)
        built = {'owner': {**self.binding, 'actor': '/builder'}, 'work_id': 'control',
                 'edition_id': 'a' * 32, 'part_results': self.comp}
        promoter_scope = self.root / self.base / 'promoter'
        ledger = SimpleNamespace(
            reads=['Research'], actor={'context': [candidate, layout, package, approval, packet]},
            stage=Mock(return_value=promoter_scope), unchanged=Mock(), historical=Mock())
        companion = self._fixture_companion()
        argv = ['build.py', 'promote', manifest['path'], '--binding-json', json.dumps(self.binding),
                '--candidate-record', candidate['path'], '--layout-review', layout['path'],
                '--edition-evidence', packet['path']]
        output = StringIO()
        incomplete_output = StringIO()
        with (
            patch.dict(sys.modules, {'edition_review': companion}),
            patch.object(build_cli, 'ROOT', self.root),
            patch.object(native, 'admitted_scope', return_value=promoter_scope),
            patch.object(native, 'task_record', return_value={'orchestration': {'assignments': {
                'reader': {'fit': {'reads': ['Research']}}
            }}}),
            patch.object(companion, '_Ledger', return_value=ledger),
            patch.object(companion, '_snapshot', return_value=admission),
            patch.object(companion, '_inspect_package', return_value=(
                {}, {'guide': self.source, 'companions': self.comp}, built)),
            patch.object(companion, '_accepted_content') as acceptance,
            patch.object(sys, 'argv', argv),
            redirect_stdout(output),
        ):
            self.assertEqual(build_cli.main(), 0, output.getvalue())
            with patch.object(sys, 'argv', [*argv[:-1], incomplete_packet['path']]), redirect_stdout(incomplete_output):
                self.assertEqual(build_cli.main(), 78, incomplete_output.getvalue())
        reply = json.loads(output.getvalue())
        self.assertEqual((reply['status'], reply['scope']), ('accepted', 'private_stage'))
        self.assertEqual(reply['candidate'], candidate)
        self.assertEqual(ed.read_record(reply['record'], 'accepted_edition')['owner'], self.binding)
        self.assertEqual(json.loads(incomplete_output.getvalue())['status'], 'blocked')
        acceptance.assert_called_once()
