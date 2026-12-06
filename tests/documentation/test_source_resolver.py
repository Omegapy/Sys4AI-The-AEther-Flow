"""Focused exact-commit fixtures for the scientific HTML source resolver."""
from copy import deepcopy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/documentation"))
import source_resolver as resolver


BASE_COMMIT = 'dc3f82b813bdd4b8d03f5eb1211de76787d93c0d'
CASES = {
    'shared-shear-cone': (
        (
            ('research_manifest', 'research-manifest.json',
             'e6bc99104c9fd5b0e067905d1a6a57dd34e263386963032345860a1c37e65a36'),
            ('results', 'results.json',
             '60d36ee1c1f57b28448a88da91dec0272c2937713cf9e1603a7e72d09c33093b'),
            ('composition', 'composition.json',
             'ef4500f1e12a7640e09f7c6f21c41eca8f7ff9f616b091751cf9ad71150b9cb7'),
            ('correspondence', 'correspondence.json',
             '44d71032f2fc694fa91a9b5988445c14040a504fb9ccf598a839acd037d169b3'),
            ('delivery_projection', 'delivery.json',
             'ea0e0f4201e3c893f73e52da274037b3ca99ad89a14d381b3800005b8780ef6a'),
            ('source', 'note.typ',
             'e54c5abf715ffdc7550d664082e539ccf179b71703896931340ccde409fe782d'),
            ('pdf', 'note.pdf',
             'dc4f5dbf70647910180b24ce3eb9d18658a096c0701a708321abe65131a38a2d'),
            ('source', 'scientific-finding.md',
             'db167bb6fcbed476bd5ae8599a5ba803447dae353c343c67e8aaf5176ed64de0'),
            ('source', 'verification.md',
             '25dac876bad2ec161a66b36f17d5cbe461e1793a503b912aab2d3b0d78c284de'),
        ),
        (
            ('owner_admission',
             'Verification/aether-lean-typst-migration/TASK-20261125-983700C7/work/build/final/research-owner-admission.json',
             '24d7765c5d1ca59cf1a959c37a0b4d71363b67f7095e353c3bcabb99faaef968'),
            ('artifact_manifest',
             'Verification/aether-lean-typst-migration/TASK-20261125-983700C7/work/build/final/artifact-manifest.json',
             '728ac4b32930370f1d94bfe08eaddd1a250f61558595365e03bb69417ab032bc'),
            ('delivery_record',
             'Verification/aether-lean-typst-migration/TASK-20261125-983700C7/work/build/final/native-draft/editions/200375269e404cbe98deacadc3571259/accepted.json',
             '6cd2288cfe91baae7ccbf7a35c53ac3bdaa69578a22071735deb20749553693f'),
            ('pdf',
             'Verification/aether-lean-typst-migration/TASK-20261125-983700C7/work/build/final/native-draft/attempts/9e886f8af0434179bf4a50a215f6477d/documents/shared-shear-cone/document.pdf',
             'dc4f5dbf70647910180b24ce3eb9d18658a096c0701a708321abe65131a38a2d'),
        ),
    ),
    'affine-clock-display-detuning': (
        (
            ('research_manifest', 'research-manifest.json',
             '0b6dba437e4b8b72ab34f476f157683f489d96ede562e2697afd7a1d78692010'),
            ('results', 'results.json',
             '99564376568fc03053efddae030e67256da719f7c845c344b8d206447150067f'),
            ('composition', 'composition.json',
             '29420934026fb6b17614fb0e1009136d3c5cb1f33de0b4fdd68e913c1fd88359'),
            ('correspondence', 'correspondence.json',
             '0603917770392f6dc3a5c626c800e50ed3456136ae19d470a7477bae9e7c92ac'),
            ('delivery_projection', 'delivery.json',
             '14e912bd4bc9d48998c59c0c4301b933e19131cc550df209f95e1d16ffa4560e'),
            ('source', 'note.typ',
             'bfcd3ac035f5328b4fcd3b436784f504b36b7e77649cb7bcbaed4a543685f40d'),
            ('pdf', 'note.pdf',
             'ef59fea3394dd9373a821d03547cf64492d80a6e8aa2ba931284538bde9c5420'),
            ('claim_map', 'claim-map.json',
             '2151f6c7bee0f6c5f59f3b4f947597dd3ee39a70442a06ff2093539961d4a678'),
            ('scientific_acceptance', 'evidence/scientific-acceptance.json',
             '0a4086aa2d697db5f2fac821117f6bbe4e8679a44748b875cc89ac7d3d6e8789'),
            ('formal_projection', 'evidence/formal-producer.json',
             '5f47a81680932ebba9e13859f4de3c246f8ee013e048b2ef62ad654c8b1089db'),
        ),
        (
            ('owner_admission',
             'Verification/aether-lean-typst-migration/TASK-20261130-377A440B/work/implement/formal-admission-f8f79deb054392882fa2e63ce28b2869d4806a23ebc88f7a129acd5228da961a.json',
             'f8f79deb054392882fa2e63ce28b2869d4806a23ebc88f7a129acd5228da961a'),
            ('artifact_manifest',
             'Verification/aether-lean-typst-migration/TASK-20261130-377A440B/work/implement/edition-2-final/artifact-manifest.json',
             '004e87822194d0169cf251d932aedfc5881f303a6e7161008f98d17f2c5c4948'),
            ('delivery_record',
             'Verification/aether-lean-typst-migration/TASK-20261130-377A440B/work/implement/edition-2-final/delivery/editions/6b8e638b62cb4d0fb12bc06cbd00625e/accepted.json',
             'c5344c1047e628ad6ce7c1a08be3217bd6a353a368b536481233c93c88d87f7c'),
            ('pdf',
             'Verification/aether-lean-typst-migration/TASK-20261130-377A440B/work/implement/edition-2-final/delivery/attempts/14262e3a4d4c4dd9ba8362dfeb45bc55/documents/affine-clock-display-detuning/document.pdf',
             'ef59fea3394dd9373a821d03547cf64492d80a6e8aa2ba931284538bde9c5420'),
            ('formal_check',
             'Verification/aether-lean-typst-migration/TASK-20261130-377A440B/work/kernel/native-detuned-clock-integrated-v1/formal-check.json',
             'b784e22a50f8ddba319e6ada1abe1b72398b3321668ef916eeb46ea27d3f4924'),
        ),
    ),
}


def request(case, commit=BASE_COMMIT):
    nearby, retained = CASES[case]
    prefix = f"Research/Problems/{case}/"
    refs = [(kind, prefix + path, digest) for kind, path, digest in nearby] + list(retained)
    return {"schema_version": 1, "document_id": case, "snapshot": commit, "refs": [
        {"kind": kind, "path": path, "sha256": digest} for kind, path, digest in refs
    ]}


def git(repo, *args):
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_NO_LAZY_FETCH="1")
    command = ["git", "--no-replace-objects", "-c", "protocol.allow=never",
               "-c", "init.templateDir=", "-C", str(repo), *args]
    return subprocess.run(command, cwd=repo, env=env, capture_output=True, check=True, timeout=6).stdout


def by_ref(packet, ref):
    return next(row for row in packet["evidence"]
                if (row["path"], row["sha256"]) == (ref["path"], ref["sha256"]))


def typed_ref(packet_request, kind):
    return next(ref for ref in packet_request["refs"] if ref["kind"] == kind)


class CommittedCases(unittest.TestCase):
    def test_shared_shear_keeps_domain_same_field_and_exact_owner_evidence(self):
        spec = request("shared-shear-cone")
        packet = resolver.resolve(ROOT, spec)
        self.assertEqual(packet["status"], "resolved_with_dispositions")
        self.assertEqual(packet["edition"]["channel"], "research_draft")
        delivery = packet["edition"]["delivery"]
        self.assertEqual(delivery["recorded_status"], "accepted_local_research_draft")
        description = delivery["projection"]["scope"]
        self.assertIn("proved common near-identity open set", description)
        self.assertIn("preparations of one field", description)
        owner = by_ref(packet, typed_ref(spec, "owner_admission"))
        self.assertEqual((owner["state"], owner["bytes"]), ("historical", 821465))
        self.assertEqual(owner["observed_sha256"], owner["sha256"])
        results = {row["recorded"]["result_id"]: row for row in packet["research"]["results"]}
        shear = results["shared-shear-two-transverse-preparations"]["recorded"]
        self.assertTrue(shear["assumptions"])
        self.assertTrue(shear["outcome"]["conditions"])
        self.assertEqual(shear["statuses"]["formal"]["proof"]["state"], "not_run")
        self.assertTrue(packet["research"]["question"]["source_assumptions"])
        self.assertTrue(packet["research"]["correspondence"][0]["recorded"]["claims"])

    def test_affine_clock_keeps_delivery_science_and_finite_formal_projection_distinct(self):
        spec = request("affine-clock-display-detuning")
        packet = resolver.resolve(ROOT, spec)
        self.assertEqual(packet["edition"]["channel"], "research_draft")
        delivery = packet["edition"]["delivery"]
        self.assertEqual(delivery["recorded_status"], "accepted_local_research_draft")
        self.assertEqual(delivery["historical_record_state"], "unavailable")
        self.assertIn("Conditional construction and counterexample", delivery["projection"]["scope"])
        scientific = delivery["scientific_acceptance_projection"]
        self.assertIn("(128,128)", scientific["claim"])
        self.assertIn("(125,131)", scientific["claim"])
        self.assertEqual(scientific["reference"]["sha256"], scientific["original"]["sha256"])
        formal = delivery["formal_projection"]
        self.assertEqual(formal["recorded_status"], "verified_finite_formal_result")
        self.assertEqual(formal["result_id"], "finite-modal-algebra")
        self.assertIn("Five pointwise equalities", formal["formal_scope"])
        self.assertIn("complete finite-time crossing counts have separate evidence", formal["formal_scope"])
        self.assertEqual(by_ref(packet, formal["reference"])["state"], "historical")
        claim_map = packet["research"]["claim_map"]["recorded"]
        self.assertIn("full-box-count", [row["claim_id"] for row in claim_map["claims"]])
        for kind, path, digest in CASES[spec["document_id"]][1]:
            row = by_ref(packet, {"path": path, "sha256": digest})
            self.assertEqual((row["state"], row["reason"]), ("unavailable", "absent_from_commit"))


    def test_missing_projection_does_not_bind_the_selected_claim_map(self):
        spec = request("affine-clock-display-detuning")
        receipt = typed_ref(spec, "delivery_projection")
        receipt["sha256"] = "0" * 64
        packet = resolver.resolve(ROOT, spec)
        self.assertEqual(by_ref(packet, receipt)["state"], "stale")
        self.assertIsNone(packet["edition"]["delivery"]["recorded_status"])
        claim_map = packet["research"]["claim_map"]
        self.assertEqual(claim_map["state"], "unverified")
        self.assertNotIn("recorded", claim_map)

    def test_stale_result_register_holds_the_formal_projection(self):
        spec = request("affine-clock-display-detuning")
        register = typed_ref(spec, "results")
        register["sha256"] = "0" * 64
        packet = resolver.resolve(ROOT, spec)
        self.assertEqual(packet["status"], "pending")
        self.assertEqual(packet["research"]["results"], [])
        formal = packet["edition"]["delivery"]["formal_projection"]
        self.assertEqual((formal["state"], formal["reason"]),
                         ("unverified", "result_register_unavailable"))


class ReadOnlyObjectStore(unittest.TestCase):
    def test_relocation_dirty_working_tree_and_changed_acceptance(self):
        case = request("shared-shear-cone")
        # The selected files form a small fixture. The original project's Git
        # configuration and checkout are never copied into it.
        with tempfile.TemporaryDirectory(prefix="resolver-") as temporary:
            phase = Path(temporary) / "old"
            phase.mkdir()
            git(phase, "init", "-q")
            for ref in case["refs"]:
                leaf = phase / ref["path"]
                leaf.parent.mkdir(parents=True, exist_ok=True)
                leaf.write_bytes(git(ROOT, "show", BASE_COMMIT + ":" + ref["path"]))
            git(phase, "add", "--", ".")
            self._commit(phase, "Pinned source fixture")
            case["snapshot"] = git(phase, "rev-parse", "HEAD").decode().strip()
            expected = resolver.resolve(phase, case)
            relocated = Path(temporary) / "relocated path"
            phase.rename(relocated)
            self.assertEqual(resolver.resolve(relocated, case), expected)

            source = relocated / typed_ref(case, "source")["path"]
            source.write_bytes(b"Uncommitted source bytes are outside the snapshot.\n")
            self.assertEqual(resolver.resolve(relocated, case), expected)

            acceptance = typed_ref(case, "delivery_record")
            (relocated / acceptance["path"]).write_bytes(b"Changed committed receipt.\n")
            git(relocated, "add", "--", acceptance["path"])
            self._commit(relocated, "Replace only the selected acceptance leaf")
            changed = {**case, "snapshot": git(relocated, "rev-parse", "HEAD").decode().strip()}
            changed_packet = resolver.resolve(relocated, changed)
            self.assertEqual(by_ref(changed_packet, acceptance)["state"], "stale")
            self.assertEqual(changed_packet["edition"]["delivery"]["historical_record_state"], "stale")

            source.unlink()
            git(relocated, "add", "--", source.relative_to(relocated).as_posix())
            self._commit(relocated, "Remove the selected document source")
            missing = {**case, "snapshot": git(relocated, "rev-parse", "HEAD").decode().strip()}
            accepted_head = git(relocated, "rev-parse", "HEAD")
            accepted_index = (relocated / ".git/index").read_bytes()
            commands = []
            run = subprocess.run

            def only_reads(command, **kwargs):
                self.assertEqual(command[0], "git")
                self.assertIn(command[command.index("-C") + 2], {"rev-parse", "ls-tree", "cat-file"})
                commands.append(command)
                return run(command, **kwargs)

            with patch.object(resolver.subprocess, "run", side_effect=only_reads):
                pending = resolver.resolve(relocated, missing)
            self.assertTrue(commands)
            self.assertEqual(pending["status"], "pending")
            self.assertEqual(by_ref(pending, typed_ref(missing, "source"))["state"], "unavailable")
            self.assertEqual(git(relocated, "rev-parse", "HEAD"), accepted_head)
            self.assertEqual((relocated / ".git/index").read_bytes(), accepted_index)
            self.assertFalse(source.exists())

    @staticmethod
    def _commit(repo, message):
        git(repo, "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null",
            "-c", "user.name=Resolver fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "-qm", message)

    def test_explicit_selection_rejects_invalid_identity_and_confined_ref_paths(self):
        case = request("shared-shear-cone")
        for snapshot in ("HEAD", BASE_COMMIT[:12], typed_ref(case, "research_manifest")["sha256"]):
            with self.subTest(snapshot=snapshot), self.assertRaises(resolver.RecordError):
                resolver.resolve(ROOT, {**case, "snapshot": snapshot})
        for path in ("../note.typ", "/note.typ", "Research//note.typ", "Research/./note.typ"):
            selected = deepcopy(case)
            selected["refs"][0]["path"] = path
            with self.subTest(path=path), self.assertRaises(resolver.RecordError):
                resolver.resolve(ROOT, selected)

    def test_cli_keeps_stale_manifest_pending(self):
        case = request("shared-shear-cone")
        manifest = typed_ref(case, "research_manifest")
        manifest["sha256"] = "0" * 64
        output = subprocess.run(
            [sys.executable, "-IB", str(ROOT / "tools/documentation/source_resolver.py"),
             "--repo", str(ROOT)],
            input=json.dumps(case), text=True, capture_output=True, check=True, timeout=8,
        )
        packet = json.loads(output.stdout)
        self.assertEqual(packet["status"], "pending")
        self.assertIsNone(packet["research"])
        self.assertEqual(by_ref(packet, manifest)["state"], "stale")


if __name__ == "__main__":
    unittest.main()
