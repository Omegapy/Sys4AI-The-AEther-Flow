"""Exact completed draft handoff inspection; no native or formal rerun."""
from team import *

q = ROOT / ('Verification/aether-lean-typst-migration/' + TASK + '/work/G5-PILOT-DELIVERY/round3')
h_ref = ref(q / 'handoff-stage012.json')
assert h_ref['sha256'] == 'ed5eb383b524ef791a83c34d2134702f57263c179d9488f102e764f685f80fdf'
h = json.loads((ROOT / h_ref['path']).read_bytes())
s = state()
a = s['orchestration']['assignments']['G5-PILOT-DELIVERY']
assert s['revision'] == 983 and a['state'] == 'active' and a['round'] == 3
assert a['native_id'] == h['native_id'] == '/root/migration_manager_g5/pilot_delivery'
assert h['stage'] == '012' and not h['all_six_criteria_complete'] and not h['original013_released']
assert [x['criterion'] for x in h['criteria']] == s['orchestration']['subtasks']['PILOT-DELIVERY']['baseline']['criteria']
linked = json.loads((q / 'linked-stage012.json').read_bytes())
assert linked['documents'] == h['documents']
manifest = json.loads((q / 'manifest-stage012.json').read_bytes())
assert all(x['channel'] == 'research_draft' for x in manifest['documents'])
accepted = json.loads((ROOT / h['current_draft_delivery']['record']['path']).read_bytes())
candidate_ref = accepted['candidate']
candidate = json.loads((ROOT / candidate_ref['path']).read_bytes())
assert accepted == dict(candidate, state='accepted', candidate=candidate_ref,
                        layout_review=ref(q / 'layout-review-stage012.json'))
pointer = json.loads((ROOT / h['current_draft_delivery']['current_pointer']['path']).read_bytes())
assert pointer['state'] == 'current' and pointer['record'] == h['current_draft_delivery']['record']
assert pointer['publication'] is None
research = json.loads((ROOT / h['current_research_manifest']['path']).read_bytes())
before_link = json.loads((ROOT / linked['preserved_pre_delivery_manifest']['path']).read_bytes())
assert set(k for k in research if research[k] != before_link[k]) == {'documents', 'update'}
for old, new in zip(before_link['documents'], research['documents']):
    assert {k: v for k, v in old.items() if k != 'delivery'} == {k: v for k, v in new.items() if k != 'delivery'}
assert research['update']['previous'] == before_link['update']['previous'] + [linked['preserved_pre_delivery_manifest']]
source_links = json.loads((q / 'source-links-before-build.json').read_bytes())
assert source_links['research_manifest']['sha256'] == linked['preserved_pre_delivery_manifest']['sha256']
assert source_links['research_manifest']['path'] == h['current_research_manifest']['path']
assert ref(h['current_research_manifest']['path']) == h['current_research_manifest']

refs = {}
def collect(value):
    if isinstance(value, dict):
        if set(value) == {'path', 'sha256'}:
            refs[(value['path'], value['sha256'])] = value
        else:
            for item in value.values():
                collect(item)
    elif isinstance(value, list):
        for item in value:
            collect(item)

for value in [h, linked, manifest, accepted, candidate, research]:
    collect(value)
for name in ['semantic-review-stage012.json', 'layout-review-stage012.json',
             'page-observations-stage012.json']:
    collect(json.loads((q / name).read_bytes()))
for row in h['documents']:
    collect(json.loads((ROOT / row['detail']['path']).read_bytes()))
preserved = json.loads((q / 'preservation-before.json').read_bytes())
collect(preserved['old_own_files'])
collect(preserved['protected_selected_sources'])
for row in preserved['research_preimages']:
    assert row['original']['sha256'] == row['preserved']['sha256']
    collect(row['preserved'])
assert len(preserved['old_own_files']) == 219 and len(preserved['research_preimages']) == 10
for name in ['exposition.typ', 'incomplete-note.typ',
             'observer-rest-projector-pilot-composition.json', 'observer-rest-projector-pilot-labels.json',
             'observer-rest-projector-incomplete-note-composition.json', 'observer-rest-projector-incomplete-note-labels.json']:
    assert (ROOT / 'Research/Problems/observer-rest-projector' / name).read_bytes() == (q / 'preimages' / name).read_bytes()
total = 0
for rr in refs.values():
    p = ROOT / rr['path']
    assert not p.is_symlink() and p.resolve().is_relative_to(ROOT)
    assert ref(p) == rr, rr
    total += p.stat().st_size

terminals = json.loads((q / 'terminal-observations-stage012.json').read_bytes())
assert set(terminals['operations']) == {'build', 'promotion', 'link', 'handoff_checkpoint'}
for name, operation in terminals['operations'].items():
    assert operation['returns'] and operation['terminal'] == operation['returns'][-1]
    assert operation['terminal']['exit_code'] == 0 and 'session_id' not in operation['terminal']
assert terminals['operations']['build']['session_id'] == 28685
assert terminals['operations']['promotion']['session_id'] == 45915
for name in ['checkpoint-before-resume.json', 'checkpoint-before-shared-interface.json',
             'checkpoint-before-candidate-revision.json', 'checkpoint-before-stage012-handoff.json']:
    envelope = json.loads((q / name).read_bytes())
    assert envelope.get('returncode', envelope.get('exit_code')) == 0 and not envelope['stderr']
    digest = json.loads(envelope['stdout'])
    assert digest['remaining'] == 0 and len(digest['items']) == 1
    assert digest['items'][0]['source']['sha256'] == 'da00dd9c8dc3633657dc3e21fd17b9eb6957bfc6b2011e5aac971cc0760cc374'
pending = json.loads((q / 'checkpoint-stage012-handoff-pending.json').read_bytes())
assert pending['exit_code'] == 0 and json.loads(pending['stdout'])['requests'] == []

out = {
    'handoff': h_ref, 'task_revision': 983, 'assignment': a['assignment_id'],
    'native_id': a['native_id'], 'round': 3, 'original_unit': 'TASK-012',
    'criteria': [{'criterion': row['criterion'], 'outcome': 'passed within original012',
                  'evidence': row['finding']} for row in h['criteria'][:3]],
    'reference_check': {'unique_refs': len(refs), 'bytes': total, 'mismatches': [],
                        'scope': 'Exact current handoff, selected source/delivery records, preserved old own files and actual before-image copies. No recursive reinterpretation of every historical Task/evidence ancestor.',
                        'refs': list(refs.values())},
    'source_inspection': ref(BASE / 'pilot-stage012-source-inspection-round3.json'),
    'page_and_native_inspection': ref(BASE / 'pilot-stage012-manager-page-observations-round3.json'),
    'source_disposition': 'Complete unchanged Typst text, current eight-dimension/repeated-claim semantic comparison, result/correspondence/context and manifest were inspected. Current formal/RB/target/export bindings preserve the exact scientific statements, conditions, scopes and original proof dependency.',
    'incomplete_note': 'Current actual public draft producer/promotion accept the unchanged note only as research_draft with no formal evidence/result/correspondence authority. All note text/pages are directly inspected. The no-proof rejection remains historical evidence under unchanged records_v2 route semantics; no new rejection run or stronger scientific conclusion is claimed.',
    'current_delivery': h['current_draft_delivery'],
    'preservation': h['preservation'],
    'historical_manifest_binding': {'original_source_links': ref(q / 'source-links-before-build.json'),
                                    'preserved_pre_delivery_manifest': linked['preserved_pre_delivery_manifest'],
                                    'current': h['current_research_manifest'],
                                    'scope': 'Exact pre-link digest equals its preserved bytes; current path equals its recorded successor. No general historical-reference exemption.'},
    'actual_terminals': ref(q / 'terminal-observations-stage012.json'),
    'handoff_writer_terminal': {'chunk_id': 'ece1f8', 'exit_code': 0, 'session_id': None,
                               'pid': 69110, 'attribution': 'Actual same-native report after its terminal tool return.'},
    'native_status': 'Direct manager list_agents still reports same pilot running. Owner explicitly stopped all writes/processes and is live waiting for the existing stage gate; it is not recorded completed.',
    'board': 'All four participant checkpoints contain only the historical APA issue; current manager owner disposition follows separately. Final pending is empty.',
    'failure_dispositions': h['failure_dispositions'],
    'read_scope': 'Entire final handoff non-document fields read in bb1d4f; documents exactly equal fully read linked-stage012. All four named terminal metadata and promotion/linkage payloads read; actual receipt arrays checked. Earlier display truncations are separately disclosed in source/release inspections.',
    'completion_checkpoint': 'Worker reports no distinct new durable lesson beyond existing preservation/reuse/attribution practice; routine path failure has its exact local correction. No knowledge publication or frozen-context change. Manager substantive completion checkpoint remains at the owning Task final response.',
    'disposition': 'Original012 three criteria supported. Register this exact stage artifact, record current plan evidence/completion and activate013 through ordinary helpers. Same worker stays active for explicit second-stage release. Original013 and all-six verification remain pending; full scope is unchanged.'
}
p = BASE / 'pilot-stage012-manager-inspection-round3.json'
with p.open('x') as f:
    json.dump(out, f, indent=2)
    f.write('\n')
print(json.dumps({'inspection': ref(p), 'unique_refs': len(refs), 'bytes': total}), flush=True)
