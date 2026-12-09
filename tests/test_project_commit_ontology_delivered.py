"""A catch-up review can accept an ontology publication that a later commit already delivered.

Owner fixtures here are synthetic; they claim no actual run.
"""
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_project_commit as fixture  # noqa: E402


@unittest.skipUnless(fixture.OWNERS_AVAILABLE, "Run with the installed project owner packages")
class DeliveredOntologyTests(unittest.TestCase):
    def test_a_publication_delivered_after_the_source_completes_its_review(self):
        case = fixture.CommitTests()
        case.setUp()
        self.addCleanup(case.doCleanups)
        _, ontology = case.load_owners()
        path, module = "docs/knowledge.md", "ONTOLOGY/modules/project/readback.jsonld"
        config_path = case.root / "ontology.yaml"
        config = json.loads(config_path.read_bytes())
        config["source_allowlist"].append(path)
        config["project_files"].append(module)
        ontology.write_json(config_path, config)
        ontology.write_json(case.root / module, {"@context": config["context"]["path"], "@graph": []})
        case.write(path, "# Scope\nDraft wording.\n")
        fixture.git(case.root, "add", "--all")
        fixture.git(case.root, "commit", "-m", "admit the fixture source")
        case.base = fixture.oid(case.root)

        source = case.direct_commit(path, "# Scope\nA local fixture supports a bounded glossary claim.\n")
        evidence = case.file_ref(source, path, "lines:1-2")
        cited = {k: evidence[k] for k in ("path", "sha256", "locator")}

        def publish(records, operation_id, grant_id):
            payload = ontology.proposal(case.root, records, operation_id=operation_id)
            payload["changes"][0].update(path=module, expected_sha256=fixture.digest((case.root / module).read_bytes()))
            grant = dict(ontology.grant(case.root, payload), grant_id=grant_id)
            payload_path, grant_path = f"control_records/{grant_id}-proposal.json", f"control_records/{grant_id}.json"
            ontology.write_json(case.root / payload_path, payload)
            ontology.write_json(case.root / grant_path, grant)
            receipt = case.owner_call("ontology", "publish", payload_path, "--grant-file", grant_path,
                                      "--expected-preview-sha256", grant["preview_sha256"])
            self.assertEqual(receipt["status"], "complete")
            return grant["preview_sha256"]

        def commit(message):
            fixture.git(case.root, "add", "--all")
            fixture.git(case.root, "commit", "-m", message)
            return fixture.oid(case.root)

        # One delivering commit composes the reviewed operation with another one on the same file,
        # so the file there differs from the reviewed receipt's postimage.
        first = ontology.record("readback-record", identity="fixture", sources=[cited])
        preview = publish([first], "ONTOP-commit-fixture-delivered", "ONTGRANT-fixture-delivered")
        other = ontology.record("other-record", identity="fixture", sources=[cited])
        publish([first, other], "ONTOP-commit-fixture-composed", "ONTGRANT-fixture-composed")
        delivered = commit("deliver two operations")
        # A later commit changes the reviewed record itself.
        revised = dict(first, scope_note="A later revision narrows this entry.")
        publish([revised, other], "ONTOP-commit-fixture-later", "ONTGRANT-fixture-later")
        moved = commit("revise the reviewed record")

        case.begin()
        reserved, actor = case.start_review(source)
        subject = {"id": "new-claim", "scope": "Bounded fixture glossary", "paths": [path], "evidence": [evidence],
                   "memory": {"decision": "none", "reason": "The source only updates operational glossary."},
                   "ontology": {"decision": "publish", "reason": "New verified glossary entry.",
                                "question": "What is the approved glossary entry?",
                                "affected_ids": [first["@id"]], "sources": [evidence]},
                   "wiki": {"decision": "none", "reason": "No generator input changed."}}
        self.assertEqual(case.deliver(reserved, actor, subjects=[subject], finish=False)["status"], "review_recorded")

        def advance(kind, **fields):
            action = {"kind": kind, "subject": subject["id"], "operation_id": "ONTOP-commit-fixture-delivered",
                      "preview_sha256": preview, **fields}
            return case.call("advance", source, "--action", case.json_file(kind + "-action.json", action))

        # The later publication moved the module, so the receipt route cannot reuse the delivered preimage.
        self.assertEqual(advance("ontology-receipt")["pending"][0]["code"], "owner_preimage_changed")
        self.assertEqual(advance("ontology-delivered", commit=source)["pending"][0]["code"], "ontology_delivery")
        self.assertEqual(advance("ontology-delivered", commit=moved)["pending"][0]["code"], "ontology_readback")
        receipt = case.root / "control_records/ontology/receipts/ONTOP-commit-fixture-delivered.json"
        sealed = receipt.read_bytes()
        receipt.write_bytes(sealed + b"\n")
        self.assertEqual(advance("ontology-delivered", commit=delivered)["pending"][0]["code"], "ontology_delivery")
        receipt.write_bytes(sealed)

        head = fixture.oid(case.root)
        done = advance("ontology-delivered", commit=delivered)
        self.assertEqual(done["status"], "complete", done)
        self.assertIsNone(done["completion"]["followup"])
        result = done["actions"]["new-claim/ontology"]["result"]
        self.assertEqual((result["delivered_in"], result["lookup_ids"]), (delivered, [first["@id"]]))
        self.assertEqual(fixture.oid(case.root), head)


if __name__ == "__main__":
    unittest.main()
