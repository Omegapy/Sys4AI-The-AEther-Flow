"""Save the exact ready-to-review result after successful isolated owner checks."""

import json
import re
from pathlib import Path
import sys

from stage_package import ARCHIVE, INPUT_SHA, PROJECT, SOURCE, WORK, digest, encode, members, put, read, require


ASSIGNMENT = 'edition-final-capacity-stager'
BASELINE = 'ad2065bf4ff34891587a9415052085d050eb1a8a608f52bb7ff351f2164f97c5'
CANONICAL_SHA = 'd2acd08ad88e1ec5c586c3850fec298f4b4edd74247c255f16b7500a700044ce'
RUN_FILES = (
    'stage_package.py', 'prepare_fixture_tools.py', 'fixture_tools.py', 'owner_fixture.py',
    'run_confined_owner.py', 'finalize_stage.py',
)
BOARD_FILES = (
    'board-before-start.json', 'board-before-shared-input.json', 'board-before-revision.json',
    'board-before-revision-2.json', 'board-before-handoff.json',
)


def reference(path, *, direct=True):
    content = path.read_bytes()
    if direct:
        require(len(content) <= 250000, 'Task evidence is too large: ' + str(path))
    return {'path': path.relative_to(PROJECT).as_posix(), 'sha256': digest(content)}


def main():
    run, = sys.argv[1:]
    require(re.fullmatch(r'run[0-9]{2}', run), 'Select the exact successful isolated attempt.')
    stage_path = WORK / 'staged-adoption-r2.json'
    owner_path = WORK / f'owner-{run}.json'
    stage = json.loads(stage_path.read_bytes())
    owner = json.loads(owner_path.read_bytes())
    root = WORK / f'isolated-owner-{run}'
    require(owner['status'] == 'isolated_owner_checks_passed'
            and owner['boundary']['known_live_task_open_denied']
            and owner_path.read_bytes() == (root / '_fixture_evidence/owner-readback.json').read_bytes(),
            'The exact successful isolated owner result is absent.')
    frozen = json.loads(read(SOURCE, 'manifest.json', {'sha256': INPUT_SHA}))
    task_path = PROJECT / frozen['task']['path']
    protected = reference(task_path, direct=False)
    require(protected['sha256'] == CANONICAL_SHA
            and json.loads(task_path.read_bytes())['revision'] == 979, 'The live canonical lease changed.')
    pristine = PROJECT / stage['isolated_root']
    private = PROJECT / stage['app']['private_root']
    for checked_root, inventory in ((pristine, stage['isolated_files']), (private, stage['app']['private_files'])):
        require(members(checked_root) == set(inventory), 'Closed staged directory membership changed.')
        for name, row in inventory.items():
            read(checked_root, name, row)
    for name, row in stage['isolated_files'].items():
        if name != frozen['task']['path']:
            # The owner exercised overrides and then restored every initial
            # non-canonical file. Durable new evidence has independent refs.
            read(root, name, row)
    for name, row in stage['preserved_capacity_assets'].items():
        read(SOURCE / 'fixture', name, row)
        read(pristine, name, row)
    board = [reference(WORK / name) for name in BOARD_FILES]
    require(all(json.loads((PROJECT / ref['path']).read_bytes())['remaining'] == 0 for ref in board),
            'Collaboration contains unread messages outside the recorded checkpoint coverage.')

    order = frozen['exact_live_paths']
    manifest_path = order[-1]
    retained, authored = stage['preimages'], stage['postimages']
    selected = []
    for live in [*order[:-1], stage['expected_absent']]:
        old = retained.get(live)
        old_ref = reference(WORK / 'preimages-r2' / live) if old is not None else None
        new_ref = reference(WORK / 'postimages-r2' / live)
        require(new_ref['sha256'] == authored[live]['sha256'], 'The staged bytes changed: ' + live)
        if old is not None:
            require(old_ref['sha256'] == old['sha256'], 'The retained preimage changed: ' + live)
        selected.append({
            'live_path': live, 'expected': 'present' if old else 'absent', 'preimage': old_ref,
            'preimage_bytes': old['bytes'] if old else None, 'preimage_mode': old['mode'] if old else None,
            'staged': new_ref, 'bytes': authored[live]['bytes'], 'target_mode': authored[live]['mode'],
        })
    runtime_preimage = reference(WORK / 'preimages-r2' / manifest_path)
    require(runtime_preimage['sha256'] == retained[manifest_path]['sha256'], 'Runtime preimage differs.')
    older = owner['continuity']['originals']
    sids = ['EDITION-ADMISSION', 'EDITION-CAPACITY-ANALYTICAL-READBACK', 'EDITION-CAPACITY-FAMILY-READBACK']
    tech = {
        'schema_version': 1, 'outcome_kind': 'edition_final_inspection_outcome',
        'subtask': 'EDITION-CAPACITY-FINAL-READBACK', 'assignment': 'edition-final-capacity-check',
        'result_id': 'edition-final-capacity-check-g2-result', 'artifact_id': 'g2-final-capacity-provider-outcome',
        'work_source': f'{WORK.parents[1].relative_to(PROJECT).as_posix()}/work/edition-final-capacity-check/outcome.json',
        'originals': [older[sid] for sid in sids], 'archive': ARCHIVE,
        'history_pins': {sid: frozen['verified'][sid]['proof_events'] for sid in sids},
        'required_event_order': ['subtask.define', 'assignment.reserve', 'assignment.receipt', 'assignment.reads',
                                 'assignment.observe', 'artifact.register', 'result.record', 'subtask.verify'],
        'required_role': 'project-sub-agent', 'proof_round': 1,
        'operands_in_order': [{
            'live_path': live, 'prior_sha256': retained[live]['sha256'], 'mode': retained[live]['mode'],
            'retained_path': f'{ARCHIVE}/preimages/{live}', 'reviewed_path': f'{ARCHIVE}/postimages/{live}',
            'staged_postimage_sha256': authored[live]['sha256'] if live in authored else None,
        } for live in order],
    }
    put(WORK, 'technical-proof-bindings.json', encode(tech))
    report = {
        'schema_version': 1, 'stage_assignment': ASSIGNMENT, 'baseline': BASELINE,
        'task': 'TASK-20261115-13533EC8', 'execution': frozen['execution'], 'generation': 2,
        'writer': frozen['manager'], 'protected_task_at_release': protected, 'protected_task_revision': 979,
        'approved_plan': frozen['plan'], 'approved_trd': frozen['trd'],
        'selected_targets': selected, 'selected_limits': stage['limits'],
        'runtime_live_path': manifest_path, 'runtime_preimage': runtime_preimage,
        'actual_runtime_build_required': True, 'proof_archive': ARCHIVE,
        'selected_input_fixture': stage['input_manifest'], 'staged_inventory': reference(stage_path),
        'isolated_owner_receipt': reference(owner_path),
        'isolated_positive_receipt': reference(root / '_fixture_evidence/continuity.json'),
        'isolated_negative_receipt': reference(root / '_fixture_evidence/negative-controls.json'),
        'collaboration_provider_profiles_sha256': stage['collaboration_provider_profiles_sha256'],
        'technical_proof_bindings': reference(WORK / 'technical-proof-bindings.json'),
        'preserved_capacity_assets': stage['preserved_capacity_assets'],
        'independent_live_readback': 'Required after installed coupled closure and before dependent family decisions.',
        'owner_route': [
            'Review the exact source, retained preimages and staged postimages under current Director authority.',
            'Reopen the current canonical Task, roster, authoritative guarded provider and exact protection scopes.',
            'Use the existing guarded repair and same-intent recovery for the paired Task provider files.',
            'Renew the collaboration installation receipt and exact compatibility pins through their reviewed owners.',
            'Run the strict local App build and actual runtime publisher. Archive its real manifest pre/postimages.',
            'Report the actual six installed/reviewed/retained tuples and complete the independent live proof.',
            'Reopen the original current work admissions and protected local publications through their owners.',
        ],
        'protected_project_evidence': {
            'prior_family_live_readback': {
                'path': f'{WORK.parents[1].relative_to(PROJECT).as_posix()}/director/capacity-family-cutover/live-readback.json',
                'sha256': 'c35f399126f4c5258c407691d7b3d4334ed526a78f0883a99ffa9b7793b42853',
            },
            'reviewed_final_contract': {
                'path': f'{WORK.parents[1].relative_to(PROJECT).as_posix()}/manager/g2-family-final-capacity-contract.md',
                'sha256': '6aa13a53917f60201c18b5651cb36bb5ad24f7c2000d499a5849844cd892b58b',
            },
        },
    }
    put(WORK, 'owner-handoff.json', encode(report))
    preservation = {
        'source_inventory': stage['input_manifest'], 'verified_source_files': stage['input_file_count'],
        'verified_staged_files': len(stage['isolated_files']), 'verified_private_owner_files': len(stage['app']['private_files']),
        'verified_untouched_owner_run_files': len(stage['isolated_files']) - 1,
        'recovered_mirror_task': reference(root / frozen['task']['path'], direct=False),
        'live_release_task': protected, 'untouched_orchestration_spans': stage['orchestration_scope'],
        'archived_operands': [row['retained_path'] for row in tech['operands_in_order']],
        'budget': stage['bound_budget'], 'near_limit_recovery': owner['recovery']['combined'],
    }
    require(preservation['recovered_mirror_task']['sha256'] == owner['recovered_state']['sha256'],
            'The exact recovered mirror state differs.')
    put(WORK, 'preservation-readback.json', encode(preservation))
    checks = [reference(path) for path in (
        stage_path, owner_path, root / '_fixture_evidence/continuity.json',
        root / '_fixture_evidence/negative-controls.json', WORK / f'owner-{run}.sb',
        WORK / 'preservation-readback.json', WORK / 'technical-proof-bindings.json', WORK / 'owner-handoff.json',
        *[WORK / name for name in RUN_FILES],
    )]
    result = {
        'result_id': 'edition-final-capacity-stager-g2-result', 'assignment_id': ASSIGNMENT,
        'acceptance_id': None, 'baseline': BASELINE, 'round': 1,
        'artifact_ids': ['edition-final-capacity-stager-g2-report'],
        'changes': [row['staged'] for row in selected],
        'checks': checks + board,
        'limitations': [
            'The isolated owner used fixture native observations, historical response metadata and an App manifest marker.',
            'Two test iterations used the wrong expected refusal codes. The final run used separate archive digest and size controls '
            'and checked the exact closed-field diagnostic.',
            'The Director cutover, actual App runtime manifest, independent live technical proof and original current work readbacks '
            'remain separate gates.',
        ],
    }
    put(WORK, 'result.json', encode(result))
    print(json.dumps({name: reference(WORK / name) for name in (
        'result.json', 'owner-handoff.json', 'technical-proof-bindings.json', 'preservation-readback.json',
        'staged-adoption-r2.json', f'owner-{run}.json')}, sort_keys=True))


if __name__ == '__main__':
    main()
