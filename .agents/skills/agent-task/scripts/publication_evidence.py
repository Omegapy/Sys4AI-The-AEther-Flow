"""Verify retained publication evidence and independently approved project research PDFs."""

from contextlib import contextmanager
from contextvars import ContextVar
from pathlib import Path
import os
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


@contextmanager
def open_publication_file(root, raw, need):
    path = Path(raw)
    need(not path.is_absolute() and path.parts and '..' not in path.parts and path.as_posix() == raw
         and '\\' not in raw and not any(ord(char) < 32 for char in raw),
         'ORCH_PATH', 'Expected a confined publication evidence path.')
    directory = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    fd = os.open(root, directory)
    try:
        for part in path.parts[:-1]:
            need(part in os.listdir(fd), 'ORCH_PATH', 'Publication path casing differs from the current file.')
            child = os.open(part, directory, dir_fd=fd)
            os.close(fd)
            fd = child
        need(path.name in os.listdir(fd), 'ORCH_PATH', 'Publication path casing differs from the current file.')
        child = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
        os.close(fd)
        fd = child
        yield fd
    finally:
        os.close(fd)


def file_identity(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_nlink, info.st_mode,
            info.st_mtime_ns, info.st_ctime_ns)


_RESEARCH_PDF_BYTES = 2_000_000
_ARTICLE_ID = r'[a-z0-9][a-z0-9-]{0,79}'
_RESEARCH_PDF_PATH = re.compile(rf'Research/Problems/({_ARTICLE_ID})/(.+\.pdf)\Z')
_VERSIONED_DELIVERY = re.compile(rf'delivery-{_ARTICLE_ID}\.json\Z')


def verified_delivery_results(orchestration):
    """Reopen only results selected by the latest verification of a current subtask."""
    return tuple(orchestration['results'].get(verified['result_id'])
                 for subtask in orchestration['subtasks'].values()
                 for verified in subtask['verified'][-1:]
                 if verified.get('baseline') == subtask['digest'] and verified.get('round') == subtask['round'])


def _within(path, scope):
    child, parent = Path(path), Path(scope)
    return (not child.is_absolute() and not parent.is_absolute() and '..' not in child.parts
            and '..' not in parent.parts and child.as_posix() == path and parent.as_posix() == scope
            and child != parent and child.is_relative_to(parent))


def _grants(assignment, path):
    return any(path == grant or _within(path, grant) for grant in assignment['fit']['writes'])


def _reviewed_pdf(report, digest):
    """Match the article under review. Earlier reports use different primary-subject fields."""
    subjects = []
    for name in ('current_article', 'public_article', 'exact_article'):
        if isinstance(report.get(name), dict) and 'pdf' in report[name]:
            subjects.append(report[name]['pdf'])
    for name in ('article', 'paper', 'pdf', 'article_pdf', 'paper_pdf', 'current_pdf',
                 'current_public_pdf', 'public_current_pdf'):
        if isinstance(report.get(name), dict) and ('path' in report[name] or 'sha256' in report[name]):
            subjects.append(report[name])
    return bool(subjects) and all(isinstance(subject, dict) and set(subject) == {'path', 'sha256'}
                                  and isinstance(subject['path'], str) and subject['path'].endswith('.pdf')
                                  and subject['sha256'] == digest for subject in subjects)


def _nonpassing_disposition(value):
    negatives = ('reject', 'rejected', 'fail', 'failed', 'incomplete', 'unresolved', 'pending', 'withdrawn',
                 'superseded', 'revise', 'changes needed', 'changes requested', 'changes required',
                 'needs changes', 'not accepted', 'not approved', 'not passed')
    pending = [value]
    while pending:
        item = pending.pop()
        if isinstance(item, dict):
            pending.extend(item[key] for key in ('status', 'decision', 'verdict') if key in item)
        elif item is False:
            return True
        elif isinstance(item, str):
            label = ' '.join(item.casefold().replace('_', ' ').replace('-', ' ').split())
            if any(label == word or label.startswith((word + ':', word + '.', word + ',')) for word in negatives):
                return True
    return False


def _research_delivery(ref, release, task, o, folder, root, result, slug, *, record, read, need, receipt, hash_json):
    def require(condition, message):
        need(condition, 'ORCH_RESEARCH_PDF', message)

    def exact(value):
        require(isinstance(value, dict) and set(value) == {'path', 'sha256'}
                and isinstance(value['path'], str) and isinstance(value['sha256'], str)
                and re.fullmatch('[0-9a-f]{64}', value['sha256']), 'Expected an exact research evidence reference.')
        return value

    def metadata(value):
        return record(root, exact(value), limit=_LIMIT)

    def current_bytes(value):
        exact(value)
        read(root, value['path'], limit=_LIMIT, expected=value['sha256'])

    def owner_event(kind):
        for event in o['events']:
            if (event['kind'] == kind and event['actor'] == o['writer']
                    and event['execution_id'] == o['execution_id'] and event['generation'] == o['generation']):
                original = {k: event[k] for k in ('event_id', 'actor', 'execution_id', 'generation', 'kind', 'data')}
                require(hash_json(original) == event['sha256'], 'Current manager event digest differs.')
                yield event

    protocol = o.get('native_protocol') or {}
    options = {'version': o.get('version', 1), 'native_protocol': o.get('native_protocol'),
               'session': protocol.get('broker_run_id', protocol.get('session_id'))}

    def participant(assignment):
        actor = assignment['native_id']
        require(isinstance(actor, str) and assignment['generation'] == o['generation']
                and assignment['state'] in ('active', 'completed') and assignment['role_reads']
                and assignment['role_reads']['role_sha256'] == assignment['role']['role_sha256']
                and assignment['role_reads']['agents_sha256'] == assignment['role']['agents_sha256']
                and receipt(assignment['native_receipt'], launch=True,
                            parent=o['bootstrap'] if assignment['function'] == 'manager' else o['writer'],
                            **options) == actor, 'Research participant lacks current native and role admission.')
        return actor

    def completed_returns(assignment):
        for event in owner_event('assignment.observe'):
            data = event['data']
            if (data['assignment_id'] == assignment['assignment_id']
                    and {'receipt': data['receipt'], 'changes': data['changes']} in assignment['observations']
                    and receipt(data['receipt'], subject=assignment['native_id'], **options) == 'completed'):
                yield data['changes']

    def author_returned_article():
        for changes in reversed(tuple(completed_returns(author))):
            if release in changes or (ref in changes and native['record'] in changes):
                return True
            for candidate in changes:
                if not candidate['path'].endswith('.json') or not _grants(author, candidate['path']):
                    continue
                try:
                    handoff = metadata(candidate)
                except (OSError, ValueError):
                    # An earlier native return can describe a superseded draft.
                    continue
                if (handoff.get('binding') == binding and handoff.get('edition') == edition
                        and handoff.get('delivery') == release and handoff.get('pdf') == ref
                        and handoff.get('native_delivery') == native and handoff.get('local_acceptance') == approval_ref):
                    return True
        return False

    def review(section, report_ref, *, technical):
        require(section['status'] == 'passed' and section['edition'] == edition and section['pdf'] == ref
                and not section.get('remaining_material_findings') and not section.get('remaining_material_issues'),
                'Review does not pass this exact edition.')
        actors = [a for a in o['assignments'].values() if a.get('native_id') == section['observer']]
        require(len(actors) == 1, 'Review must select one native assignment.')
        reviewer = actors[0]
        actor = participant(reviewer)
        require(reviewer['function'] in ('worker', 'reviewer', 'senior') and reviewer['state'] == 'completed'
                and _grants(reviewer, exact(report_ref)['path']), 'Review report is outside its independent assignment.')
        require(any(report_ref in changes for changes in completed_returns(reviewer)),
                'Current review report lacks a completed native return in the canonical Task.')
        report = metadata(report_ref)
        attributions = [report] + [report[k] for k in ('binding', 'producer', 'owner', 'assignment')
                                   if isinstance(report.get(k), dict)]
        if isinstance(report.get('owner'), dict) and isinstance(report['owner'].get('binding'), dict):
            attributions.append(report['owner']['binding'])
        expected = {'actor': actor, 'native_actor': actor, 'assignment': reviewer['assignment_id'],
                    'assignment_id': reviewer['assignment_id'], 'task': task['task_id'], 'task_id': task['task_id'],
                    'task_path': binding['task_path'], 'execution': o['execution_id'], 'execution_id': o['execution_id'],
                    'generation': o['generation']}
        require(all(row[key] == value for row in attributions for key, value in expected.items()
                    if key in row and not (key == 'assignment' and isinstance(row[key], dict))),
                'Report attribution differs from its current Task or native participant.')
        passes = ('accepted', 'approved', 'pass', 'passed')
        require(report.get('edition') == edition and _reviewed_pdf(report, ref['sha256'])
                and report.get('passed') is not False and report.get('accepted') is not False
                and ('verdict' not in report or report['verdict'] in passes)
                and ('technical_verdict' not in report or report['technical_verdict'] in passes)
                and ('status' not in report or report['status'] in passes + ('reviewed', 'complete', 'completed',
                                                                             'affected reading complete'))
                and not any(_nonpassing_disposition(report.get(key)) for key in
                            ('decision', 'disposition', 'scientific_disposition', 'scientific_verdict', 'review_state'))
                and not report.get('mandatory_defects') and not report.get('remaining_material_findings')
                and not report.get('remaining_material_issues')
                and (not technical or report.get('verdict', report.get('status')) in passes
                     or ('verdict' not in report and (report.get('passed') is True or report.get('accepted') is True))),
                'The returned report does not support the current paper bytes.')
        return actor

    require(record(root, {'path': 'project.json'}, limit=_LIMIT).get('project_id') == 'sys4ai-the-aether-flow'
            and folder.parent == root / 'Tasks' and folder.name == task['folder_name'] and task['schema_version'] == 2
            and o['stage'] in ('active', 'finished'), 'Research PDF requires its current project and canonical Task.')
    manager = o['assignments'][o['manager_id']]
    author = o['assignments'][result['assignment_id']]
    manager_actor, author_actor = participant(manager), participant(author)
    require(manager['function'] == 'manager' and manager_actor == o['writer'] and author['function'] == 'implementer'
            and author['state'] == 'completed' and _grants(author, ref['path']) and _grants(author, release['path']),
            'Manager or publication author is outside the selected Task grant.')
    subtask = o['subtasks'][author['subtask_id']]
    require(result['baseline'] == author['baseline'] == subtask['digest']
            and result['round'] == author['round'] == subtask['round'], 'Research result no longer has its accepted baseline.')
    binding = {'task_path': (folder.relative_to(root) / 'task.json').as_posix(), 'assignment': author['assignment_id'],
               'actor': author_actor, 'execution': o['execution_id'], 'generation': o['generation']}
    delivery = metadata(release)
    edition = delivery['edition']
    require(delivery['kind'] == 'qualified_local_research_delivery' and delivery['status'] == 'accepted_local_research_draft'
            and delivery['validation_checkpoint'] == 'final_delivery' and delivery['validator_status'] == 'current'
            and delivery.get('article_id', slug) == slug and isinstance(edition, str) and edition.strip()
            and delivery['binding'] == binding and delivery['pdf'] == exact(ref)
            and delivery.get('unresolved_material_findings', []) == [], 'Canonical article delivery differs from the Task or PDF.')
    science = delivery['scientific_acceptance']
    accepted = o['acceptances'][science['id']]
    synthesis = o['syntheses'][accepted['synthesis_id']]
    current = [e for e in owner_event('acceptance.record')
               if o['assignments'][o['syntheses'][e['data']['synthesis_id']]['assignment_id']]['subtask_id'] == author['subtask_id']]
    require(result['acceptance_id'] == author['acceptance_id'] == science['id'] == accepted['acceptance_id']
            and o['assignments'][synthesis['assignment_id']]['subtask_id'] == author['subtask_id']
            and synthesis['baseline'] == author['baseline'] and synthesis['round'] == author['round']
            and science['inspection'] in accepted['inspection']
            and current and current[-1]['revision'] == science['task_revision'] and current[-1]['data'] == accepted,
            'Scientific acceptance does not match its current owner event.')
    current_bytes(science['inspection'])
    approval_ref = exact(delivery['local_acceptance'])
    inputs = (event['data'] for kind in ('assignment.inputs', 'assignment.reserve') for event in owner_event(kind))
    admitted = approval_ref in author['context'] and any(
        data['assignment_id'] == author['assignment_id'] and approval_ref in data.get('context', []) for data in inputs)
    if not admitted:
        admitted = any(form['result_id'] == result['result_id'] and form['baseline'] == author['baseline']
                       and form['round'] == author['round'] and approval_ref in form['inspection']
                       and any(event['data'] == {'subtask_id': author['subtask_id'], **form}
                               for event in owner_event('subtask.verify')) for form in subtask['verified'][-1:])
    require(_grants(manager, approval_ref['path']) and admitted,
            'The canonical manager has not bound these local approval bytes to the publication result.')
    approval = metadata(approval_ref)
    native = delivery['delivery']
    require(author_returned_article(), 'The native author did not return this publication result.')
    source = exact(delivery['entrypoint'])
    reader, technical = delivery['final_reader'], delivery['final_technical_fidelity']
    require(approval['kind'] == 'local_scientific_article_acceptance' and approval['accepted_local_research_draft'] is True
            and approval['task'] == task['task_id'] and approval['execution'] == o['execution_id']
            and approval['generation'] == o['generation'] and approval['manager'] == manager_actor
            and approval['edition'] == edition and approval['scientific_acceptance'] == accepted['acceptance_id']
            and approval['science_acceptance_inspection'] == science['inspection'] and approval['native_delivery'] == native['record']
            and approval['unresolved_material_findings'] == [] and ref in approval['fixed_edition_core']
            and source in approval['fixed_edition_core'] and _within(source['path'], f'Research/Problems/{slug}')
            and approval['reader_first'] == reader['first_account']
            and approval['reader_current_affected_review'] == reader['affected_recheck']
            and approval['technical_fidelity'] == technical['report'], 'Manager approval does not select the exact reports and paper.')
    current_bytes(source)
    current_bytes(reader['first_account'])
    reader_actor = review(reader, reader['affected_recheck'], technical=False)
    technical_actor = review(technical, technical['report'], technical=True)
    require(len({manager_actor, author_actor, reader_actor, technical_actor}) == 4, 'The four publication participants must be distinct.')
    manifest = metadata(native['manifest'])
    accepted_record = metadata(native['record'])
    scope = manifest['delivery_root']
    pointer_ref = exact(delivery['current_pointer'])
    pointer = metadata(pointer_ref)
    native_pdf = exact(native['pdf'])
    require(set(native) == {'document_id', 'manifest', 'record', 'pdf'}
            and native['document_id'] == slug and native_pdf['sha256'] == ref['sha256']
            and manifest['schema_version'] == 2 and manifest['owner'] == accepted_record['owner'] == binding
            and accepted_record['kind'] == 'native_delivery' and accepted_record['state'] == 'accepted'
            and accepted_record['manifest'] == native['manifest'] and _grants(author, scope)
            and _grants(author, native['manifest']['path']) and _within(native_pdf['path'], scope)
            and _within(native['record']['path'], scope) and pointer_ref['path'] == scope + '/current.json'
            and pointer['state'] == 'current' and pointer['latest_failure'] is None
            and pointer['record'] == native['record'] and pointer['manifest'] == native['manifest'],
            'The accepted native build, current pointer, document and public PDF do not agree.')
    final = approval['current_native_final_check']
    require(final['checkpoint'] == 'final_delivery' and final['status'] == 'current' and final['record'] == native['record'],
            'Manager approval lacks the matching final native check.')
    declarations = [row for row in manifest['documents'] if row['id'] == slug]
    outputs = [row for row in accepted_record['documents'] if row['id'] == slug]
    require(len(declarations) == len(outputs) == 1 and declarations[0]['owner'] == author['assignment_id']
            and declarations[0]['canonical_pdf'] == ref['path'] and native_pdf in outputs[0]['outputs'],
            'Native document does not declare and produce this exact public PDF.')
    for pdf in (native_pdf, ref):
        _, _, identity = read(root, pdf['path'], limit=_RESEARCH_PDF_BYTES, expected=pdf['sha256'], pdf=True)
        require(identity[2] > 0, 'Expected nonempty research PDF bytes.')
    metadata(pointer_ref)
    return True


def approved_research_pdf(ref, root, task, orchestration, folder, results, *, record, read, need, receipt, hash_json):
    """Select a canonical research PDF from its actual result and independently approved native delivery."""
    if root is None or not isinstance(ref, dict) or not isinstance(ref.get('path'), str):
        return False
    match = _RESEARCH_PDF_PATH.fullmatch(ref['path'])
    if not match:
        return False
    article = match.group(1)
    area = Path('Research/Problems') / article
    ordered = sorted((r for r in results if r), key=lambda r: orchestration['assignments'].get(
        r['assignment_id'], {}).get('function') != 'implementer')
    for result in ordered:
        if ref not in result['changes']:
            continue
        changes = [item for item in result['changes'] if isinstance(item, dict) and isinstance(item.get('path'), str)]
        releases = [item for item in changes if item.get('path') == (area / 'delivery.json').as_posix()]
        if not releases:
            releases = [item for item in changes if Path(item['path']).parent == area
                        and _VERSIONED_DELIVERY.fullmatch(Path(item['path']).name)]
        if not releases:
            continue
        need(len(releases) == 1 and sum(item.get('path') == ref['path'] for item in changes) == 1,
             'ORCH_RESEARCH_PDF', 'Ambiguous research PDF or delivery reference.')
        try:
            return _research_delivery(ref, releases[0], task, orchestration, folder, root, result, article,
                                      record=record, read=read, need=need, receipt=receipt, hash_json=hash_json)
        except (KeyError, TypeError, AttributeError, IndexError) as exc:
            need(False, 'ORCH_RESEARCH_PDF', f'Invalid approved research PDF evidence field: {exc}')
    return False
