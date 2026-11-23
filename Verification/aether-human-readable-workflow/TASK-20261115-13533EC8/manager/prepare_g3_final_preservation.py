"""Reserve one final preservation worker after actual local delivery and regression."""
from stat import S_IMODE

from compact_g2_exact_read_fit import checked, remove_redundant_paths
from coordinate_g3 import DELEGATION, policy as current_policy
from coordinate_g2 import *
from prepare_g3_final_regression import latest
from prepare_g3_native_builds import HEALTH


SID = 'FAMILY-FINAL-PRESERVATION'
AID = 'family-final-preservation'
REGRESSION = 'FAMILY-FOCUSED-REGRESSION'
PUBLICATION = 'FAMILY-LOCAL-PUBLICATION'
STATUS = 'docs/physics-status-and-capabilities.md'
VERIFY = 'Verification/aether-human-readable-workflow/final/verification'
AUDIT = 'Verification/aether-human-readable-workflow/final/requirement-audit'
PRESERVATION = 'Verification/aether-human-readable-workflow/final/preservation'
PILOT = 'Research/Problems/observer-rest-projector/migration-v2/research-manifest-v3.json'
OLD_PILOT = 'Research/Problems/observer-rest-projector/migration-v2/research-manifest.json'


def main():
    roster, worksheet_file, path_scope_file = sys.argv[1:]
    task = current()
    state = task['orchestration']
    scope = worker_area(AID)
    manager_reads = state['assignments'][MANAGER]['fit']['reads']
    plan, trd = DELEGATION['approved_plan'], DELEGATION['approved_requirements']
    step, = (row for row in read(plan['path'])['tasks'] if row['task_id'] == 'TASK-026')
    assert step['dependencies'] == ['TASK-025']
    regression = latest(state, REGRESSION)
    publication = latest(state, PUBLICATION)
    publication_readback = ref(HERE / 'g3-family-local-publication-owner-read.json')
    assert publication_readback in publication['inspection']
    delivery = read(publication_readback['path'])
    assert delivery['actual_pointer'] == ref('Research/manuscript-family.json')
    assert len(delivery['installed_pdfs']) == 12
    assert delivery['installed_owner']['publication_state'] == 'published'
    assert delivery['installed_owner']['pending'] is None
    worksheet = ref(checked(worksheet_file, manager_reads))
    prior = read(worksheet['path'])
    assert (prior['plan'], prior['trd'], prior['through']) == (plan, trd, 'TASK-025')
    assert len(prior['observations']) == 75
    worksheet_evidence = {}
    for observation in prior['observations']:
        for item in observation['evidence']:
            path = checked(item['path'], [*manager_reads, VERIFY])
            assert ref(path) == item
            worksheet_evidence[path.as_posix()] = item
    approved = ref(AREA / 'director/g3-final-preservation-director-scope.json')
    assert approved['sha256'] == 'afc473e76ef1a4a50d527f36e29f84a7a9c4577b53976914cabc439c90719407'
    permission = read(approved['path'])
    assert (permission['issuer'], permission['task'], permission['manager']) == ('/root', TASK, ACTOR)
    assert (permission['plan'], permission['execution'], permission['generation']) == (plan, EXECUTION, GENERATION)
    assert permission['selected_returned_output_roots'] == [VERIFY, AUDIT, PRESERVATION]
    archive = permission['initial_governance_preflight']
    assert ref(archive['path']) == archive
    original = read(archive['path'])
    old_paths = [row['path'] for row in permission['exact_preservation_read_leaves']]
    assert len(old_paths) == 7
    assert [row for row in original['governance_records'] if row['path'] in old_paths] == permission['exact_preservation_read_leaves']
    for item in original['governance_records']:
        path = checked(item['path'], [*manager_reads, *old_paths])
        with path.open('rb') as stream:
            observed = hashlib.file_digest(stream, 'sha256').hexdigest()
        info = path.stat()
        assert (observed, info.st_size, S_IMODE(info.st_mode)) == (item['sha256'], item['bytes'], item['mode'])
    older_permission = permission['prior_authority']
    assert ref(older_permission['path']) == older_permission
    installation = permission['selected_current_installation']
    historical = permission['preserved_historical_installation']
    installed_paths = [installation['path'], historical['path']]
    assert all(ref(item['path']) == item for item in (installation, historical))
    assert all(S_IMODE(Path(name).stat().st_mode) == 0o600 for name in installed_paths)
    assert historical['sha256'] == read(older_permission['path'])['selected_current_installation']['sha256']
    provider_sources = [permission['current_provider_installation'], permission['current_app_readback']]
    assert all(ref(checked(item['path'], manager_reads)) == item for item in provider_sources)
    assert read(provider_sources[0]['path'])['collaboration_record'] == installation
    historical_scopes = [older_permission]
    for label in ('installed', 'closeout'):
        exact = ref(HERE / f'g2-final-preservation-director-{label}-selection.json')
        selection = read(exact['path'])
        assert selection['original_scope'] == older_permission
        for old in selection['exact_operands'][1:]:
            path = checked(old['ref']['path'], manager_reads)
            assert ref(path) == old['ref'] and path.stat().st_size == old['bytes']
            assert S_IMODE(path.stat().st_mode) == old['mode']
            installed_paths.append(old['ref']['path'])
        historical_scopes.append(exact)
    retained_metadata = ref(AREA / 'director/g3-family-publication-retained-metadata-reads.json')
    assert retained_metadata['sha256'] == '531d51c7dfde8c601d1a03965478f7122360d3b0ff83b6981c1ac950e4b2dfb5'
    retained = read(retained_metadata['path'])
    exact_retained_docs = [row['reference'] for row in retained['formal_coverage']] + [retained['overlap_correspondence_review']]
    metadata_paths = [item['path'] for item in exact_retained_docs]
    for item in exact_retained_docs:
        path = checked(item['path'], metadata_paths)
        assert ref(path)['sha256'] == item['sha256'] and path.stat().st_size == item['bytes']
    installed_scope = approved
    status, = (row for row in original['documentation_preimages'] if row['file']['path'] == STATUS)
    assert ref(STATUS) == status['file'] and ref(status['archive']['path']) == status['archive']
    assert S_IMODE(Path(STATUS).stat().st_mode) == status['mode']
    path_scope = ref(checked(path_scope_file, manager_reads))
    assert set(read(path_scope['path'])) == {'exact', 'prefixes', 'basis'}
    inventory = artifact('g2-inventory-report')
    protected = ref(HERE / 'g2-final-protected-operands-frozen.json')
    protected_set = read(protected['path'])
    assert (protected_set['task'], protected_set['plan'], protected_set['trd']) == (TASK, plan, trd)
    assert inventory in protected_set['frozen_sources']
    operator = ref(HERE / 'update_g2_final_physics_status.py')
    selected = write(HERE / 'g3-final-preservation-operands.json', {
        'plan': plan, 'trd': trd, 'family': delivery['actual_pointer'], 'pilot': ref(PILOT),
        'previous_pilot': ref(OLD_PILOT), 'archival_guide': delivery['archival_guide'],
        'publication_observation': publication_readback, 'regression': regression['inspection'],
        'worksheet': worksheet, 'status_preimage': status['archive'], 'status_mode': status['mode'],
        'governance_archive': archive, 'closed_path_scope': path_scope,
        'original_inventory': inventory, 'frozen_protection': protected,
        'director_scope': approved, 'current_installation': installation,
        'historical_installation': historical, 'current_consumer_readbacks': provider_sources,
        'director_retained_metadata_scope': retained_metadata,
        'director_current_installation_scope': installed_scope,
        'director_historical_installation_scopes': historical_scopes,
        'outputs': {'requirement_audit': AUDIT, 'preservation': PRESERVATION},
    })
    notice = current_policy(SID, {AID: scope}, 'integration',
                    'Return the attributable post-implementation requirement audit and preservation comparison or its exact unresolved gate.')
    inputs = [plan, trd, notice, selected, publication_readback, worksheet, approved, retained_metadata, *historical_scopes, operator, protected,
              ref(HERE / 'g2-final-preservation-audit-format.md'), ref(HERE / 'g3-final-preservation-audit-format.md')]
    publisher = state['assignments']['family-local-publisher']
    assert publisher['state'] == 'completed' and publisher['observations']
    writes = [str(scope), AUDIT, PRESERVATION, STATUS]
    read_candidates = [
        *publisher['fit']['reads'], *writes, *old_paths, *installed_paths, *metadata_paths,
        'control_records/physics', 'Policies', 'Roles', str(TASK_PATH),
        'README.md', PILOT, OLD_PILOT,
        str(worker_area('baseline-worker')), *[item['path'] for item in inputs],
        *[item['path'] for item in regression['inspection']],
        *worksheet_evidence,
        *[item['path'] for item in provider_sources],
        archive['path'], status['archive']['path'], inventory['path'], path_scope['path'],
        str(HERE / 'g3-boards' / SID / 'collaboration'),
    ]
    allowed = [*manager_reads, *publisher['fit']['reads'], *old_paths, *installed_paths, *metadata_paths,
               VERIFY, AUDIT, PRESERVATION]
    reads = remove_redundant_paths(read_candidates)
    for path in reads:
        checked(path, allowed)
    assert len(reads) < 500
    baseline = {
        'objective': step['action'], 'requirements': ['PLAN-20261115-1065D00E r2 / TASK-026', *step['requirement_ids']],
        'inputs': inputs, 'dependencies': [REGRESSION, PUBLICATION], 'criteria': step['acceptance_criteria'],
        'category': 'generic', 'rationale': 'One distinct audit worker closes the scoped status documentation and post-evidence preservation comparison.',
        'reads': reads, 'writes': writes,
        'protected': ['Tasks', 'Roles', 'TRDs', 'Implementation_Plans', 'control_records', 'MEMORY', 'tools/physics',
                      '.agents/skills', 'tests/physics', 'Research', 'aether-flow-ontology', 'README.md'],
        'authority': 'Update only the approved current reading and evidence sections in the exact status document, then return the scoped final post-evidence audit. No lifecycle change.',
        'implementation_required': True,
        'deliverable': 'Current 26-requirement and 26-step bidirectional audit, all 78 verification observations, scoped post-evidence preservation, and the updated local status guidance.',
        'stop': 'Return direct final evidence or its first unresolved material gate. Preserve all old editions, protected bytes and separately owned records.',
        'slots': [{'slot': 'preservation', 'function': 'worker', 'solver_slot': None,
                   'perspective': 'Distinct evidence and documentation inspection after actual release and regression'}],
    }
    if SID not in state['subtasks']:
        event('subtask.define', 'g3-family-final-preservation-defined', {'subtask_id': SID, 'baseline': baseline},
              'Defined the final current audit and bounded status-document update.',
              'Reserve one distinct preservation worker with the exact scoped evidence.', [selected['path']])
    else:
        assert state['subtasks'][SID]['baseline'] == baseline
    fit = {key: baseline[key] for key in ('objective', 'writes', 'authority', 'deliverable', 'stop', 'rationale')}
    fit.update(reads=[*reads, baseline_ref(SID)['path']],
               capabilities=['Current evidence reconciliation and exact scoped documentation and preservation'],
               tools=['exec_command', 'send_message'], skills=['collaborate', 'communication'],
               risk='Keep the post-evidence audit attributable and preserve formal, external and lifecycle boundaries.')
    reserve(SID, AID, 'preservation', 'documentation-curator', fit, roster, health_path=HEALTH)
    print(json.dumps({'assignment': AID, 'subtask': SID, 'operands': selected, 'read_scopes': len(fit['reads'])}), flush=True)


if __name__ == '__main__':
    main()
