"""Prepare disjoint same-owner refreshes after the verified exporter correction."""
from team import *

assert state()['revision'] == 542
assert json.loads((BASE / 'native-round7-manager-assessment.json').read_text())['eligible']
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
n = json.loads((ROOT / artifact_ref('G5-NATIVE-R7-RESULT')['path']).read_text())
specs = [
    ('NATIVE-DELIVERY', 'G5-NATIVE-DELIVERY', 3, 4),
    ('PROJECTOR-TARGETS', 'G5-PROJECTOR-TARGETS', 5, 6)]
for sid, aid, old_round, new_round in specs:
    s = state(); a = s['orchestration']['assignments'][aid]
    assert a['state'] == 'completed' and a['round'] == old_round
    cat = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
    assert cat['fingerprint'] == '1699c2642f0a569e903a01fe979c8b57663e2c78c37de6d179e9df3911cf188d'
    role = copy.deepcopy(a['role']); suffix = aid + '-round' + str(new_round)
    role['catalog'] = ref(save('catalog-' + suffix + '.json', cat))
    for k in ['agents', 'role']: assert ref(role[k + '_path'])['sha256'] == role[k + '_sha256']
    selected = [artifact_ref('G5-NATIVE-R7-RESULT'), n['producer_documentation'], n['current_profile'], n['qualification'], n['import_qualification'],
        ref(v + 'MANAGER-G5/native-round7-inspection.json'), ref(v + 'MANAGER-G5/native-round7-manager-assessment.json')]
    if sid == 'NATIVE-DELIVERY':
        selected += [artifact_ref(x) for x in ['G5-NATIVE-DELIVERY-R2-RESULT', 'G5-NATIVE-DELIVERY-R3-STAGING',
            'G5-NATIVE-DELIVERY-R3-INTEGRATION', 'G5-TASK-TRAVERSAL-ADOPTION', 'G5-DELIVERY-CHECK-RESULT']]
        selected += [ref(v + 'MANAGER-G5/' + p) for p in ['native-delivery-round3-manager-assessment.json',
            'delivery-check-manager-inspection.json', 'delivery-check-current-reader.json']]
        selected += [ref(p) for p in ['tools/physics/build.py', 'tools/physics/native_delivery.py', 'tools/physics/native_pdf.py',
            'tools/physics/run_confined.py', 'tools/physics/source_records.py', 'tools/physics/records_v2.py',
            'tools/physics/schema/native-delivery-v1.json', 'tests/physics/test_changed_delivery_adapter.py',
            'control_records/physics/native-delivery-profiles/delivery-r2.json',
            'control_records/physics/native-delivery-profiles/pdf-r2b.json',
            v + 'work/G5-NATIVE-DELIVERY/pdf-qualification-r2b/qualification.json',
            v + 'work/G5-NATIVE-DELIVERY/guide-round2.md']]
        instructions = (
            'Resume SAME G5-NATIVE-DELIVERY for bounded evidence-only original011 integration. Current NATIVE-TRUST verified542 changes only formal_check/Export/name tests; delivery implementation, runtime/OS/PDF/profile bytes remain unchanged. Your exact staged traversal correction was adopted by proper root/manager owners; distinct G5-DELIVERY-CHECK genuinely built/rendered/reviewed/promoted its engineering draft in10054ms, current pure reader passed, and manager verified011 at530. '
            'Ordinary current_subtask now correctly reports ORCH_DEPENDENCY_CHANGED because the R3 baseline bound the older native verification. This material rebind refreshes that dependency only. All four original criteria/category remain. No new source bug, native execution, build, qualification or broad test campaign is requested or authorized. '
            'Read complete current contract/context and selected inputs plus mandatory guidance; acknowledge exact hashes via send_message and remain live in wait_agent for assignment.reads, admitted collaboration checkpoint and explicit release. '
            'After release, inspect exact integrated stage/adoption/consumer evidence and current source hashes. Reuse retained19 lifecycle tests and genuine delivery/PDF evidence with exact applicability; perform only bounded pure current reader/owner checks needed to substantiate this changed dependency. Never consume your own writable PDF qualification in a native session, impersonate the consumer, move evidence or relabel old native runs. '
            'Produce new round4/result-round4.json and a short applicability note covering all four original011 criteria. Attribute your original implementation/staging, root helper adoption, manager companion renewal and distinct consumer execution correctly. Return retained implementation refs as performed original work, explicitly zero new product modifications. Preserve original artifacts, failed attempts, old sources, accepted draft/current pointer and qualifications. '
            'You may write only new evidence under your existing work root and collaboration namespace for this round; existing fit retains product paths solely as historical ownership, not authority for new product changes. No native tool calls, tests that launch them, source/schema/profile/Task/plan/role/knowledge/Git/external publication edits. No sealed solver source/body/names; do not follow old operational failure links into their candidates. '
            'Four collaboration checkpoints and exact current material disposition. Final handoff must distinguish engineering draft/promotion from original009 science/model/negatives/calibration and later nine-document publication. Stop all writes and report terminal handles after evidence integration. Target preparation proceeds independently under its own disjoint owner; do not touch its files.')
        deliverable = 'Evidence-only current original011 integration, retained exact implementation/lifecycle/delivery qualification and separate consumer attribution; round4/result-round4.json.'
    else:
        w = v + 'work/G5-PROJECTOR-TARGETS/'
        selected += [artifact_ref('G5-PROJECTOR-TARGETS-R5-RESULT'), artifact_ref('G5-PROJECTOR-TARGETS-R5-ADOPTION')]
        selected += [ref(p) for p in [v + 'MANAGER-G5/projector-target-source-context.json',
            w + 'manager-assembly-round5.json', w + 'environment-round5.json', w + 'native-inventory-round5.json',
            w + 'question02.json', w + 'source-model02.json', w + 'serializer.json',
            w + 'restProjector_orthogonal-type-round3.json', w + 'restProjector_idempotent-type-round3.json',
            w + 'template02/AEtherFlow/GRBenchmark/RestSpace.lean',
            'aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean',
            'tools/physics/formal_check.py', 'tools/physics/run_confined.py', 'tools/physics/schema/formal-runtime-v1.json',
            'aether-flow-ontology/lean/Tools/Export.lean', v + 'work/RECORDS/producer-interfaces-v2.md']]
        instructions = (
            'Resume SAME independent G5-PROJECTOR-TARGETS mathematical owner, original three preparation criteria/category unchanged. New native name codec/exporter and adapter verified542 require exact affected target graph refresh. This prerequisite work may overlap the disjoint delivery evidence-only owner: PROJECTOR-TARGETS does not depend on NATIVE-DELIVERY. Original009 scientific team remains held until common current inputs and delivery prerequisite are verified; no phase waiver or candidate work is granted. '
            'Read complete contract/current context and all selected inputs plus mandatory SOUL/pair/policy/writing guidance in required order. Send exact hashes and remain live in wait_agent for fresh assignment.reads, admitted collaboration checkpoint and explicit release. '
            'Use actual independent qualified native route with non-null retained R5 boundary2294ec01 and current import qualification8f5236c5, same R5 interim256 profile dadf17c6. Never set qualification=None, impersonate native owner or change tools/profiles/caps/runtime. No fetch/provision or OS/PDF requalification. '
            'Inspect retained round5 shared/template compilations through actual current validators. Reuse unchanged source/object/compiler/profile/boundary/admission observations only where exact current checks accept them, explicitly labeling reuse; do not call reused operations new executions. Genuinely run the affected shared/template exports with current Export e245a0a1 through admitted production APIs and new immutable tags. If a current compilation truly fails applicability, preserve the exact gate and explain the necessary affected operation before retrying. '
            'New raw metadata uses canonical Name keys. Reuse exported row keys for queries/dependencies, never reconstruct display names or strip escaping. Schema selected remains strings; Expr/Level/name_structure trees are unchanged. Preserve canonical shared source16e34c22234a67d023db015ff20b271036876e60e681a24226672a366a8c28f5 and template02 source1e0724eea692ab69265fb7da08c7c06be62fd490d1baf5c2d4d3c14f0020f08a. '
            'Compare complete selected expression and universe trees against retained R5 target types. New serializer/type wrapper references and hashes may change solely because exporter/serializer pins changed; underlying exact theorem types and shared definition semantics must not change. Preserve real bilinearity,c>0,g(u,u)=-c^2 and both original conclusions. Add no symmetry/nondegeneracy/dimension/dynamics/foliation/source-recovery assumptions. Two sorry carriers remain unaccepted type scaffolds, not scientific proofs or accepted imports. '
            'Produce immutable current serializer/type/dependency/export/environment-round6.json/native-inventory-round6.json/manager-assembly-round6.json as required by actual current consumers. Reuse unchanged question/source-model/assumption bytes under exact applicability. Manager trust review, policy, frozen target and approval fields remain pending/null; never copy old decisions as current. Manager will adopt genuine acyclic graph and verify full trusted closure/write exclusion before original six-role scientific team rebind. '
            'Only own existing evidence namespace and collaboration writes; no canonical/shared/scientific source, tools, accepted-root, profile, Task/plan/role/knowledge/Git/PDF changes or nested agents. No sealed solver candidates, names, reviews or bodies read. Preserve all old records and actual failures; no speculative native repeats or cap escalation. Four collaboration checkpoints and precise affected-version notice. Return result-round6.json with exact current checks, reuse distinctions, complete pending assembly and remaining science/calibration limits, then stop writes and report actual terminal processes.')
        deliverable = 'Independent qualified affected target exports and new exact serializer/type/environment/pending manager assembly; preserved source/type semantics, explicit valid compile reuse, result-round6.json.'
    for row in selected: assert ref(row['path']) == row
    old_contract = ref(str((BASE / ('contract-' + aid + '-round' + str(old_round) + '.json')).relative_to(ROOT)))
    packet = save('inputs-' + suffix + '.json', {'selected_inputs': selected, 'instructions': instructions,
        'prior_contract_history': old_contract, 'scope': 'Affected same-owner prerequisite refresh after verified R7; unchanged full original plan/team retained.'})
    bl = copy.deepcopy(s['orchestration']['subtasks'][sid]['baseline'])
    old_packet = str((BASE / ('inputs-' + aid + '-round' + str(old_round) + '.json')).relative_to(ROOT))
    bl['inputs'] = [ref(packet) if x['path'] == old_packet else x for x in bl['inputs']]
    assert ref(packet) in bl['inputs']
    bl['deliverable'] = deliverable
    bl['stop'] = 'Exact affected owner handoff complete or concrete current gate preserved; no scientific acceptance or unauthorized source/runtime changes.'
    event('subtask.revise', {'subtask_id': sid, 'baseline': bl,
        'reason': 'Verified R7 changes exact native dependency version and exporter/adapter pins. Same owner refreshes only affected applicability/records; unchanged actual runtime evidence and all original criteria remain preserved.'})
    contract = json.loads((ROOT / old_contract['path']).read_text())
    contract.update(role=role, baseline=baseline_ref(sid), inputs=bl['inputs'], instructions=instructions,
        additional_context=selected, deliverable=deliverable, stop=bl['stop'])
    cp = save('contract-' + suffix + '.json', contract)
    runtime = copy.deepcopy(a['runtime']); runtime['available_slots'] = 2 if sid == 'NATIVE-DELIVERY' else 1
    runtime['evidence'] = [ref(save('native-' + suffix + '.json', {
        'observation': 'Root/manager running; native_trust and delivery_consumer actual completed. These two exact retained downstream owners are canonically completed from prior actual reconciliations and omitted from current roster. Supported input/followup and new actual acknowledgement required; no inferred current activity.',
        'capacity': 'Four total slots; these two disjoint same-owner refreshes use the two available child slots, with serialized canonical writes.',
        'inheritance': 'Same retained actual native identities and exact inherited model/effort; no overrides/replacement/nested agents.'}))]
    fit = copy.deepcopy(a['fit']); fit.update(deliverable=deliverable, stop=bl['stop'])
    context = [baseline_ref(sid), *bl['inputs'], ref(cp)]
    save('inputs-handoff-' + suffix + '-pending.json', {'assignment_id': aid, 'role': role, 'fit': fit,
        'runtime': runtime, 'context': context, 'reason': 'Exact same-owner affected dependency refresh after native R7 with retained original scope and disjoint writes.'})
    print(json.dumps({'revision': state()['revision'], 'assignment': aid, 'contract': ref(cp), 'packet': ref(packet), 'context': context, 'selected': len(selected)}), flush=True)
