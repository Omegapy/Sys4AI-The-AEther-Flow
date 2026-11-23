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
from collaboration_task import task_module


class EditionContinuationReview(fixtures.NativeRecordFixture):
    leaf = fixtures.EditionRecords.leaf
    table = fixtures.EditionRecords.table
    indexed = fixtures.EditionRecords.indexed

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
        copy = self.root / 'tools/physics/edition_review.py'
        copy.write_bytes(Path(review.__file__).read_bytes())
        spec = importlib.util.spec_from_file_location('edition_review', copy)
        companion = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(companion)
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
