"""Inspect and approve one exact proposed local family release."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict
import os
import re
from stat import S_IMODE
from types import SimpleNamespace

from coordinate_g3 import owner as current_owner
from inspect_g2_stage import *

sys.path.insert(0, str(Path.cwd() / 'tools/physics'))
import edition_publication as publication
import edition_records as ed
import edition_review as review
import records_v2 as legacy


SID, AID = 'FAMILY-LOCAL-PUBLICATION', 'family-local-publisher'


def inspect_release_member(payload):
    assert ref(TASK_PATH) == payload['task']
    ledger = review._Ledger(payload['binding'])
    view = SimpleNamespace(ledger=ledger, reads=ledger.reads, writes=set(ledger.actor['fit']['writes']))
    checked = publication.Release.member(view, payload['release_row'], payload['document'],
                                         payload['selected_descriptor'], True)
    ledger.unchanged()
    assert ref(TASK_PATH) == payload['task']
    return {'operands': payload, 'member': asdict(checked)}


def read_release_member(item):
    payload, path = item
    if path.is_file():
        checked = read(path)
    else:
        result = subprocess.run([sys.executable, '-B', __file__, '--read-release-member'],
                                input=json.dumps(payload), capture_output=True, text=True)
        assert result.returncode == 0, (payload['release_row']['work_id'], result.returncode, result.stderr)
        checked = json.loads(result.stdout)
        if result.stderr:
            checked['stderr'] = result.stderr
        write(path, checked)
    assert checked['operands'] == payload
    return publication.Member(**checked['member']), ref(path)


def member_document(document):
    return {key: document[key] for key in ('composition', 'predecessor_edition')}


def read_settled_descriptor(position, descriptor_sha, task_sha):
    """Check one settled private descriptor before the publisher assembles the offer."""
    task = current_owner.current()
    task_ref = ref(TASK_PATH)
    assert task_ref['sha256'] == task_sha
    actor = task['orchestration']['assignments'][AID]
    assert actor['state'] == 'active' and actor['role_reads'] and actor['subtask_id'] == SID
    binding = {'task_path': str(TASK_PATH), 'assignment': AID, 'actor': actor['native_id'],
               'execution': EXECUTION, 'generation': GENERATION}
    ledger = review._Ledger(binding)
    assert ledger.task == task
    selection = ref(HERE / 'g3-family-publication-selection.json')
    assert selection in actor['context']
    selected = ed._read_ref(selection, ledger.reads)['rows'][position - 1]
    assert selected['position'] == position and selected['accepted'] in actor['context']
    accepted = ed.read_record(selected['accepted'], 'accepted_edition', ledger.reads)
    work = selected['work_id']
    descriptor_path = worker_area(AID) / 'descriptors' / work / accepted['edition_id'] / 'edition.json'
    descriptor = ref(descriptor_path)
    assert descriptor['sha256'] == descriptor_sha and owned_file(descriptor, AID)
    release_row = {'position': position, 'work_id': work, 'accepted_edition': selected['accepted'],
                   'expected_installed_descriptor': descriptor, 'predecessor_edition': selected['predecessor']}
    document = member_document({'composition': selected['composition'],
                                'predecessor_edition': selected['predecessor']})
    installed = {'path': selected['package_root'] + '/edition.json', 'sha256': descriptor_sha}
    payload = {'task': task_ref, 'binding': binding, 'release_row': release_row,
               'document': document, 'selected_descriptor': installed}
    output = HERE / 'g3-r9-family-offer-readback' / f"r{task['revision']}" / f'{position:02d}.json'
    member, receipt = read_release_member((payload, output))
    assert member.descriptor_ref == descriptor and member.accepted_ref == selected['accepted']
    return {'position': position, 'work_id': work, 'manager_readback': receipt}


if sys.argv[1:] == ['--read-release-member']:
    print(json.dumps(inspect_release_member(json.load(sys.stdin))), flush=True)
    raise SystemExit(0)
if sys.argv[1:2] == ['--read-settled-descriptor']:
    position, descriptor_sha, task_sha = sys.argv[2:]
    assert 1 <= int(position) <= 9
    print(json.dumps(read_settled_descriptor(int(position), descriptor_sha, task_sha)), flush=True)
    raise SystemExit(0)


proposal_path, expected_sha = sys.argv[1:]
proposal = ref(proposal_path)
assert proposal['sha256'] == expected_sha and owned_file(proposal, AID)
body = read(proposal_path)
assert set(body) == {'schema_version', 'kind', 'selection', 'owner_admission', 'offer'}
assert body['schema_version'] == 1 and body['kind'] == 'family_publication_proposal'
offer = body['offer']
assert set(offer) == set(publication.RELEASE_FIELDS)

task = current_owner.current()
state = task['orchestration']
publisher = state['assignments'][AID]
assert publisher['state'] == 'active' and publisher['role_reads'] and publisher['subtask_id'] == SID
binding = {'task_path': str(TASK_PATH), 'assignment': AID, 'actor': publisher['native_id'],
           'execution': EXECUTION, 'generation': GENERATION}
ledger = review._Ledger(binding)
assert ledger.task == task and offer['owner'] == binding
assert (offer['baseline'], offer['round']) == (publisher['baseline'], publisher['round'])
scope = worker_area(AID)
assert ledger.stage(publication.STEPS[publication.FAMILY]) == Path.cwd() / scope
selection = ref(HERE / 'g3-family-publication-selection.json')
assert body['selection'] == selection and selection in publisher['context']
selected = ed._read_ref(selection, ledger.reads)
assert (offer['publication_id'], offer['expected_pointer'], offer['target']) == (
    selected['publication_id'], selected['expected_pointer'], publication.FAMILY)
folder = scope / 'publications' / selected['publication_id']
assert body['owner_admission']['path'] == str(folder / 'admission.json')
saved = ledger.historical(binding, body['owner_admission'])
assert saved['revision'] == task['revision'] and not os.path.lexists(folder / 'head.json')
for key in ('family_candidate', 'release_set', 'aliases'):
    assert owned_file(offer[key], AID)
publication._exact(ledger, offer['expected_pointer'])

value = ed.read_record(offer['family_candidate'], 'family', ledger.reads, family='research')
assert value['publication_id'] == offer['publication_id'] and value['previous_family'] == selected['previous_family']
assert value['reading_guide']['path'] == selected['reading_guide_path']
documents = publication._selected_documents(value, publication.FAMILY)
current_editions = {work: row['current_edition'] for work, row in documents.items()}
view = SimpleNamespace(ledger=ledger, reads=ledger.reads, writes=set(publisher['fit']['writes']),
                       request=offer, value=value, subject=offer['family_candidate'],
                       documents=documents, selections=current_editions, members={})
snapshot, old, previous = publication._previous(view)
assert snapshot == selected['previous_family']
assert [row['document_id'] for row in old['documents']] == list(legacy.FAMILY_OUTPUTS)
assert [row['work_id'] for row in selected['rows']] == list(legacy.FAMILY_OUTPUTS)
same_fields = ('formal_coverage', 'scientific_status', 'task_status', 'distribution_status',
               'original_source', 'original_pdf', 'original_pdf_status', 'role', 'audience', 'role_source')
assert all(all(documents[work][key] == previous[work][key] for key in same_fields) for work in documents)
assert value['version'] == selected['family_version'] and value['version'] != old['version']
assert all(value[key] == old[key] for key in ('family_id', 'role', 'root', 'conventions',
                                             'overlap', 'bibliography_evidence'))

release_set = publication._rows(offer['release_set'], proposal, (str(scope),), 'release', offer['family_candidate'])
alias_set = publication._rows(offer['aliases'], proposal, (str(scope),), 'alias', offer['family_candidate'])
selection_rows = list(zip(selected['rows'], release_set, alias_set, strict=True))
member_reads = []
task_ref = ref(TASK_PATH)
trace = HERE / 'g3-r9-family-offer-readback' / f"r{task['revision']}"
for position, (chosen, released, alias) in enumerate(selection_rows, 1):
    work = chosen['work_id']
    assert chosen['position'] == released['position'] == alias['position'] == position
    assert released['work_id'] == alias['work_id'] == work
    assert released['accepted_edition'] == chosen['accepted']
    assert released['predecessor_edition'] == chosen['predecessor']
    assert alias['path'] == legacy.FAMILY_OUTPUTS[work] == chosen['alias']['path']
    assert alias['expected_sha256'] == chosen['alias']['sha256']
    assert (alias['predecessor_pdf'], alias['mode']) == (chosen['prior_pdf'], chosen['alias_mode'])
    document = documents[work]
    assert document['entrypoint'] == chosen['source'] and document['composition'] == chosen['composition']
    member_reads.append(({'task': task_ref, 'binding': binding, 'release_row': released,
                          'document': member_document(document),
                          'selected_descriptor': current_editions[work]}, trace / f'{position:02d}.json'))

with ThreadPoolExecutor(max_workers=4) as readers:
    observed_members = list(readers.map(read_release_member, member_reads))
observations = []
for position, ((chosen, released, alias), (member, receipt)) in enumerate(
        zip(selection_rows, observed_members, strict=True), 1):
    work = chosen['work_id']
    document = documents[work]
    view.members[work] = member
    assert member.manifest_ref == chosen['manifest'] and member.descriptor['package_root'] == chosen['package_root']
    assert member.descriptor['reading_guide'] == chosen['guide']
    assert not os.path.lexists(chosen['package_root'])
    explanation = ed.read_record(member.manifest['explanation'], 'explanation', ledger.reads, family='research')
    assert document['correspondence'] == [explanation['correspondence'], member.accepted['fidelity']]
    publication._retained(ledger, publication.FAMILY, work, chosen['predecessor'], previous[work], snapshot, alias)
    parts = list(member.parts(ledger.reads))
    assert parts and alias['candidate_pdf'] in (parts[0][0]['pdf'], parts[0][1])
    for part, staged in parts:
        current_pdf = publication._image(ledger, staged['path'], pdf=True, size=part['bytes'])
        assert current_pdf['sha256'] == staged['sha256'] == part['pdf']['sha256']
    observations.append({'position': position, 'work_id': work, 'descriptor': released['expected_installed_descriptor'],
                         'parts': [part for part, _ in parts], 'alias': alias, 'manager_readback': receipt})
assert len(observations) == 9
publication._family_content(view, previous)

guide = Path(value['reading_guide']['path'])
assert ref(guide) == value['reading_guide'] and S_IMODE(guide.stat().st_mode) == 0o644
guide_text = guide.read_text()
assert 'legacy comprehensive PDF opens Part 1' in guide_text
local_links = [os.path.normpath(guide.parent / raw) for raw in re.findall(r'\[[^\]\n]+\]\(([^)\n]+)\)', guide_text)]
installed_pdfs = [part['pdf']['path'] for member in observations for part in member['parts']]
assert [link for link in local_links if link in installed_pdfs] == installed_pdfs
assert selected['archival_guide']['path'] in local_links
assert all(Path(link).is_file() or link in installed_pdfs for link in local_links)
assert all(ref(row['guide']['path']) == row['guide'] and row['guide']['path'] in local_links for row in selected['rows'])
assert ref('README.md')['sha256'] == selected['readme_preimage']['sha256']
assert all(ref(item['path']) == item for item in (selected['archival_guide'], selected['readme_preimage']))
board_ref, material = selected_board(SID, 'before-g3-family-local-release-approval')
assert not material
ledger.unchanged()
publication._exact(ledger, offer['expected_pointer'])
assert current() == task
compatibility = ledger.orch._publication_evidence
predecessor_ref = {key: offer['expected_pointer'][key] for key in ('path', 'sha256')}
assert predecessor_ref == compatibility._PREIMAGE and snapshot == compatibility._ARCHIVE
baselines = {sid: version['digest'] for sid, version in ledger.o['subtasks'].items()
             if predecessor_ref in version['baseline']['inputs']}
assert baselines == compatibility._BASELINES
prior_inspections = {sid: version['verified'][-1]['result_id']
                     for sid, version in ledger.o['subtasks'].items()
                     if version['verified'] and predecessor_ref in version['verified'][-1]['inspection']}
assert prior_inspections == {'FAMILY-SEQUENCE-ATTRIBUTION-SOURCE-G3': compatibility._INSPECTED_RESULT}

approval = write(HERE / 'g3-family-local-release-approval.json', {
    'schema_version': 1, 'kind': 'edition_publication_approval', **offer})
report = write(HERE / 'g3-family-local-release-approval-inspection.json', {
    'revision': task['revision'], 'task': ref(TASK_PATH), 'selected_offer': proposal, 'approval': approval,
    'admission': body['owner_admission'], 'selection': selection, 'observations': observations,
    'previous_family': snapshot, 'reading_guide': value['reading_guide'], 'guide_links': local_links,
    'board': board_ref, 'retained_pointer_evidence': {'baselines': baselines, 'inspections': prior_inspections},
})
register('g3-family-local-release-approved', MANAGER, approval['path'],
         'Approved the exact independently inspected nine-work family offer.',
         'Use the one sealed request and verify the actual terminal local pointer and recovery journal.')
print(json.dumps({'approval': approval, 'inspection': report, 'current_revision': current()['revision']}), flush=True)
