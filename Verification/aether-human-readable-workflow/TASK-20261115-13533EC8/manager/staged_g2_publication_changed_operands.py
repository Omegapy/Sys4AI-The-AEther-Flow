"""Two isolated publication controls staged for the later TASK-025 scope."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import sys
from unittest.mock import patch

import test_edition_publication as publication_tests


class CurrentSourceRelease(publication_tests.IsolatedRelease):
    def new_member(self, work, alias, *, ordinal, count):
        prior = self.prior_docs[ordinal - 1]
        composition = self.read(prior['composition'])
        self.current_only_source = self.file(
            self.p.ed.PILOT_ROOT + '/selected-current-include.typ', b'= Current fixture input\n')
        next_composition = self.unique({**composition, 'includes': [self.current_only_source]})
        self.prior_docs[ordinal - 1] = {**prior, 'fragments': [self.current_only_source],
                                       'composition': next_composition}
        try:
            super().new_member(work, alias, ordinal=ordinal, count=count)
        finally:
            self.prior_docs[ordinal - 1] = prior


class ChangedSealedOperands(publication_tests.EditionPublication):
    def current_images(self, stopped):
        fixture = self.f
        journal = Path(stopped['journal']['path'])
        tracked = [journal, journal.parent / 'head.json', Path(fixture.request['path']),
                   Path(stopped['previous']['path']), Path(fixture.alias_rows[0]['path']),
                   Path(fixture.part_rows[0]['destination'])]
        return {str(path): (publication_tests.sources.sha(self.root / path),
                            (self.root / path).stat().st_mode & 0o777) for path in tracked}

    def assert_boundary_preserved(self, stopped, preserved):
        self.assertEqual(self.current_images(stopped), preserved)
        self.assertFalse((self.root / self.pub.PILOT).exists())
        self.assertFalse((self.root / self.f.part_rows[1]['destination']).exists())
        self.assert_retained(stopped)

    def test_exact_request_refuses_changed_selected_composition_source(self):
        self.f = CurrentSourceRelease.__new__(CurrentSourceRelease)
        fixture = self.init(self.pub.PILOT)
        stopped = self.stop('part_installed')
        self.assertEqual(stopped['status'], 'publication_pending')
        before = self.current_images(stopped)
        selected = fixture.current_only_source
        source = self.root / selected['path']
        self.assertNotIn(selected, fixture.prior_docs[0]['fragments'])
        self.assertIn(selected, fixture.read(fixture.documents[0]['composition'])['includes'])
        original = source.read_bytes()
        source.write_bytes(original + b'Changed selected fixture bytes.\n')
        self.assertNotEqual(publication_tests.sources.sha(source), selected['sha256'])
        code, refusal = self.run_cli()
        self.assertEqual((code, refusal['status'], refusal['code']),
                         (78, 'blocked', 'changed_reference:' + selected['path']))
        self.assert_boundary_preserved(stopped, before)
        source.write_bytes(original)
        self.assertEqual(publication_tests.sources.sha(source), selected['sha256'])
        publication_tests.retain('sealed-publication-changed-source', {
            'request': fixture.request, 'selected_operand': selected, 'initial_boundary': stopped,
            'refusal': refusal, 'unchanged_paths': list(before),
        })

    def test_exact_request_refuses_other_admitted_fixture_identity(self):
        fixture = self.init(self.pub.PILOT)
        stopped = self.stop('part_installed')
        self.assertEqual(stopped['status'], 'publication_pending')
        before = self.current_images(stopped)
        alternate = fixture.promoter_binding
        self.assertNotEqual(alternate, fixture.binding)
        self.assertEqual(fixture.promoter['state'], 'active')
        command = ['build.py', 'publish', fixture.exact_manifest['path'],
                   '--binding-json', json.dumps(alternate), '--publication-request', fixture.request['path']]
        output = StringIO()
        # Model one otherwise eligible caller for this input gate. No live
        # competing authority is granted or simulated as a successful release.
        scoped_writes = [fixture.promoter_scope, self.pub.PILOT]
        with (patch.dict(fixture.promoter['fit'], {'writes': scoped_writes}),
              patch.object(sys, 'argv', command), redirect_stdout(output)):
            code = publication_tests.cli.main()
        refusal = json.loads(output.getvalue())
        self.assertEqual((code, refusal['status'], refusal['code']),
                         (78, 'blocked', 'publication_request_binding'))
        self.assert_boundary_preserved(stopped, before)
        publication_tests.retain('sealed-publication-changed-owner', {
            'request': fixture.request, 'original_binding': fixture.binding, 'alternate_binding': alternate,
            'initial_boundary': stopped, 'refusal': refusal, 'unchanged_paths': list(before),
        })
