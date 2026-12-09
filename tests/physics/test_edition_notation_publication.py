"""Focused recovery and retained-read checks for the notation correction."""

from dataclasses import replace
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools/physics'))

import edition_notation_publication as notation
from source_records import RecordError


class NotationPublicationTests(unittest.TestCase):
    def setUp(self):
        self.steps = tuple(notation._install({'path': path, 'sha256': '1' * 64}, b'')
                           for path in ('new-source.typ', 'new-edition.json', notation.FAMILY))

    def test_recovery_accepts_the_exact_installed_prefix(self):
        seen = [self.steps[0].post, self.steps[1].pre, self.steps[2].pre]
        self.assertEqual(notation._progress(self.steps, seen), 1)

    def test_recovery_rejects_a_third_image_and_a_nonsequential_install(self):
        seen = [self.steps[0].pre, self.steps[1].pre, self.steps[2].post]
        with self.assertRaisesRegex(RecordError, 'notation_nonsequential_progress'):
            notation._progress(self.steps, seen)
        seen[2] = {**self.steps[2].post, 'sha256': '2' * 64}
        with self.assertRaisesRegex(RecordError, 'notation_target_changed'):
            notation._progress(self.steps, seen)

    def test_completed_read_recovers_approval_after_a_compatible_reader_change(self):
        implementation = tuple({'path': path, 'sha256': '3' * 64}
                               for path in notation.IMPLEMENTATION_PATHS)
        plan = notation.Plan(None, {}, {}, self.steps, (), implementation)
        changed = replace(plan, implementations=tuple({**ref, 'sha256': '4' * 64}
                                                       for ref in implementation))
        self.assertNotEqual(plan.approval(), changed.approval())
        journal = notation._checkpoint(plan, {}, len(self.steps))
        with patch.object(notation.ed, '_open_record', return_value=(journal, {})):
            reopened = notation._released_plan(changed)
        self.assertEqual(reopened.approval(), plan.approval())


if __name__ == '__main__':
    unittest.main()
