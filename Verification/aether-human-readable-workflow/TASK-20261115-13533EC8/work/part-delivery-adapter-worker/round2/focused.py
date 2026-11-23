"""Exercise the installed scoped dispatch fixtures without launching native jobs."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

scratch = Path(__file__).resolve().parent / 'scratch'
os.environ['PHYSICS_TEST_WORK'] = str(scratch)
os.environ['TMPDIR'] = str(scratch)
tempfile.tempdir = str(scratch)
sys.path.insert(0, str(Path.cwd() / 'tests/physics'))
selected = [
    'ChangedEditionParts.test_build_cli_runs_one_selected_part',
    'ChangedEditionParts.test_ordered_explicit_build_and_exact_resume',
    'ChangedEditionParts.test_aggregate_part_budget_and_v3_cross_owner_dispatch',
    'ChangedPdfRange.test_range_profile_and_facade_reject_stale_compatibility',
]
suite = unittest.defaultTestLoader.loadTestsFromNames(['test_changed_delivery_adapter.' + name for name in selected])
with patch.object(subprocess, 'Popen', side_effect=AssertionError('A scoped fixture attempted to launch a process.')):
    result = unittest.TextTestRunner(verbosity=2).run(suite)
raise SystemExit(not result.wasSuccessful() or bool(result.skipped))
