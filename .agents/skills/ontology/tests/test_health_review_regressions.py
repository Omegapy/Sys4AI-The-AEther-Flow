"""Independent review regressions using authored fixtures and real observations."""
import hashlib
import json
import os
from pathlib import Path
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
import unittest

from support import PACKAGE, make_project, standards_available
from ontology import health
from ontology_build import compile_project
from ontology_core import OntologyError
from ontology_health import advanced_health


def snapshot(root):
    return {str(p.relative_to(root)): (hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_mtime_ns)
            for p in root.rglob('*') if p.is_file()}


class HealthReviewRegressions(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix='ontology-health-review-')
        self.addCleanup(self.temporary.cleanup)
        self.root = make_project(Path(self.temporary.name) / 'project')

    def cli(self, *arguments):
        return subprocess.run([sys.executable, str(PACKAGE / 'scripts/ontology.py'),
                               '--project-root', str(self.root), *arguments],
                              capture_output=True, text=True, timeout=30,
                              env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})

    def test_manifest_cannot_hide_missing_required_compile_outputs(self):
        for omitted in ('all', 'index'):
            with self.subTest(omitted=omitted):
                self.root = make_project(Path(self.temporary.name) / omitted)
                compile_project(self.root)
                self.assertTrue(health(self.root)['ready'])
                path = self.root / '.sys4ai/ontology/manifests/compile.json'
                manifest = json.loads(path.read_text())
                names = list(manifest['outputs']) if omitted == 'all' else ['.sys4ai/ontology/compiled/index.json']
                for name in names:
                    manifest['outputs'].pop(name)
                    (self.root / name).unlink()
                path.write_text(json.dumps(manifest))
                before = snapshot(self.root)
                result = health(self.root)
                self.assertFalse(result['ready'])
                self.assertEqual(result['generated']['compile']['status'], 'invalid')
                self.assertEqual(self.cli('health').returncode, 1)
                self.assertEqual(before, snapshot(self.root))

    @unittest.skipUnless(standards_available(), 'Selected real backend is unavailable')
    def test_required_inference_rejects_complete_inconsistent_result(self):
        from advanced_support import make_advanced, extension, statement, project_id
        from ontology_advanced import RDF, OWL
        self.root = make_advanced(Path(self.temporary.name) / 'advanced')
        selection = {'scope': 'canonical', 'level': 'operational', 'required': ['inference']}
        self.assertTrue(advanced_health(self.root, **selection)['ready'])
        a, A, B = map(project_id, ('a', 'A', 'B'))
        extension(self.root, axioms=[statement(self.root, 'a1', a, RDF + 'type', A),
            statement(self.root, 'a2', a, RDF + 'type', B),
            statement(self.root, 'd1', A, OWL + 'disjointWith', B)])
        before = snapshot(self.root)
        result = advanced_health(self.root, **selection)
        component = result['assessment']['components']['inference']
        observed = component['observed_operation']
        self.assertTrue(observed['complete'])
        self.assertEqual(observed['status'], 'inconsistent')
        self.assertFalse(observed['trusted'])
        self.assertFalse(component['ready'])
        self.assertFalse(result['ready'])
        self.assertEqual(result['aggregate'], 'degraded')
        self.assertEqual(self.cli('advanced-health', '--scope', 'canonical', '--level', 'operational',
                                  '--require', 'inference').returncode, 1)
        self.assertEqual(before, snapshot(self.root))



if __name__ == '__main__':
    unittest.main()
