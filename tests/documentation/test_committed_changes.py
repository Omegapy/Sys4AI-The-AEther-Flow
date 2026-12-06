"""Selected committed reads, scientific scope and advisory delivery behavior."""

from contextlib import contextmanager
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

from test_html_build import FIGURE, ROOT, SOURCE, git, put, request

sys.path.insert(0, str(ROOT / '.agents/skills/curate/scripts'))
from change_journal import DocumentationJournal
from committed_changes import build_index, reconcile_documentation
from curator_events import catch_up_signal, commit_signal, decode_documentation_wake
from curator_git import LocalGit
from curator_policy import PolicyError, digest
from curator_queue import DeliveryQueue
import html_build
import provenance
from source_records import RecordError

NOW = '2026-12-02T12:00:00Z'


def content(raw):
    return sha256(raw).hexdigest()


def build_inputs(root, recipe, local_git):
    branch = local_git.head()
    scope = {'project_id': 'fixture-research', 'repository_id': local_git.repository_id,
             'coordination_root': str(root), 'branch': branch['branch'], 'profile_id': 'default-html'}
    bundle, receipt = html_build.build_bundle(root, recipe)
    manifests = {entry['id']: bundle[html_build.manifest_path(entry['id'])]
                 for entry in [*recipe['pages'], recipe['collection']]}
    selected = set()
    for entry in [*recipe['pages'], recipe['collection']]:
        selected.update(row['ref']['path'] for row in entry['build']['dependencies'])
    generated = {}
    collection = provenance.read_manifest(manifests[recipe['collection']['id']])
    for member in collection['build']['members']:
        generated.update({member[key]['path']: {'kind': 'generated'} for key in ('candidate', 'entrypoint')})
    tracked = frozenset(git(root, 'ls-tree', '-r', '--name-only', '-z', 'HEAD').decode().split('\0'))
    admitted = {**bundle, **{path: (root / path).read_bytes() for path in selected}}
    raw_recipe = provenance.canonical_bytes(recipe)
    selection = {'schema_version': 1, 'scope': scope, 'initial_snapshot': branch,
                 'policy_sha256': content(b'approved policy'), 'owner_selection_sha256': content(b'owner selection'),
                 'build_request_sha256': content(raw_recipe),
                 'manifest_sha256s': {key: content(raw) for key, raw in manifests.items()},
                 'origins': {**{path: {'kind': 'committed' if path in tracked else 'pinned'} for path in selected},
                             **generated}}
    kwargs = {'selection': selection, 'manifests': manifests, 'build_request': raw_recipe,
              'admitted_bytes': admitted}
    return bundle, receipt, kwargs


@contextmanager
def committed_fixture():
    with tempfile.TemporaryDirectory(prefix='committed-docs-') as area:
        root = Path(area).resolve() / 'source'
        recipe = request(root)
        git(root, 'add', '--', html_build.STYLE, FIGURE)
        git(root, 'commit', '-qm', 'Pin fixture render inputs')
        snapshot = git(root, 'rev-parse', 'HEAD').decode().strip()
        for entry in [*recipe['pages'], recipe['collection']]:
            entry['build']['snapshot'] = snapshot
            for row in entry['build']['dependencies']:
                if row['snapshot'] is not None:
                    row['snapshot'] = snapshot
                if row['kind'] in ('source', 'owner_evidence'):
                    row['impact'] = 'scientific'
        executable = Path(shutil.which('git')).resolve(strict=True)
        local_git = LocalGit(root, executable, content(executable.read_bytes()), max_seconds=20)
        bundle, receipt, kwargs = build_inputs(root, recipe, local_git)
        selection = kwargs['selection']
        index = build_index(**kwargs)
        queue = DeliveryQueue(root, selection['scope']['project_id'], local_git.repository_id)
        journal = DocumentationJournal(queue, scope=selection['scope'])
        yield root, recipe, local_git, journal, kwargs, index, bundle, receipt


def advance(root, path, raw):
    put(root, path, raw)
    git(root, 'add', '--', path)
    git(root, 'commit', '-qm', 'Move exact fixture input')


def reconcile(local_git, journal, selection, index, wake=None):
    return reconcile_documentation(selection=selection, index=index, git=local_git,
                                   journal=journal, event_ref=wake)


def event_context(selection):
    return {**{key: selection['scope'][key] for key in ('project_id', 'repository_id', 'coordination_root', 'branch')},
            'policy_sha256': selection['policy_sha256'], 'snapshot': content(b'original wake snapshot'),
            'source_sha256': content(b'signal observation')}


def enqueue(queue, event):
    result = queue.enqueue(event)
    return {key: result[key] for key in ('event_id', 'sha256')}


class CommittedChangesTests(unittest.TestCase):
    def test_exact_build_and_mutable_status_have_the_same_work_identity(self):
        with committed_fixture() as (root, recipe, local_git, journal, kwargs, index, files, receipt):
            self.assertEqual(html_build.build_bundle(root, recipe), (files, receipt))
            original = reconcile(local_git, journal, kwargs['selection'], index)
            self.assertEqual((original['state'], original['pending']), ('discovered', []))
            revised = deepcopy(kwargs)
            guide = provenance.read_manifest(revised['manifests']['guide'])
            # Readback bytes may change without changing the immutable candidate.
            revised['manifests']['guide'] = provenance.canonical_bytes(guide) + b'\n'
            revised['selection']['manifest_sha256s']['guide'] = content(revised['manifests']['guide'])
            current = build_index(**revised)
            self.assertEqual(current.catalogue_sha256, index.catalogue_sha256)
            self.assertEqual(current.read()['rebuild_keys'], index.read()['rebuild_keys'])
            advance(root, html_build.manifest_path('guide'), revised['manifests']['guide'])
            after_status = reconcile(local_git, journal, revised['selection'], current)
            self.assertEqual(after_status['pending'], [])
            self.assertEqual(after_status['changes'], [])
            self.assertEqual((after_status['model_calls'], after_status['content_writes'], after_status['memory_writes']),
                             (0, 0, 0))
            self.assertEqual(journal.queue.status(), [])
            self.assertEqual(html_build.build_bundle(root, recipe), (files, receipt))

    def test_css_figure_and_science_affect_only_their_declared_inputs(self):
        with committed_fixture() as (root, _, local_git, journal, kwargs, index, _, _):
            selection = kwargs['selection']
            self.assertEqual(reconcile(local_git, journal, selection, index)['pending'], [])
            css = (root / html_build.STYLE).read_bytes()
            advance(root, html_build.STYLE, css + b'\n/* scoped print fixture */\n')
            render = reconcile(local_git, journal, selection, index)
            self.assertEqual({row['target'] for row in render['work']}, {'page:guide', 'collection:reading'})
            self.assertTrue(all(row['kind'] == 'render' and row['correspondence_eligible']
                                for row in render['work']))
            page = next(row for row in render['work'] if row['target'] == 'page:guide')
            self.assertEqual(page['checks'], ['output', 'links', 'accessibility', 'visual'])
            original = (root / FIGURE).read_bytes()
            advance(root, FIGURE, original.replace(b'#cce8dd', b'#ccbbee'))
            figure = reconcile(local_git, journal, selection, index)
            self.assertIn('figure:guide:sample-shape', {row['target'] for row in figure['work']})
            self.assertEqual(next(row for row in figure['work']
                                  if row['target'].startswith('figure:'))['kind'], 'render')
            advance(root, SOURCE, b'The committed synthetic source changed.\n')
            science = reconcile(local_git, journal, selection, index)
            self.assertEqual({row['target'] for row in science['work'] if row['kind'] == 'scientific'},
                             {'page:guide', 'figure:guide:sample-shape'})
            self.assertTrue(all(not row['correspondence_eligible']
                                for row in science['work'] if row['kind'] == 'scientific'))
            self.assertTrue(science['superseded'])
            advance(root, 'unrelated.txt', b'Irrelevant committed data.\n')
            untouched = reconcile(local_git, journal, selection, index)
            self.assertEqual(untouched['pending'], science['pending'])
            self.assertEqual(untouched['work'], [])
            advance(root, html_build.STYLE, css)
            restored = reconcile(local_git, journal, selection, index)
            self.assertIn('page:guide', {row['target'] for row in restored['work']})
            self.assertEqual(index.read()['rebuild_keys'], build_index(**kwargs).read()['rebuild_keys'])

    def test_selector_uses_observed_head_for_replayed_and_missed_advisory_signals(self):
        with committed_fixture() as (root, _, local_git, journal, kwargs, index, _, _):
            selection = kwargs['selection']
            context = event_context(selection)
            base = local_git.head()['commit']
            self.assertIsNone(catch_up_signal(context, base, base, created_at=NOW))
            original = commit_signal(context, base, created_at=NOW)
            repeated = commit_signal(context, base, created_at='2026-12-02T12:01:00Z')
            self.assertEqual(original['operation_id'], repeated['operation_id'])
            self.assertNotEqual(original['event_id'], repeated['event_id'])
            first_ref = enqueue(journal.queue, original)
            duplicate_ref = enqueue(journal.queue, repeated)
            self.assertEqual(first_ref, enqueue(journal.queue, original))
            first = reconcile(local_git, journal, selection, index, first_ref)
            self.assertEqual(reconcile(local_git, journal, selection, index, duplicate_ref)['discovery'], first['discovery'])
            advance(root, SOURCE, b'Exact missed-event fixture.\n')
            missed = reconcile(local_git, journal, selection, index)
            self.assertEqual(missed['reason'], 'affected_work')
            catch = enqueue(journal.queue, catch_up_signal(context, base, local_git.head()['commit'], created_at=NOW))
            replay = reconcile(local_git, journal, selection, index, catch)
            self.assertEqual(replay['discovery'], missed['discovery'])
            self.assertEqual(reconcile(local_git, journal, selection, index, first_ref)['state'], 'unchanged')
            self.assertEqual(journal.read()['revision'], 2)
            journal.queue.advance_cursor('documentation-fixture', context['branch'], None, catch['event_id'])
            self.assertEqual(journal.read()['pending'], missed['pending'])
            self.assertTrue(all(row['status'] == 'pending' for row in journal.queue.status()))
            corrupt = {**first_ref, 'sha256': 'f' * 64}
            self.assertEqual(reconcile(local_git, journal, selection, index, corrupt)['reason'],
                             'documentation_wake_identity')
            foreign = {**context, 'policy_sha256': 'f' * 64}
            foreign_ref = enqueue(journal.queue, commit_signal(foreign, base, created_at=NOW))
            self.assertEqual(reconcile(local_git, journal, selection, index, foreign_ref)['reason'],
                             'documentation_wake_scope')
            with self.assertRaisesRegex(PolicyError, 'does not match'):
                decode_documentation_wake({**original, 'event_id': 'forged'}, scope=context)

    def test_generated_member_drift_is_integrity_without_science_or_owner_effect(self):
        with committed_fixture() as (root, _, local_git, journal, kwargs, index, _, _):
            selection = kwargs['selection']
            reconcile(local_git, journal, selection, index)
            path = html_build.manifest_path('guide', candidate=True)
            advance(root, path, b'Changed generated member bytes.\n')
            result = reconcile(local_git, journal, selection, index)
            self.assertEqual({row['target'] for row in result['work']}, {'page:guide', 'collection:reading'})
            self.assertEqual({row['kind'] for row in result['work']}, {'integrity'})
            self.assertEqual((result['model_calls'], result['memory_writes'], result['content_writes']), (0, 0, 0))
            self.assertEqual(journal.read()['completions'], [])

    def test_scope_history_required_source_and_build_origin_holds_keep_anchor(self):
        with committed_fixture() as (root, _, local_git, journal, kwargs, index, _, _):
            selection = kwargs['selection']
            reconcile(local_git, journal, selection, index)
            baseline = local_git.head()
            advance(root, SOURCE, b'Selected new source.\n')
            current = reconcile(local_git, journal, selection, index)
            current_commit = local_git.head()['commit']
            git(root, 'checkout', '--detach', baseline['commit'])
            self.assertEqual(reconcile(local_git, journal, selection, index)['reason'], 'branch_unselected')
            git(root, 'switch', '-q', '-')
            git(root, 'update-ref', baseline['branch'], baseline['commit'])
            self.assertEqual(reconcile(local_git, journal, selection, index)['reason'], 'documentation_history')
            git(root, 'update-ref', baseline['branch'], current_commit)
            git(root, 'rm', '-f', '--', SOURCE)
            git(root, 'commit', '-qm', 'Remove selected source from fixture')
            self.assertEqual(reconcile(local_git, journal, selection, index)['reason'], 'documentation_source_missing')
            self.assertEqual(journal.read()['latest_discovery']['reference'], current['discovery'])

    def test_initial_wrong_ref_and_mid_observation_movement_create_no_discovery(self):
        with committed_fixture() as (_, _, local_git, journal, kwargs, index, _, _):
            selection = kwargs['selection']
            real = local_git.head
            baseline = real()
            with patch.object(local_git, 'head', side_effect=[baseline, {**baseline, 'tree': 'a' * 40}]):
                self.assertEqual(reconcile(local_git, journal, selection, index)['reason'],
                                 'documentation_head_changed')
            altered = {**selection, 'initial_snapshot': {**baseline, 'tree': 'f' * 40}}
            # The manifest commit still matches the edited selection, but the Git proof cannot.
            other_index = build_index(**{**kwargs, 'selection': altered})
            self.assertEqual(reconcile(local_git, journal, altered, other_index)['reason'], 'documentation_snapshot')
            self.assertEqual(journal.read()['revision'], 0)

    def test_admission_rejects_mixed_member_and_new_incompatible_owner_selection(self):
        with committed_fixture() as (root, _, local_git, journal, kwargs, index, _, _):
            different = deepcopy(kwargs)
            doc = provenance.read_manifest(different['manifests']['guide'])
            doc['build']['snapshot'] = 'f' * 40
            raw = provenance.canonical_bytes(doc)
            different['manifests']['guide'] = raw
            different['selection']['manifest_sha256s']['guide'] = content(raw)
            with self.assertRaisesRegex((RecordError, PolicyError), 'admitted recipe|snapshot'):
                build_index(**different)
            damaged = deepcopy(kwargs)
            damaged['manifests']['guide'] = provenance.canonical_bytes({**doc, 'build': 7})
            damaged['selection']['manifest_sha256s']['guide'] = content(damaged['manifests']['guide'])
            with self.assertRaises((RecordError, PolicyError)):
                build_index(**damaged)
            generated = html_build.manifest_path('guide', candidate=True)
            different = deepcopy(kwargs)
            different['admitted_bytes'][generated] += b'\n'
            with self.assertRaises(PolicyError):
                build_index(**different)
            different = deepcopy(kwargs)
            tool = 'tools/documentation/html_build.py'
            different['admitted_bytes'][tool] += b'\n'
            with self.assertRaisesRegex(PolicyError, 'exact pin'):
                build_index(**different)
            wrong_origin = deepcopy(kwargs)
            wrong_origin['selection']['origins'][SOURCE] = {'kind': 'pinned'}
            with self.assertRaisesRegex(PolicyError, 'committed origin'):
                build_index(**wrong_origin)
            reconcile(local_git, journal, kwargs['selection'], index)
            other = {**kwargs['selection'], 'owner_selection_sha256': content(b'new protected owner')}
            other_index = build_index(**{**kwargs, 'selection': other})
            self.assertEqual(reconcile(local_git, journal, other, other_index)['reason'],
                             'documentation_selection_changed')
            self.assertEqual(journal.read()['revision'], 1)
            advance(root, tool, b'Unauthorized bytes at the pinned-only tool path.\n')
            self.assertEqual(reconcile(local_git, journal, kwargs['selection'], index)['reason'],
                             'documentation_origin_changed')
            self.assertEqual(journal.read()['revision'], 1)


if __name__ == '__main__':
    unittest.main()
