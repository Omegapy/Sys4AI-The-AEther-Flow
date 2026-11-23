"""Reopen the selected publication package through the fixed physics facade."""
import argparse
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('edition', choices=('staged', 'live'))
    parser.add_argument('check', choices=('focused', 'compatibility'))
    args = parser.parse_args()
    root = Path.cwd()
    worker = Path(__file__).resolve().parent
    selected = worker / 'staged' if args.edition == 'staged' else root
    folder = worker / 'checks' / (args.edition + '-readbacks')
    folder.mkdir(parents=True, exist_ok=True)
    scratch = folder / 'scratch' / args.check
    scratch.mkdir(parents=True, exist_ok=True)
    os.environ['PHYSICS_TEST_WORK'] = str(scratch)
    sys.path[:0] = list(map(str, (selected / 'tests/physics', root / 'tests/physics',
                                 root / 'tools/physics', root / '.agents/skills/collaborate/scripts')))
    if args.check == 'focused':
        os.environ['PHYSICS_EDITION_PUBLICATION_SOURCE'] = str(selected / 'tools/physics/edition_publication.py')
        os.environ['PHYSICS_EDITION_PUBLICATION_READBACKS'] = str(folder)
        names = ['test_edition_publication']
    else:
        names = [
            'test_changed_delivery_adapter.NativeDeliveryGuards.test_historical_and_missing_native_reads_execute_no_tools',
            'test_changed_delivery_adapter.NativeDeliveryGuards.test_exact_pdf_replace_recovery_and_later_edit_rejection',
            'test_changed_delivery_adapter.NativeDeliveryGuards.test_orphan_immutable_checkpoint_resumes_without_overwrite',
            'test_retained_verification.RetainedVerification.test_exact_family_reads_verify_original_lineage',
            'test_retained_verification.RetainedVerification.test_explicit_history_is_independent_of_a_changed_canonical_pdf',
            'test_changed_research_adapter.ChangedResearchAdapter.test_actual_family_and_stale_source',
            'test_edition_continuation_review.EditionContinuationReview.test_published_assembly_binds_original_builder_at_public_facade',
        ]
    suite = unittest.defaultTestLoader.loadTestsFromNames(names)
    temporary = tempfile.TemporaryDirectory

    def confined(*arguments, **keywords):
        keywords['dir'] = scratch
        return temporary(*arguments, **keywords)

    with patch.object(tempfile, 'TemporaryDirectory', confined):
        result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    raise SystemExit(main())
