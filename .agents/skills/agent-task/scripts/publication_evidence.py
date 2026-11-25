"""Reopen the selected family predecessor after its approved local release."""

from contextlib import contextmanager
from contextvars import ContextVar
from pathlib import Path
import re


_TASK = 'TASK-20261115-13533EC8'
_AID = 'family-local-publisher'
_SID = 'FAMILY-LOCAL-PUBLICATION'
_MANAGER = 'HUMAN-READABLE-MANAGER-G3'
_WRITER = '/root/human_readable_manager_g3'
_MANAGER_AREA = f'Verification/aether-human-readable-workflow/{_TASK}/manager'
_RETAINED_READER = _MANAGER_AREA + '/g3-publication-preimage-compatibility-r3249/readers-publication'
_ADMISSION_READ = ContextVar('completed_publication_admission_read', default=None)
APPROVED_PLAN = {
    'path': 'Implementation_Plans/Plan_aether-flow-human-readable-research-workflow_2026-11-15_1065D00E/plan.json',
    'sha256': '7819dc02118576c85e5737911baaadfb045c4535fba425ed6af3a9e70c4cc4ac',
}
_WRITING_PREIMAGES = 'Verification/aether-writing-guidance/manager/preimages'

_GUIDANCE_PREIMAGES = 'Verification/agent-markdown/PLAN-20261123-84176AB6/preimages/'
# Archived exact inputs of the selected completed publication Task.
_GUIDANCE_REBINDS = frozenset({
    ('Policies/physics-publication.md',
     '4dbb29ded56ea95c7714c77a259a3217cf77522b6fb1f1de66193121bf551597'),
    ('.agents/skills/communication-physics-writing/references/lean-typst-publication.md',
     '33940d01e09ead383f83c9c2354becc503bcf473d9cb0c3c962f3369d0f4ada4'),
    ('docs/physics-builds-and-recovery.md',
     '7f29ebe93848503146061e9ed7b7e462df2c1138e4e5e43f04c0444659aa4c8f'),
    ('docs/physics-research-records.md',
     '8d5dcc73b0d0ae89f5c22d24e8a8371f3aaba7a54d9cc3ca23c500f105ebbb42'),
})
# Exact evidence from earlier approvals that later editorial and reader changes
# replaced. Current manuscript and publication files are outside this selection.
_RETAINED_INPUTS = {
    ('AGENTS.md', '9d390b0129b1fea65c7dd69b459704bd90a74184cb69b8f43ae1d5cffbcecbb3'): _RETAINED_READER,
    ('ROLE.md', '8d7c10f78e4de18ba8cfeaed6e9235a01d2f68f96f4fce180d3582ec07129cd0'): _RETAINED_READER,
    ('SOUL.md', '3aa4841fa9f2dc177beabaebd341368d797d224cce3bb18b3fd494f34fa473b2'): _RETAINED_READER,
    ('README.md', '35f6174f9bfb96360fa742f860bb80c521d572bddf4b901a874be962b5e035b8'): _WRITING_PREIMAGES,
    ('docs/physics-workflow.md', '07f397ffe820f2abb3bca7d126b44120df5430f805727b26d382733693f412f1'): _RETAINED_READER,
    ('.agents/skills/communication/SKILL.md', '254c44865e4fca303c0810846b6b90a5de85fd406c045feba809cc1c0861a43e'): _WRITING_PREIMAGES,
    ('tools/physics/edition_publication.py', 'c3848d5c1d79ec415f49642859edae79aa36be69dae943186abd1043569b19c9'): _RETAINED_READER,
    ('tools/physics/edition_review.py', '814e4394778a68f1a2308f44e1f572822b2ea6b81574b58cc67327020b495ef7'): _RETAINED_READER,
    ('tests/physics/test_edition_publication.py', '32016fe97ae999ec2a0b65cf43fe1652dc39573989618ab54c9944c823399493'): _RETAINED_READER,
}
_APPROVAL = 'g3-family-local-release-approved'
_APPROVAL_SOURCE = _MANAGER_AREA + '/g3-family-local-release-approval.json'
_PREIMAGE = {
    'path': 'Research/manuscript-family.json',
    'sha256': 'f889af8143febfb4508de9225152c2b9541dba11ca8e6ac45539ecba771eb4c1',
}
_ARCHIVE = {**_PREIMAGE, 'path': _MANAGER_AREA + '/g2-task011-preimages/manuscript-family.json'}
_SELECTION = {
    'path': f'Verification/aether-human-readable-workflow/{_TASK}/director/g3-family-publication-retained-metadata-reads.json',
    'sha256': '531d51c7dfde8c601d1a03965478f7122360d3b0ff83b6981c1ac950e4b2dfb5',
}
_BASELINES = {
    'EDITION-CAPACITY-FAMILY-R5-FINDINGS-G3': '7f8f4f8f7bece9fc2fbb316a90c38ac8ca6efc82fe43f180e3f8b813e4a44ede',
    'EDITION-CAPACITY-LAYOUT-PAGE-BREAK-G3': '182775b5dc3a6e7875f19b3005cda58919d77c4274e6583e232846bebde8690f',
    'EDITION-CAPACITY-ROUND-EIGHT-SCIENCE-G3': '456b3cc5a065c9d7c273cd11e5f5887ad5896b601234b67bf0fb7bb7d3fb9708',
    'EDITION-CAPACITY-ROUND-SEVEN-SCIENCE-G3': 'f1a29f2a3f1f0eda96b091ea43329860244c98838086abf723c71a59cafebe53',
    'EDITION-CAPACITY-ROUND-SIX-SCIENCE-G3': 'a9451f41741f589264a926c4990e7aa41d4b330e50eef5c704aff0a72e317e25',
    'EDITION-CAPACITY-SEQUENCE-ATTRIBUTION-G3': '8302f8b69c2ea52612de3617dde79da2708493180072ba09a80b0bfddb5235b7',
    'FAMILY-R5-REVIEW-SOURCE-CORRECTION-G3': '4330f4b1ab0932e63ec96fc550c9fb3bec8cd8fd3633f38c82954c3b0d9cf7cd',
    'FAMILY-SEQUENCE-ATTRIBUTION-SOURCE-G3': '03f40a3e1290a14e64886c27a99504ee2dc48331b24430b3f775ff6976c003e5',
}
_INSPECTED_RESULT = 'family-sequence-attribution-author-g3-result'
_WORKS = (
    'aether-flow-ontology', 'aether-flow-consistency', 'aether-flow-dynamics',
    'aether-flow-exact-closure-flagship-article', 'aether-flow-exact-closure-note',
    'aether-flow-exact-closure-sequence-overview', 'aether-flow-foundations',
    'aether-flow-geometry', 'aether-flow-relativistic-recovery',
)
_PARTS = 4 + len(_WORKS) - 1
_OFFER = ('publication_id', 'owner', 'baseline', 'round', 'target', 'expected_pointer',
          'family_candidate', 'release_set', 'aliases')
_LIMIT = 250_000


def checkpoints(check, asset_set, request, *, kind, integer, require, record, read, decode, keys, text, limit):
    """Read the contiguous immutable journal selected by its actual current head."""
    base = f"{check.scope}/publications/{request['publication_id']}"
    journal = asset_set['journal']
    latest = kind(check.owned_json(journal), 'publication_checkpoint',
                  'request owner sequence previous phase unit preimage postimage observation')
    last = latest['sequence']
    integer(last, 1)
    require(journal['path'] == f'{base}/journal-{last:08d}.json',
            'Publication evidence does not select the exact immutable latest journal record.')
    head_path = f'{base}/head.json'
    head = kind(record(check.root, {'path': head_path}), 'publication_head', 'request latest')
    require(head['request'] == asset_set['request'] and head['latest'] == journal,
            'Publication journal head has a different request or observed leaf.')
    previous = None
    for sequence in range(1, last + 1):
        check.current()
        path = f'{base}/journal-{sequence:08d}.json'
        raw, checksum, _ = read(check.root, path, limit=limit, capture=True)
        leaf = kind(decode(raw), 'publication_checkpoint',
                    'request owner sequence previous phase unit preimage postimage observation')
        integer(leaf['sequence'], 1)
        require(leaf['sequence'] == sequence and leaf['previous'] == previous
                and leaf['request'] == asset_set['request'] and leaf['owner'] == check.binding,
                'Publication journal has a gap or differs from the exact request and owner.')
        keys(leaf['unit'], ('operation', 'position'))
        text(leaf['unit']['operation'])
        integer(leaf['unit']['position'])
        check.owned_json(leaf['observation'])
        previous = {'path': path, 'sha256': checksum}
        yield leaf
    require(previous == journal and record(check.root, {'path': head_path}) == head,
            'Publication journal advanced or changed during inspection.')


def _receipt_ref(root, path, read):
    _, digest, _ = read(root, path, limit=_LIMIT)
    return {'path': path, 'sha256': digest}


def _approved_offer(task, orchestration, root, folder, evidence, record, kind, require):
    artifact = evidence(orchestration, _APPROVAL, folder)
    require((artifact['assignment_id'], artifact['generation']) == (_MANAGER, 3),
            'The retained family predecessor lacks the current Manager approval.')
    origins = [event for event in orchestration['events'] if event['kind'] == 'artifact.register'
               and event['data']['artifact_id'] == _APPROVAL]
    require(len(origins) == 1 and (origins[0]['actor'], origins[0]['execution_id'], origins[0]['generation'])
            == (_WRITER, orchestration['execution_id'], 3)
            and origins[0]['data']['source_path'] == _APPROVAL_SOURCE
            and origins[0]['data']['assignment_id'] == _MANAGER
            and origins[0]['revision'] <= task['revision'],
            'The retained family predecessor has a different approval origin.')
    source = {'path': _APPROVAL_SOURCE, 'sha256': artifact['sha256']}
    approval = kind(record(root, source), 'edition_publication_approval', ' '.join(_OFFER), version=1)
    require(type(approval['round']) is int
            and approval['target'] == _PREIMAGE['path']
            and approval['expected_pointer'] == {**_PREIMAGE, 'mode': 0o644}
            and isinstance(approval['publication_id'], str)
            and re.fullmatch('[0-9a-f]{32}', approval['publication_id']),
            'The selected publication approval does not authorize this exact family replacement.')
    return source, approval, origins[0]['revision']


def _pointer_leaf(check, leaf, request, approved, operation, kind, require):
    prepared = operation == 'prepare_pointer'
    phase = 'pointer_prepared' if prepared else 'pointer_committed'
    unit = {'operation': operation, 'position': 0}
    preimage = approved['expected_pointer']
    postimage = {'path': _PREIMAGE['path'], 'sha256': approved['family_candidate']['sha256'], 'mode': 0o644}
    require(type(leaf['unit']['position']) is int
            and (leaf['phase'], leaf['unit'], leaf['preimage'], leaf['postimage'], leaf['request'], leaf['owner'])
            == (phase, unit, preimage, postimage, request, check.binding),
            'The selected publication journal does not establish the approved pointer operation.')
    expected = {'schema_version': 1, 'kind': 'edition_publication_observation', 'request': request,
                'phase': phase, 'unit': unit, 'file': preimage if prepared else postimage}
    observation = kind(check.owned_json(leaf['observation']), 'edition_publication_observation',
                       'request phase unit file', version=1)
    require(observation == expected and type(observation['unit']['position']) is int,
            'The selected publication journal lacks the exact pointer observation.')


def _selection_steps():
    yield 'prepared', 'prepare', 0
    for position in range(1, _PARTS + 1):
        yield 'installing', 'prepare_part', position
        yield 'installing', 'install_part', position
    for position in range(1, len(_WORKS) + 1):
        for item in ('descriptor', 'locator'):
            yield 'installing', f'prepare_{item}', position
            yield 'installing', f'install_{item}', position
    yield 'pointer_prepared', 'prepare_pointer', 0
    yield 'pointer_committed', 'commit_pointer', 0
    for position in range(_PARTS + 1, _PARTS + len(_WORKS) + 1):
        yield 'synchronizing_aliases', 'prepare_alias', position
        yield 'synchronizing_aliases', 'sync_alias', position
    yield 'published', 'finish', 0


def _read_pointer_boundary(check, base, request, approved, publication, read, journal, kind, require):
    head_path = f'{base}/head.json'
    require((check.root / head_path).is_file(), 'The selected publication has no bound journal head.')
    head = kind(check.owned_json(_receipt_ref(check.root, head_path, read)), 'publication_head', 'request latest')
    require(head['request'] == request,
            'The selected publication has no bound journal head.')
    latest = check.owned_json(head['latest'])
    steps = list(_selection_steps())
    require(type(latest['sequence']) is int and 0 < latest['sequence'] <= len(steps),
            'The selected publication journal exceeds the bounded nine-work release.')
    operands = {'request': request, 'owner_record': approved['family_candidate'], 'journal': head['latest']}
    leaves = list(journal(check, operands, publication))
    observed = [(leaf['phase'], leaf['unit']['operation'], leaf['unit']['position']) for leaf in leaves]
    require(observed == steps[:latest['sequence']],
            'The selected publication journal does not follow the approved family operation order.')
    pointer = [leaf for leaf in leaves if leaf['unit']['operation'] in ('prepare_pointer', 'commit_pointer')]
    require(len(pointer) in (1, 2), 'The selected publication journal has no unique pointer transition.')
    prepared, *commits = pointer
    _pointer_leaf(check, prepared, request, approved, 'prepare_pointer', kind, require)
    if commits:
        committed, = commits
        require(committed['sequence'] == prepared['sequence'] + 1,
                'The selected publication journal does not commit its prepared pointer.')
        _pointer_leaf(check, committed, request, approved, 'commit_pointer', kind, require)
    else:
        require(latest == prepared, 'The selected publication still has no resolved pointer boundary.')
        # The installed publisher may have replaced the pointer before recording its commit.
        following = f'{base}/journal-{prepared["sequence"] + 1:08d}.json'
        if (check.root / following).exists() or (check.root / following).is_symlink():
            gap = kind(check.owned_json(_receipt_ref(check.root, following, read)), 'publication_checkpoint',
                       'request owner sequence previous phase unit preimage postimage observation')
            require(type(gap['sequence']) is int and (gap['sequence'], gap['previous'])
                    == (prepared['sequence'] + 1, head['latest']),
                    'The pending pointer commit does not extend the exact journal head.')
            _pointer_leaf(check, gap, request, approved, 'commit_pointer', kind, require)


def references(values, task, orchestration, subtask, root, folder, result=None, *,
               selected, policy_ref, checker, evidence, record, read, publication_request, journal,
               kind, require, plan, successor=None):
    if plan in values and selected(task, orchestration, root, folder):
        # A retained dependency keeps its original active Task state. Its
        # approved plan can be reopened under the exact completed successor.
        approval_task, approval_state = task, orchestration
        if successor is not None and selected(successor, successor['orchestration'], root, folder):
            approval_task, approval_state = successor, successor['orchestration']
        approved = approved_plan_ref(plan, approval_task, approval_state, 'result')
        if approved != plan:
            read(root, approved['path'], limit=_LIMIT, expected=approved['sha256'])
            values = [approved if value == plan else value for value in values]

    baseline = _BASELINES.get(subtask)
    if (baseline is None or _PREIMAGE not in values or result not in (None, _INSPECTED_RESULT)
            or (result is not None and subtask != 'FAMILY-SEQUENCE-ATTRIBUTION-SOURCE-G3')
            or orchestration['subtasks'][subtask]['digest'] != baseline
            or (orchestration['generation'], orchestration['manager_id'], orchestration['writer'])
            != (3, _MANAGER, _WRITER) or not selected(task, orchestration, root, folder)
            or _APPROVAL not in orchestration['artifacts']):
        return values
    _, digest, _ = read(root, _PREIMAGE['path'], limit=_LIMIT)
    if digest == _PREIMAGE['sha256']:
        return values

    approval_ref, offer, approval_revision = _approved_offer(
        task, orchestration, root, folder, evidence, record, kind, require)
    candidate = offer['family_candidate']
    require(digest == candidate['sha256'], 'The current family pointer differs from the approved successor.')
    publisher = orchestration['assignments'].get(_AID)
    require(publisher is not None and publisher['subtask_id'] == _SID,
            'The approved family replacement has no exact current publisher.')
    policy = policy_ref(orchestration, publisher, root, folder)
    require(policy is not None, 'The approved family replacement has no current publication policy.')
    purpose = 'observation' if orchestration['stage'] in ('stopping', 'stopped') else 'result'
    check = checker(task, orchestration, publisher, root, folder, policy, purpose)
    require(check.policy['operation'] == 'publication' and offer['owner'] == check.binding,
            'The approved family replacement selects a different publisher.')
    base = f"{check.scope}/publications/{offer['publication_id']}"
    require(candidate['path'] == f'{base}/family-pointer-candidate.json',
            'The approved family replacement selects a different candidate location.')
    request = _receipt_ref(root, f'{base}/publication-request.json', read)
    publication = publication_request(check, {'request': request, 'owner_record': candidate},
                                      approval_revision=approval_revision)
    require(all(publication[name] == offer[name] for name in _OFFER)
            and publication['internal_acceptance'] == approval_ref
            and publication['owner_admission']['path'] == f'{base}/admission.json',
            'The accepted publisher request differs from the exact current Manager approval.')
    selection = check.input_json(_SELECTION)
    require((selection['task'], selection['execution'], selection['generation'], selection['manager'])
            == (_TASK, orchestration['execution_id'], 3, _WRITER)
            and selection['retained_source_family'] == {**_ARCHIVE, 'bytes': 42745},
            'The approved family replacement lacks the selected immutable predecessor.')
    staged = check.owned_json(candidate)
    documents = staged.get('documents')
    require(type(staged.get('schema_version')) is int
            and (staged.get('schema_version'), staged.get('kind'), staged.get('previous_family'), staged.get('publication_id'))
            == (3, 'family', _ARCHIVE, offer['publication_id'])
            and isinstance(documents, list) and all(isinstance(item, dict) for item in documents)
            and tuple(item.get('document_id') for item in documents) == _WORKS,
            'The approved family replacement changes its selected immutable predecessor or membership.')
    check.input_evidence(_ARCHIVE)
    read(root, _ARCHIVE['path'], limit=_LIMIT, expected=_ARCHIVE['sha256'], size=42745, mode=0o644)
    _read_pointer_boundary(check, base, request, offer, publication, read, journal, kind, require)
    read(root, _PREIMAGE['path'], limit=_LIMIT, expected=candidate['sha256'], mode=0o644)
    check.current()
    return [_ARCHIVE if value == _PREIMAGE else value for value in values]


def retained_reader(task, orchestration, purpose):
    """Select the frozen authority tree for a completed publication read."""
    if (purpose == 'result' and task.get('task_id') == _TASK
            and task.get('status') == 'completed' and orchestration.get('stage') == 'finished'):
        return _RETAINED_READER
    return None


def approved_plan_ref(plan, task, orchestration, purpose):
    """Use the frozen approval for reads of the completed execution."""
    folder = retained_reader(task, orchestration, purpose)
    if folder is not None:
        return {**plan, 'path': f"{folder}/{plan['path']}"}
    return plan


@contextmanager
def read_admissions(task, root, folder, *, selected):
    """Carry the completed Task and checked dependencies through one read."""
    if not selected or retained_reader(task, task['orchestration'], 'result') is None:
        yield
        return
    previous = _ADMISSION_READ.get()
    if previous is not None and previous[0] is task and previous[1:3] == (root, folder):
        yield
        return
    token = _ADMISSION_READ.set((task, root, folder, {}))
    try:
        yield
    finally:
        _ADMISSION_READ.reset(token)


def subtask_checks(task, root, folder, *, exact, retained):
    """Reuse successful traversal for the exact completed task or its predecessor."""
    read = _ADMISSION_READ.get()
    if (not exact or read is None or read[1:3] != (root, folder)
            or (read[0] is not task and not retained)):
        return {}, set()
    # Keep the task alive alongside its memoized traversal for this read.
    _, completed, active = read[3].setdefault(id(task), (task, {}, set()))
    return completed, active


def work_scope_plan(plan, task, orchestration, assignment, root, folder, purpose, *, require):
    selected = _ADMISSION_READ.get()
    if purpose in ('write', 'result') and selected is not None and selected[1:3] == (root, folder):
        completed = selected[0]
        if task is not completed:
            admission_history(completed, task, assignment['assignment_id'], require=require)
        return approved_plan_ref(plan, completed, completed['orchestration'], 'result')
    return approved_plan_ref(plan, task, orchestration, purpose)


def evidence_path(ref, root):
    selected = _ADMISSION_READ.get()
    path = ref['path']
    if selected is not None and selected[1] == root:
        if (path, ref['sha256']) in _GUIDANCE_REBINDS:
            return _GUIDANCE_PREIMAGES + ref['sha256']
        archive = _RETAINED_INPUTS.get((path, ref['sha256']))
        if ref == APPROVED_PLAN or re.fullmatch(r'Roles/[^/]+/(AGENTS|ROLE)\.md', path):
            archive = _RETAINED_READER
        if archive is not None:
            return f'{archive}/{path}'
    return path


def role_reader(task, root, purpose):
    selected = _ADMISSION_READ.get()
    if (purpose == 'result' and selected is not None and selected[1] == root
            and task.get('task_id') == selected[0]['task_id']):
        task = selected[0]
    return retained_reader(task, task['orchestration'], purpose)


def admission_history(current, saved, assignment_id, *, require):
    """Bind a captured admission to the same canonical event and actor history."""
    saved_o, current_o = saved['orchestration'], current['orchestration']
    saved_events, current_events = saved_o['events'], current_o['events']
    require(saved['task_id'] == current['task_id'] == _TASK
            and 0 < saved['revision'] <= current['revision']
            and saved_events and saved_events[-1]['revision'] <= saved['revision']
            and len(saved_events) <= len(current_events)
            and all(old == live for old, live in zip(saved_events, current_events)),
            'Captured edition admission is detached from the canonical Task event history.')
    for aid in (assignment_id, saved_o['manager_id']):
        old = saved_o['assignments'].get(aid)
        live = current_o['assignments'].get(aid)
        require(old is not None and live is not None
                and all(old[k] == live[k] for k in ('native_id', 'native_receipt', 'role_reads',
                                                   'baseline', 'round', 'role', 'fit', 'context', 'generation')),
                'Captured edition admission changes a canonical native, role, or input binding.')
