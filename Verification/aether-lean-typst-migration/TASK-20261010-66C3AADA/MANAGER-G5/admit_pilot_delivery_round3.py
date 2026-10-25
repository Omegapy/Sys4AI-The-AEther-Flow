"""Admit the observed same-owner reads through the installed Task helper."""
from team import *
from collections import Counter

s = state()
assert s['revision'] == 982
assert s['orchestration']['writer'] == '/root/migration_manager_g5'
assert s['orchestration']['generation'] == 5
a = s['orchestration']['assignments']['G5-PILOT-DELIVERY']
assert a['state'] == 'active' and a['round'] == 3
assert a['native_id'] == '/root/migration_manager_g5/pilot_delivery'
ack_path = ROOT / ('Verification/aether-lean-typst-migration/' + TASK +
                   '/work/G5-PILOT-DELIVERY/round3/read-acknowledgement.json')
ack_ref = ref(ack_path)
assert ack_ref['sha256'] == '04d07c36a15888ce6e50bcb22591d5d74227f7495da3b247ba90852abcbcb240'
ack = json.loads(ack_path.read_bytes())
c = json.loads((BASE / 'contract-G5-PILOT-DELIVERY-round3.json').read_bytes())
assert ack['task'] == ref(TASKDIR / 'task.json')
assert ack['task_revision'] == 982 and ack['round'] == 3
assert ack['assignment_id'] == a['assignment_id'] and ack['native_id'] == a['native_id']
assert ack['role'] == a['role'] and ack['settings'] == a['settings']
assert ack['contexts_in_canonical_order'] == a['context']
assert ack['contract'] == ref(BASE / 'contract-G5-PILOT-DELIVERY-round3.json')
assert [row['reference'] for row in ack['source_reads']] == c['sources']
assert len(c['sources']) == ack['selected_source_count'] == 58
assert not ack['selected_source_mismatches'] and not ack['concrete_read_issues']
assert not ack['live_shell_handles'] and not ack['overrides_applied']
assert len(ack['four_checkpoint_plan']) == 4
assert ack['research_preimages_match'] and len(ack['research_preimages']) == 10
assert ack['research_preimages'] == json.loads(
    (BASE / 'pilot-research-preimages-round3.json').read_bytes())['files']
assert ack['ordered_writing_reads'][1]['reference']['sha256'] == (
    '867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87')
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
collect(ack)
for r in refs.values():
    p = ROOT / r['path']
    assert not p.is_symlink() and p.resolve().is_relative_to(ROOT)
    assert ref(p) == r, r
def keep(name, value):
    p = BASE / name
    with p.open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')
    return ref(p)
inspection = keep('pilot-delivery-read-inspection-round3.json', {
    'acknowledgement': ack_ref,
    'task_revision_before': 982,
    'actual_writer_terminal': {'chunk_id': '2c69bc', 'exit_code': 0,
                               'attribution': 'Actual same-native message reports its acknowledgement writer terminal.'},
    'read_scope': 'Manager read every acknowledgement field and all 58 source-read scope rows in full, tool chunks 2b9c94 and b6c66f.',
    'reference_check': {'unique_refs': len(refs), 'mismatches': []},
    'read_modes': dict(Counter(row['mode'] for row in ack['source_reads'])),
    'disposition': 'Fresh exact material scientific records, full role/guidance and ordered authoring reads support admission. Retained/bounded read limits stay explicit; affected owner interfaces and documentation must be read before use. This does not accept semantic correspondence, native delivery or any pilot criterion.',
    'before_use_duties': ack['before_use_duties'],
    'next_gate': 'Admitted start/shared-interface checkpoints, then NEW original012 substantive release. Original013 stays separately gated.'
})
request = keep('pilot-delivery-round3-reads-request.json', {
    'label': 'pilot-delivery-round3-reads',
    'kind': 'assignment.reads',
    'data': {'assignment_id': a['assignment_id'], 'role_reads': {
        'agents_sha256': a['role']['agents_sha256'],
        'role_sha256': a['role']['role_sha256'],
        'evidence': 'Actual same-native fresh role/context/material-read acknowledgement ' +
                    ack_ref['path'] + ' SHA256 ' + ack_ref['sha256'] +
                    '; all 6 contexts, 58 selected sources and 10 Research preimages exact. Full ordered writing/guidance and current positive/reviewer evidence read; retained and bounded limits preserved in manager inspection ' +
                    inspection['sha256'] + '. Actual writer exit 0; admitted checkpoints and NEW release remain next.'
    }},
    'summary': 'Admit the same pilot round3 owner exact current reads; no substantive release yet.',
    'evidence': [inspection['path'] + ' SHA256 ' + inspection['sha256']],
    'current_summary': 'Original012 current source/correspondence/draft work is next under the unchanged six criteria and two roots.',
    'next_step': 'Collect current start/shared-interface checkpoints and release original012 only; original013 awaits its real plan transition.'
})
outcome = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'),
                          str(ROOT / request['path'])], cwd=ROOT)
raise SystemExit(outcome.returncode)
