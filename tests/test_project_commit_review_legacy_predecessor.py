"""Verify raw-only native predecessor receipts across ordinary review file versions."""
import json
import unittest

import test_project_commit as fixture
from project_commit_git import digest, encode
from test_project_commit_review_correction import decision_id, memory_result, subject, withdraw


class LegacyPredecessorTests(unittest.TestCase):
    def test_noncanonical_predecessor_with_only_a_native_file_digest(self):
        case = fixture.CommitTests()
        case.setUp()
        self.addCleanup(case.doCleanups)
        source = case.direct_commit("sample.md", "A source for the historical note.\n")
        case.begin()
        reserved, actor = case.start_review(source)
        state = case.root / ".git/sys4ai-project-commit/state.json"
        reservation = state.read_bytes()
        subject_row = subject("earlier", "sample.md", source, digest((case.root / "sample.md").read_bytes()))
        old = {"actor": actor, "source": source, "packet_sha256": reserved["packet_sha256"], "subjects": [subject_row]}
        old_raw = b"\n" + json.dumps(old, separators=(",", ":"), sort_keys=False).encode() + b"\r\n"
        original = case.write("original.json", old_raw)
        canonical = decision_id(old)
        self.assertNotEqual(canonical, digest(old_raw))
        def completion(name, data):
            return case.json_file(name, {"tool": "collaboration.list_agents", "result": {"agents": [
                {"agent_name": actor, "agent_status": {"completed": "Fixture file " + digest(data)}}]}})
        def record(file, receipt, *extra):
            return case.call("record-review", source, "--token", reserved["token"], "--decision", str(file),
                             "--receipt", receipt, *extra)
        first = record(original, completion("first.json", old_raw))
        self.assertEqual(first["decision_sha256"], canonical)
        fresh = json.loads(state.read_bytes())
        initial = fresh["reviews"][source]
        self.assertEqual(initial["decision_file_sha256"], digest(old_raw))
        old_native = initial["native_completion"]
        self.assertNotIn(canonical, old_native["agent_status"]["completed"])
        snapshot = case.write("example-memory.json", encode(memory_result(subject_row["memory"], historical=True)))
        case.write(".agents/skills/memory/scripts/memory.py",
                   "import pathlib, sys\nassert sys.argv[3:] == ['read', 'MEMORY/earlier.md']\n"
                   + "print(pathlib.Path(" + repr(str(snapshot)) + ").read_text())\n")
        new_raw = encode(withdraw(old))
        new = case.write("new.json", new_raw)
        done = completion("new-native.json", new_raw)
        selection = ("--supersedes", canonical)
        exact_file = ("--previous-decision", str(original))
        reformatted = case.write("same-content.json", encode(old))
        other = case.write("other-content.json", encode({**old, "source": "0" * 40}))
        def refused(*extra):
            before = state.read_bytes()
            self.assertEqual(record(new, done, *extra)["code"], "correction_predecessor")
            self.assertEqual(state.read_bytes(), before)

        refused(*selection, "--previous-decision", str(reformatted))
        self.assertEqual(record(new, done, *selection)["status"], "review_recorded")

        # The older ordinary schema retained the native completion and just the canonical decision digest.
        del initial["decision_file_sha256"]
        state.write_bytes(encode(fresh))
        refused(*selection)
        refused(*exact_file)
        refused("--supersedes", digest(old_raw), *exact_file)
        refused(*selection, "--previous-decision", str(other))
        refused(*selection, "--previous-decision", str(reformatted))
        successor = record(new, done, *selection, *exact_file)
        self.assertEqual(successor["status"], "review_recorded")
        recorded = state.read_bytes()
        [archived] = json.loads(recorded)["reviews"][source]["decision_revisions"]
        self.assertEqual(archived["decision"], old)
        self.assertEqual(archived["decision_sha256"], canonical)
        self.assertEqual(archived["decision_file_sha256"], digest(old_raw))
        self.assertEqual(archived["native_completion"], old_native)
        for extra in (exact_file, ()):
            self.assertEqual(record(new, done, *selection, *extra), successor)
            self.assertEqual(state.read_bytes(), recorded)
        refused(*selection, "--previous-decision", str(reformatted))
        refused(*selection, "--previous-decision", str(other))
        refused("--supersedes", digest(old_raw), *exact_file)

        # An older row whose native completion cites the canonical digest is already bound.
        state.write_bytes(reservation)
        self.assertEqual(record(reformatted, completion("original-canonical.json", encode(old)))["decision_sha256"], canonical)
        canonical_state = json.loads(state.read_bytes())
        del canonical_state["reviews"][source]["decision_file_sha256"]
        state.write_bytes(encode(canonical_state))
        self.assertEqual(record(new, done, *selection)["status"], "review_recorded")


if __name__ == "__main__":
    unittest.main()
