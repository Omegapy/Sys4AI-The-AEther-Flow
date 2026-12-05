"""Inspect the exact assessment packet, canonical state and registered local publication."""

from pathlib import Path
import hashlib
import json
import subprocess
import sys


root = Path.cwd()
packet_path = Path("Evidence/GOAL-GR-RECOVERY-20261203/cycle-02/completion/assessment-packet-r24.json")
sha = lambda data: hashlib.sha256(data).hexdigest()
raw_packet = packet_path.read_bytes()
assert sha(raw_packet) == "2725d626fb58bb1a56b973a8f0cd4a4579eb776d9fdd976fc47e7feb2d6191ca"
packet = json.loads(raw_packet)
checked = set()


def raw(ref):
    data = (root / ref["path"]).read_bytes()
    assert sha(data) == ref["sha256"], ref["path"]
    checked.add(ref["path"])
    return data


def read(ref):
    return json.loads(raw(ref))


for ref in packet.values():
    if isinstance(ref, dict) and "path" in ref:
        raw(ref)
for ref in packet["role_files"].values():
    raw(ref)
plan = read(packet["current_plan"])
original = read(packet["original_plan"])
assert raw(packet["retained_plan"]) == raw(packet["current_plan"])
assert plan["plan_id"] == original["plan_id"] == packet["plan_id"]
assert (original["revision"],plan["revision"],plan["status"]) == (3,24,"in_progress")
assert original["scope"] == plan["scope"] and plan["validation"]["findings"] == []
from importlib.util import spec_from_file_location, module_from_spec


def module(name, path):
    spec = spec_from_file_location(name, root / path)
    mod = module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


owner = module("independent_assessor_plan_state",".agents/skills/to-implementation-plan/scripts/plan_state.py")
assert owner.completion_findings(plan) == []
task_owner = module("independent_assessor_task_state",".agents/skills/agent-task/scripts/task_state.py")
task_path = root / packet["terminal_task"]["path"]
task,faults,_ = task_owner.validate_task_folder(task_path.parent)
assert not faults and task == read(packet["terminal_task"])
terminal = read(packet["terminal_manager"])
orchestration = task["orchestration"]
assert task["task_id"] == packet["task_id"] and task["status"] == terminal["status"] == "completed"
assert orchestration["stage"] == terminal["orchestration"] == "finished"
assert terminal["task"] == packet["terminal_task"] and terminal["terminal_response"] == packet["terminal_response"]
assert terminal["criteria_verified"] == 5 and terminal["task_revision"] == task["revision"] == 135
assert task["definition_of_done"] == [r["criterion"] for r in orchestration["verifications"][-1]["criteria"]]
assert orchestration["verifications"][-1]["outcome"] == "delivered"
account = read(packet["obligations_and_checks"])
for before,after in zip(original["requirements"],plan["requirements"]):
    for key in ("requirement_id","title","intent","acceptance_criteria","dependencies","source_ids"):
        assert before[key] == after[key]
    assert after["status"] == "satisfied" and after["evidence"]
for before,after in zip(original["tasks"],plan["tasks"]):
    for key in ("task_id","title","action","verification_steps","requirement_ids","acceptance_criteria","dependencies"):
        assert before[key] == after[key]
    assert after["status"] == "completed" and after["evidence"]
for row in account["requirements"]:
    for result in row["results"]:
        for loc in result["locations"]:
            lines = raw(loc["source"]).splitlines(keepends=True)
            assert sha(b"".join(lines[loc["start_line"]-1:loc["end_line"]])) == loc["span_sha256"]

accepted = read(packet["science"])
synthesis = read(packet["science_reviews"])
assert accepted["senior_result"] == packet["science_reviews"]
science_id = accepted["scientific_acceptance"]["id"]
assert accepted["scientific_acceptance"]["inspection"] in orchestration["acceptances"][science_id]["inspection"]
authors = set()
reviewers = set()
for approach,candidate in synthesis["current_candidates"].items():
    original_candidate = read(candidate["manifest"])
    review = synthesis["current_passed_reviews"][approach]
    reviewed = read(review["manifest"])
    assert reviewed["candidate_id"] == candidate["candidate_id"]
    assert reviewed["outcome"] == review["outcome"] == "passed" and not reviewed["mandatory_defects"]
    authors.add(original_candidate["actor"])
    reviewers.add(review["native_referee"])
    raw(review["editable_source"])
    raw(review["pdf"])
assert len(authors) == len(reviewers) == 2 and authors.isdisjoint(reviewers)
assert synthesis["native_id"] not in authors | reviewers and len(synthesis["original_objections_and_target_dispositions"]) == 4
for item in synthesis["original_objections_and_target_dispositions"]:
    assert orchestration["reviews"][item["review_id"]]["outcome"] == "rejected" and item["disposition"]
    assert read(item["review"])["outcome"] == "rejected"

article = read(packet["current_article"])
assert article["status"] == "accepted_local_research_draft" and article["validator_status"] == "current"
assert article["scientific_acceptance"] == accepted["scientific_acceptance"]
reader, fidelity = read(packet["reader"]),read(packet["fidelity"])
assert reader["verdict"] == fidelity["verdict"] == "pass" and reader["reviewer"] != fidelity["reviewer"]
assert reader["public_article_pdf"] == fidelity["public_article_pdf"] == article["pdf"]
assert not fidelity["outstanding_material_findings"] and not fidelity["remaining_issues"]
assert article["final_reader"]["affected_recheck"] == packet["reader"]
assert article["final_technical_fidelity"]["report"] == packet["fidelity"]
signed = read(fidelity["typed_correspondence"])
assert article["correspondence"]["sha256"] == fidelity["typed_correspondence"]["sha256"]
assert not signed["findings"] and len(signed["claims"]) == 14
formal = read(packet["formal_scope"])
formal_record = read(formal["formal_record"])
assert formal["formal_record"] in article["formal_records"] and formal["formal_statement"] == "AEtherFlow.Finite.MagneticCompression.numerator_pos"
assert all(formal_record[key]["state"] == "passed" for key in ("target_match","kernel_recheck","axiom_audit"))
for key in ("scientific_domain","nonvacuity"):
    assert read(formal[key])["decision"] == "approved"
assert formal["scientific_reviewer"] != formal["nonvacuity_reviewer"]
assert formal["article_validator"]["status"] == formal["native_validator"]["status"] == "current"
consumer = read(packet["consumer"])
source = packet["source_commit"]
assert consumer["commit"] == terminal["source_commit"] == source
assert consumer["kernel"]["theorems"] == 4 and consumer["kernel"]["modules"] == 3
publication = read(packet["local_publication"])
assert publication["article_delivery"] == packet["current_article"] and publication["source"] == source
graph = publication["graph_and_wiki"]
assert graph["state"] == "verified"
canonical = read(graph["canonical_receipt"])
wiki_manifest = read(graph["retained_manifest"])
pages = {r["id"]:r for r in graph["pages"]}
for page in pages.values():
    assert wiki_manifest["outputs"][page["path"]] == page["sha256"]
    raw(page)
review_record = read(publication["findings_review"])
decision = read(review_record["decision"])
assert decision["actor"] == review_record["reviewer"] and review_record["source"] == source
assert decision["actor"] != read(publication["ordinary_review"])["reviewer"]
assert set(r["result_id"] for r in read(article["results"])["results"]) == set(r["id"] for r in decision["findings"])
seen = set()
for finding in decision["findings"]:
    assert finding["decision"] == "publish" and finding["assumptions"] and finding["limits"]
    for ref in finding["sources"]:
        data = subprocess.check_output(["git","cat-file","blob",source+":"+ref["path"]],cwd=root)
        assert sha(data) == ref["sha256"] and ref["revision"] == source
    for record in finding["records"]:
        seen.add(record["@id"])
        contents = raw(pages[record["@id"]]).decode()
        assert record["definition"] in contents and record["scope_note"] in contents
        assert all(ref["path"] in contents and ref["locator"] in contents and ref["sha256"] in contents for ref in record["sources"])
assert seen == set(pages)
print(json.dumps({"packet":sha(raw_packet),"plan_revisions":[3,24],"plan_owner_completion_findings":[],
                  "task_revision":task["revision"],"terminal_status":task["status"],"terminal_criteria":5,
                  "requirements":len(plan["requirements"]),"work_items":len(plan["tasks"]),
                  "candidate_authors":sorted(authors),"assigned_referees":sorted(reviewers),
                  "retained_rejected_editions":len(synthesis["original_objections_and_target_dispositions"]),
                  "edition":article["edition"],"formal_proof":formal["formal_statement"],
                  "reviewed_findings":len(decision["findings"]),"rendered_wiki_records":len(pages),
                  "canonical_publication_status":canonical["status"],"reviewed_source":source,
                  "distinct_hashed_evidence_paths":len(checked)},indent=2,sort_keys=True))
