"""Exercise the staged comparison reuse and fail-closed fallback boundaries."""

from contextlib import ExitStack
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from source_records import RecordError
from task_operations import ROOT


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


candidate = load("staged_formal_comparison", Path(__file__).with_name("formal_check.py"))


class StatementComparison(unittest.TestCase):
    def fixtures(self, *, declaration_kind="theorem"):
        name = "Probe.declaration"
        shared = "Probe.shared"
        source = {"path": "source", "sha256": "1" * 64}
        target_ref = {"path": "target", "sha256": "2" * 64}
        export_ref = {"path": "export", "sha256": "3" * 64}
        type_ref = {"path": "type", "sha256": "4" * 64}
        serializer = {"path": "serializer", "sha256": "5" * 64}
        run_ref = {"path": "run", "sha256": "6" * 64}
        trusted_run_ref = {"path": "trusted", "sha256": "7" * 64}
        exporter = {"path": "exporter", "sha256": "8" * 64}
        environment_ref = {"path": "env", "sha256": "9" * 64}
        profile = {"path": "profile", "sha256": "a" * 64}
        qualification = {"path": "qualification", "sha256": "b" * 64}
        declaration = {"module": "Probe", "declaration": name, "declaration_kind": declaration_kind,
                       "elaborated_type": type_ref, "serializer": serializer}
        target = {"environment_closure": environment_ref, "exporter": exporter,
                  "declarations": [declaration]}
        locator = {"kind": "lean_declaration", "source": source, "module": "Probe",
                   "declaration": name, "declaration_kind": declaration_kind,
                   "target": target_ref, "export": export_ref}
        exported = {"source": source, "module": "Probe", "declaration": name, "declaration_kind": declaration_kind,
                    "target": target_ref, "environment_closure": environment_ref, "exporter": exporter,
                    "serializer": serializer, "run": run_ref, "universe_parameters": [],
                    "elaborated_type": type_ref, "declaration_dependencies": {"path": "deps", "sha256": "c" * 64}}
        actual_header = {"module": "Probe", "missing": [], "owned_declarations": [name, shared]}
        frozen_header = deepcopy(actual_header)
        row = {"kind": declaration_kind, "origin": "Probe", "universe_names": [], "universes": [],
               "type": ["const", "Prop"], "body": ["body"], "dependencies": [], "unsafe": False, "partial": False}
        shared_row = dict(row, kind="definition", body=["shared"])
        actual = self.rows({name: row, shared: shared_row})
        frozen = self.rows({name: dict(row, body=["placeholder"]) if declaration_kind=="theorem" else row, shared: shared_row})
        trusted_compilation = {"path": "compile", "sha256": "d" * 64}
        environment = ({"serializer": serializer, "profile": profile, "qualification": qualification,
                        "additional_imports": [], "trusted_module": trusted_compilation},
                       {"objects": [], "sources": []}, {})
        run = {"profile": profile, "qualification": qualification, "code": exporter,
               "imports": [], "sources": [source], "request": {"module": "Probe"}}
        trusted_run = {"profile": profile, "qualification": qualification, "code": exporter,
                       "compile": trusted_compilation, "objects": [], "sources": []}
        leaves = {"elaborated_type": {"expression": row["type"], "universes": [], "serializer": serializer},
                  "dependencies": {"export_run": run_ref, "declaration": name, "trusted_export": trusted_run_ref}}
        theorem_targets = frozenset([name] if declaration_kind=="theorem" else [])
        return locals()

    def rows(self, rows):
        value = candidate._RowMap()
        value._lines = {name: json.dumps(row).encode() for name,row in rows.items()}
        return value

    def installed_statement(self, fixture, *, compared=True, active_rows=None, active_header=None,
                            frozen_header=None, checked_targets=None, public=False, export_error=None):
        x = fixture
        with ExitStack() as stack:
            stack.enter_context(patch.object(candidate.records, "shape"))
            stack.enter_context(patch.object(candidate.records, "target", return_value=x["target"]))
            stack.enter_context(patch.object(candidate.records, "leaf", return_value=x["exported"]))
            stack.enter_context(patch.object(candidate, "_exact"))
            stack.enter_context(patch.object(candidate, "_leaf", side_effect=lambda _r, kind, _reads: x["leaves"][kind]))
            stack.enter_context(patch.object(candidate, "_environment", return_value=x["environment"]))
            calls = [export_error] if export_error else [
                (x["run"], active_header or deepcopy(x["actual_header"]), active_rows or x["actual"]),
                (x["trusted_run"], frozen_header or deepcopy(x["frozen_header"]), x["frozen"]),
            ]
            raw = stack.enter_context(patch.object(candidate, "_raw_export", side_effect=calls))
            compare = stack.enter_context(patch.object(candidate, "_compare_environment", wraps=candidate._compare_environment))
            self.raw = raw
            self.compare = compare
            if public:
                return candidate.validate_statement(x["locator"])
            pair = (x["actual_header"],x["actual"],x["frozen_header"],x["frozen"],
                    x["theorem_targets"] if checked_targets is None else checked_targets)
            return candidate._statement(x["locator"], environment=x["environment"],
                                        compared_environment=pair if compared else None)

    def test_same_validated_pair_reauthenticates_both_exports(self):
        x = self.fixtures()
        self.installed_statement(x)
        self.assertEqual(self.raw.call_count, 2)
        self.compare.assert_not_called()

    def test_fresh_row_object_even_if_equal_recompares(self):
        x = self.fixtures()
        fresh = self.rows(dict(x["actual"].items()))
        self.installed_statement(x, active_rows=fresh)
        self.assertEqual(self.raw.call_count, 2)
        self.compare.assert_called_once()

    def test_changed_shared_row_cannot_skip(self):
        x = self.fixtures()
        rows = dict(x["actual"].items())
        rows[x["shared"]]["body"] = ["changed"]
        with self.assertRaisesRegex(RecordError, "formal_dependency_semantics_changed"):
            self.installed_statement(x, active_rows=self.rows(rows))
        self.compare.assert_called_once()

    def test_changed_candidate_header_cannot_skip(self):
        x = self.fixtures()
        with self.assertRaisesRegex(RecordError, "formal_candidate_missing_declaration"):
            self.installed_statement(x, active_header=dict(x["actual_header"], missing=["missing"]))
        self.compare.assert_called_once()

    def test_changed_trusted_header_recompares(self):
        x = self.fixtures()
        self.installed_statement(x, frozen_header=dict(x["frozen_header"], missing=["unselected"]))
        self.compare.assert_called_once()

    def test_changed_target_set_recompares(self):
        x = self.fixtures()
        self.installed_statement(x, checked_targets=frozenset())
        self.compare.assert_called_once()

    def test_public_statement_and_definition_compare_separately(self):
        for kind in ("theorem", "definition"):
            with self.subTest(kind=kind):
                x = self.fixtures(declaration_kind=kind)
                returned = self.installed_statement(x, public=True)
                self.assertEqual(returned["proof"], "unverified")
                self.assertEqual(self.raw.call_count, 2)
                self.compare.assert_called_once()

    def test_authentication_failure_cannot_reach_reuse(self):
        x = self.fixtures()
        with self.assertRaisesRegex(RecordError, "changed_reference"):
            self.installed_statement(x, export_error=RecordError("changed_reference"))
        self.raw.assert_called_once()
        self.compare.assert_not_called()

    def test_same_pair_does_not_skip_frozen_type_validation(self):
        x = self.fixtures()
        x["declaration"]["elaborated_type"] = {"path": "another-type", "sha256": "0" * 64}
        with self.assertRaisesRegex(RecordError, "formal_frozen_target_changed"):
            self.installed_statement(x)
        self.assertEqual(self.raw.call_count, 2)
        self.compare.assert_not_called()


if __name__ == "__main__":
    existing = load("installed_focused_formal_tests", ROOT / "tests/physics/test_native_formal_adapter.py")
    existing.formal_check = candidate
    suite = unittest.TestSuite([
        unittest.defaultTestLoader.loadTestsFromTestCase(StatementComparison),
        unittest.defaultTestLoader.loadTestsFromTestCase(existing.CanonicalNameKeys),
        unittest.defaultTestLoader.loadTestsFromTestCase(existing.NativeOwnership),
        existing.TrustedReferenceRecognition("test_actual_reference_schema_is_data"),
    ])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if result.wasSuccessful() else 1)
