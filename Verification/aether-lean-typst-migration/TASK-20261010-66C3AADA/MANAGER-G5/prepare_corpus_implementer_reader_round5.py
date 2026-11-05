"""Conditional same-implementer preparation; no canonical event or native wake."""
from team import *
import datetime
import tomllib

sid, aid, slot = "CORPUS-INVENTORY", "G5-CORPUS-IMPL", "IMPL"
s = state()
task_before = ref(TASKDIR/'task.json')
o = s["orchestration"]
assert s["status"] == "open" and o["stage"] == "active"
assert o["writer"] == "/root/migration_manager_g5" and o["generation"] == 5
a = o["assignments"][aid]
assert a["state"] == "completed" and a["function"] == "implementer" and a["slot"] == "IMPL"
assert a["native_id"] == "/root/migration_manager_g5/corpus_impl"
sys.path.insert(0, str(ROOT / ".agents/skills/agent-task/scripts"))
import orchestration_state as owner

st = owner.current_subtask(o, sid, s, ROOT, TASKDIR)
bl = st["baseline"]
assert st["round"] == 5 and bl["category"] == "extra-complex"
assert len(bl["criteria"]) == 3
assert {x["slot"] for x in bl["slots"]} == {"A", "B", "RA", "RB", "SEN", "IMPL"}
acceptance_id = "G5-ACCEPTANCE-CORPUS-R5"
syn = owner.acceptance_current(o, acceptance_id, s, ROOT, TASKDIR)
assert syn["synthesis_id"] == "G5-SYNTHESIS-CORPUS-R5"
assert syn["assignment_id"] == "G5-CORPUS-SEN"
assert syn["baseline"] == st["digest"] and syn["round"] == 5
candidate_ids = owner.candidate_set(o, sid, s, ROOT, TASKDIR)
review_ids = owner.review_set(o, sid, candidate_ids, ROOT, TASKDIR)
assert len(candidate_ids) == len(review_ids) == 2


def keep(name, value):
    path = BASE / name
    with path.open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")
    return ref(path)


def completed(value):
    return value == "completed" or isinstance(value, dict) and set(value) == {"completed"}


# These inputs must be produced from fresh actual observations after acceptance.
roster_ref = ref(BASE / "corpus-IMPL-reader-round5-native-roster.json")
roster = json.loads((ROOT / roster_ref["path"]).read_bytes())
assert roster["receipt"]["tool"] == "collaboration.list_agents"
entries = roster["receipt"]["result"]["agents"]
retained = []
for short in ("A", "B", "RA", "RB", "SEN", "IMPL"):
    identity = "G5-CORPUS-" + short
    assignment = o["assignments"][identity]
    assert assignment["state"] == "completed" and assignment["observations"]
    rows = [x for x in entries if x["agent_name"] == assignment["native_id"]]
    assert len(rows) <= 1
    if rows:
        assert completed(rows[0]["agent_status"])
    rr = roster["retained_terminal_observations"][identity]
    assert ref(rr["path"]) == rr
    receipt = json.loads((ROOT / rr["path"]).read_bytes())["receipt"]
    assert receipt["tool"] == "collaboration.list_agents"
    assert receipt == assignment["observations"][-1]["receipt"]
    assert completed(next(x["agent_status"] for x in receipt["result"]["agents"]
                          if x["agent_name"] == assignment["native_id"]))
    retained.append(rr)
assert len({x["agent_name"] for x in entries}) == len(entries)
for actor in ("/root", "/root/migration_manager_g5"):
    matches = [x for x in entries if x["agent_name"] == actor]
    assert len(matches) == 1 and not completed(matches[0]["agent_status"]), actor
active = sum(not completed(x["agent_status"]) for x in entries)
assert roster["total_slots"] == 4 and roster["available_slots"] == 4 - active > 0
config = pathlib.Path("/Users/alex.omegapy/.codex/config.toml")
raw = config.read_bytes()
cf = tomllib.loads(raw.decode())
agents = cf.get("agents", {})
settings_ref = ref(BASE / ('corpus-' + slot + '-reader-round5-current-native-settings.json'))
native_settings = json.loads((ROOT / settings_ref['path']).read_bytes())
assert native_settings['task_revision'] == s['revision'] and native_settings['same_native'] == a['native_id']
assert native_settings['overrides'] is False and native_settings['canonical_settings'] == o['settings']
assert native_settings['safe_config_sha256'] == hashlib.sha256(raw).hexdigest()
assert native_settings['current_roster'] == roster_ref
assert native_settings['current_model'] == 'gpt-6-astra' and native_settings['current_effort'] == 'xhigh'
current_rows = native_settings['current_native_rows']
assert len(current_rows) == 3 and len({r['id'] for r in current_rows}) == 3
assert all(r['model'] == native_settings['current_model'] and r['reasoning_effort'] == native_settings['current_effort'] for r in current_rows)
root_row = next(r for r in current_rows if r['id'] == '01a12668-55c4-7ab3-a040-31cc870dd8b3')
manager_row = next(r for r in current_rows if r['id'] == '01a12735-fd3b-72c0-9878-0ae247bda68b')
worker_row = next(r for r in current_rows if r['id'] not in (root_row['id'], manager_row['id']))
manager_source = json.loads(manager_row['source'])['subagent']['thread_spawn']
worker_source = json.loads(worker_row['source'])['subagent']['thread_spawn']
assert manager_source['parent_thread_id'] == root_row['id'] and manager_source['agent_path'] == o['writer']
assert worker_source['parent_thread_id'] == manager_row['id'] and worker_source['agent_path'] == a['native_id']

assert agents.get("default_subagent_model") is None
assert agents.get("default_subagent_reasoning_effort") is None
assert not any(isinstance(v, dict) and v.get("config_file") for v in agents.values())
assert not (ROOT / ".codex/config.toml").exists()
run = subprocess.run([PYTHON, "-B", ".agents/skills/manage-subagent-roles/scripts/role_catalog.py",
                      "--repo-root", ".", "list", "--format", "json"], capture_output=True, text=True)
assert run.returncode == 0, run.stderr
catalog = json.loads(run.stdout)
assert catalog["index_status"] == "current" and not catalog["invalid_roles"]
entry = next(x for x in catalog["valid_roles"] if x["name"] == a["role"]["name"])
assert entry["valid"]
role = copy.deepcopy(a["role"])
for pk, hk, ek in (("agents_path", "agents_sha256", "agents_file"),
                   ("role_path", "role_sha256", "role_file")):
    assert role[pk] == entry[ek] and ref(role[pk])["sha256"] == role[hk] == entry[hk]
pair_ref = ref(BASE / "corpus-IMPL-reader-round5-role-read-observation.json")
pair = json.loads((ROOT / pair_ref["path"]).read_bytes())
assert pair["assignment"] == aid and pair["full_pair_read"] is True
assert pair["agents"] == ref(role["agents_path"]) and pair["role"] == ref(role["role_path"])
assert pair["actual_tool_chunks"]
instructions_path = BASE / "corpus-implementer-reader-round5-conditional-instructions.md"
instructions_ref = ref(instructions_path)
assert instructions_ref["sha256"] == "70a6046a2219fbe06a4eb74937a826513e3d9bac79d99ee184d9e165368445df"
source = artifact_ref(syn["artifact_id"])
selected = json.loads((ROOT / source["path"]).read_bytes())
target_refs = [{k: r[k] for k in ("path", "sha256")} for r in
               [selected["selected_inventory"], selected["implementation_contract"], selected["data_validation"]]]
inspection_ref = ref(BASE / "corpus-manager-SEN-reader-round5-inspection.json")
context_ref = ref(BASE / "corpus-current-senior-context-reader-round5.json")
prior = artifact_ref("G5-CORPUS-IMPL-R4-RESULT")
map_ref = ref("Research/lean-migration-map.json")
assert map_ref["sha256"] == "4bf7ac62c126827aa91254dd2e0a1f28bf5794eda9f305527cdfeb8a4fb17e0e"
for rr in [baseline_ref(sid), *bl["inputs"], source, *target_refs,
           instructions_ref, inspection_ref, context_ref, prior]:
    assert ref(rr["path"]) == rr

manager_settings = keep("corpus-IMPL-reader-round5-manager-native-settings.json", {
    "observed_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "same_native_id": a["native_id"], "current_native_roster": roster_ref,
    "retained_actual_terminals": retained, "role_read_observation": pair_ref,
    "current_native_settings": settings_ref,
    "actual_native_model": native_settings["current_model"], "actual_native_effort": native_settings["current_effort"],
    "config": {"path": str(config), "sha256": hashlib.sha256(raw).hexdigest(),
               "model": cf.get("model"), "reasoning_effort": cf.get("model_reasoning_effort"),
               "default_subagent_model": None, "default_subagent_reasoning_effort": None,
               "custom_agent_config_files": {}, "project_config_exists": False},
    "settings": o["settings"],
    "inheritance": "Same original separate implementer, exact inherited model and effort, no new actor or override. Current accepted design is intentionally supplied. Actual retained completed receipts remain distinct from fresh roster omission.",
    "capacity": {"total": 4, "observed_active": active, "available": roster["available_slots"]}
})
settings = keep('corpus-IMPL-reader-round5-native-settings.json', {
    'same_native_id': a['native_id'], 'actual_native_model': native_settings['current_model'],
    'actual_native_effort': native_settings['current_effort'], 'overrides': False,
    'canonical_settings': o['settings'], 'same_owner_prior_status': 'completed',
    'parent_chain': [
        {'thread_id': root_row['id'], 'role': 'root', 'model': root_row['model'], 'effort': root_row['reasoning_effort']},
        {'thread_id': manager_row['id'], 'parent_thread_id': root_row['id'], 'agent_path': o['writer'], 'model': manager_row['model'], 'effort': manager_row['reasoning_effort']},
        {'thread_id': worker_row['id'], 'parent_thread_id': manager_row['id'], 'agent_path': a['native_id'], 'model': worker_row['model'], 'effort': worker_row['reasoning_effort']}
    ],
    'manager_provenance_sha256': manager_settings['sha256'],
    'config': {'sha256': hashlib.sha256(raw).hexdigest(), 'configured_model': cf.get('model'), 'configured_effort': cf.get('model_reasoning_effort'), 'subagent_overrides': False, 'project_config_exists': False},
    'capacity': {'total': 4, 'observed_active': active, 'available': roster['available_slots']},
    'scope': 'Metadata projection only, not a native receipt. Full manager roster and retained receipts are not worker required reads; exact accepted design is intentionally supplied separately.',
    'settings_basis': 'Actual existing native parent/model/effort equality, separate from global defaults and historical claims.'
})
accepted = keep("corpus-accepted-target-IMPL-reader-round5.json", {
    "kind": "exact_current_canonical_acceptance_capture",
    "task_revision": s["revision"], "task_sha256": ref(TASKDIR / "task.json")["sha256"],
    "acceptance": o["acceptances"][acceptance_id], "synthesis": syn, "artifact": source,
    "scope": "Actual current accepted target captured after genuine owner eligibility. Later input admission rechecks the live acceptance."
})
role["catalog"] = keep("catalog-G5-CORPUS-IMPL-reader-round5-current.json", catalog)
extra = [source, accepted, instructions_ref, inspection_ref, context_ref,
         prior, *target_refs, settings]
prior_contract_path = str((BASE / "contract-G5-CORPUS-IMPL-round4.json").relative_to(ROOT))
prior_contract_refs = [r for r in a["context"] if r["path"] == prior_contract_path]
assert len(prior_contract_refs) == 1
assert ref(prior_contract_path) == prior_contract_refs[0]
contract = json.loads((ROOT / prior_contract_path).read_bytes())
work = "Verification/aether-lean-typst-migration/" + TASK + "/work/" + aid
writes = ["Research/lean-migration-map.json", work]
assert writes == a["fit"]["writes"] == bl["writes"]
raw_reads = list(dict.fromkeys(bl["reads"] + [str((TASKDIR / "task.json").relative_to(ROOT)),
                                            work, str(BASE.relative_to(ROOT))]))
reads = [p for p in raw_reads if not any(p != q and p.startswith(q.rstrip("/") + "/") for q in raw_reads)]
contract.update(
    role=role, baseline=baseline_ref(sid), inputs=bl["inputs"], additional_context=extra,
    round=5, acceptance_id=acceptance_id, synthesis_id=syn["synthesis_id"],
    accepted_synthesis=source, objective=bl["objective"], reads=reads, writes=writes,
    protected=bl["protected"], criteria=bl["criteria"],
    instructions=instructions_path.read_text() + "\n\nActual current target: "
        + acceptance_id + " / " + syn["synthesis_id"] + ", accepted synthesis "
        + source["path"] + " SHA256 " + source["sha256"]
        + ". Use the exact selected implementation contract and data leaves. The same original implementer returns evidence in a new round5 descendant, preserving prior own files. No substantive work before the manager commits current reads, checks fresh participant checkpoints and issues a NEW release.",
    admission="Required reads only after exact non-waking material delivery and committed assignment.inputs. Distinguish fresh complete reading, retained exact reading and before-use duties. Remain in the same native turn for current read commit, fresh checkpoints and NEW release.",
    scope="Only the exact canonical map and original own evidence roots. No Task/Plan, role, knowledge, source, shared publication, proof, profile, framework, Git or external writes. No nested delegation or settings override."
)
cp = keep("contract-G5-CORPUS-IMPL-reader-round5.json", contract)
fit = copy.deepcopy(a["fit"])
fit.update(reads=reads, writes=writes, objective=bl["objective"],
           rationale="Same original dedicated implementer, current valid fully read delivery-engineer pair and genuine exact accepted round5 synthesis. Finite structured-data integration and preservation; any design conflict returns to the manager.")
prepared = keep("corpus-IMPL-reader-round5-handoff-prepared.json", {
    "assignment_id": aid, "role": role, "fit": fit,
    "runtime": {"tools": ["spawn_agent", "list_agents", "send_message", "followup_task", "interrupt_agent"],
                "depth": 3, "available_slots": roster["available_slots"],
                "evidence": [manager_settings, settings, roster_ref, pair_ref, settings_ref, *retained]},
    "context": [baseline_ref(sid), *bl["inputs"], *extra, cp],
    "reason": "Continue the same original separate implementer against genuine current accepted corpus round5 synthesis. Exact material message, assignment.inputs, same-native followup, current reads and checkpoints must precede any map write."
})
assert state() == s and ref(TASKDIR/'task.json') == task_before
print(json.dumps({"contract": cp, "prepared": prepared, "acceptance_id": acceptance_id,
                  "canonical_mutations": 0, "native_wakes": 0}), flush=True)
