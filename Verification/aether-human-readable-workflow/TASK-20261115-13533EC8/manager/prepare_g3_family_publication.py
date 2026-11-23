"""Reserve the family publisher with exact versioned destinations and preimages."""
from hashlib import sha256
import os
from stat import S_IMODE

from compact_g2_exact_read_fit import checked, remove_redundant_paths
from coordinate_g3 import DELEGATION, policy as current_policy, supplemental_proof_reads
from coordinate_g2 import *
from family_source_selection_g2 import delivery_source_stage, verified_family_map
from prepare_g3_native_builds import HEALTH

sys.path.insert(0, str(Path.cwd() / 'tools/physics'))
import edition_publication as publication
import edition_records as ed
import edition_review as review
import native_delivery as native
import records_v2 as legacy


SID, AID = 'FAMILY-LOCAL-PUBLICATION', 'family-local-publisher'
DEPENDENCY = 'FAMILY-PRIVATE-PROMOTION'
roster_file, = sys.argv[1:]
task = current()
state = task['orchestration']
manager = {'task_path': str(TASK_PATH), 'assignment': MANAGER, 'actor': ACTOR,
           'execution': EXECUTION, 'generation': GENERATION}
ledger = review._Ledger(manager)
assert ledger.task == task
verified = ledger.state('verified_current', DEPENDENCY, task, Path.cwd(), ledger.folder)
readback = ref(HERE / 'g3-family-private-promotion-owner-read.json')
assert readback in verified['inspection']
prior = ed._read_ref(readback, ledger.reads)
author_map = verified_family_map(state, delivery_source_stage(state))
selected_source = ed._read_ref(author_map, ledger.reads)
previous = selected_source['predecessor_family']
consent = ref(AREA / 'director/g3-family-publication-retained-metadata-reads.json')
assert consent['sha256'] == '531d51c7dfde8c601d1a03965478f7122360d3b0ff83b6981c1ac950e4b2dfb5'
retained = ed._read_ref(consent, ledger.reads)
assert (retained['status'], retained['issuer'], retained['manager']) == ('confirmed_exact_scope', '/root', ACTOR)
assert (retained['task'], retained['execution'], retained['generation']) == (TASK, EXECUTION, GENERATION)
assert {key: retained['retained_source_family'][key] for key in ('path', 'sha256')} == previous
assert all(ref(item['path']) == item for item in retained['installed_reader_contracts'])
old = ed._read_ref(previous, ledger.reads)
assert old['schema_version'] == 2 and old['root'] == 'aether-flow-ontology'
assert tuple(row['work_id'] for row in prior['rows']) == tuple(legacy.FAMILY_OUTPUTS)
assert [(row['position'], row['work_id']) for row in retained['formal_coverage']] == list(enumerate(legacy.FAMILY_OUTPUTS, 1))
for item in [*[row['reference'] for row in retained['formal_coverage']], retained['overlap_correspondence_review']]:
    path = Path(item['path'])
    assert path.is_file() and path.stat().st_nlink == 1
    assert not any(node.is_symlink() for node in (path, *path.parents))
    assert path.stat().st_size == item['bytes'] and ref(path)['sha256'] == item['sha256']
proof = {row['work_id']: {key: row['reference'][key] for key in ('path', 'sha256')}
         for row in retained['formal_coverage']}
assert {row['document_id']: row['formal_coverage'] for row in old['documents']} == proof
overlap = old['overlap']['correspondence_review']
assert {key: retained['overlap_correspondence_review'][key] for key in ('path', 'sha256')} == overlap
carried = [*proof.values(), overlap]
extra_old_paths = {item['path'] for item in carried}
assert all(not item.startswith('Tasks/Task-full-lean-4-and-typst-migration') or item in extra_old_paths
           for item in (ref['path'] for ref in legacy.refs(old)))
held_family = ref(publication.FAMILY)
pointer_image = {**held_family, 'mode': S_IMODE(Path(publication.FAMILY).stat().st_mode)}
assert held_family['sha256'] == previous['sha256']
predecessor = ref(HERE / 'g2-family-v2-retained-owner-preflight-r532.json')
known = ed._read_ref(predecessor, ledger.reads)
assert known['live_family'] == held_family
archival = ref(Path('aether-flow-ontology/publication/human-readable-r2-g2/task-017/archive/v2/guide.md'))
assert archival['sha256'] == 'c4fea563d6f5081d6e53c29619fb1d88c5c5042f1ccf8c25ee39e609e01a33cb'
identifier = sha256(json.dumps([previous, *[row['accepted'] for row in prior['rows']]],
                              sort_keys=True, separators=(',', ':')).encode()).hexdigest()[:32]
master_guide = Path(old['root']) / 'editions' / f'{identifier}-reading-guide.md'
assert not os.path.lexists(master_guide)
scope = worker_area(AID)
rows, product_paths = [], []
for position, (promoted, row, historical) in enumerate(zip(
        prior['rows'], selected_source['rows'], known['rows'], strict=True), 1):
    work = row['work_id']
    assert promoted['position'] == row['position'] == position
    assert promoted['work_id'] == historical['work_id'] == work
    manifest = ed.read_record(promoted['manifest'], 'edition_manifest', ledger.reads, family='artifact')
    assert manifest['logical_composition'] == row['composition'] and manifest['work_id'] == work
    root = ed.package_root('manuscript', work, manifest['edition_id'])
    assert not os.path.lexists(root)
    alias = historical['current_alias']
    assert alias['path'] == legacy.FAMILY_OUTPUTS[work] and alias == ref(alias['path'])
    assert S_IMODE(Path(alias['path']).stat().st_mode) == historical['retained_mode']
    assert ref(historical['retained_pdf']['path']) == historical['retained_pdf']
    rows.append({'position': position, 'work_id': work, 'accepted': promoted['accepted'],
                 'manifest': promoted['manifest'], 'source': row['entrypoint'], 'composition': row['composition'],
                 'guide': manifest['guide'], 'predecessor': manifest['predecessor_edition'],
                 'alias': alias, 'alias_mode': historical['retained_mode'], 'prior_pdf': historical['retained_pdf'],
                 'package_root': root})
    product_paths.append(root)
ledger.unchanged()
readme_bytes = Path('README.md').read_bytes()
readme_preimage = HERE / 'g3-family-publication-README-preimage.md'
readme = (ref(readme_preimage) if readme_preimage.is_file()
          else native.durable(Path.cwd() / readme_preimage, readme_bytes))
assert readme['sha256'] == sha256(readme_bytes).hexdigest()
selection = write(HERE / 'g3-family-publication-selection.json', {
    'publication_id': identifier, 'family_version': 'native-family-human-readable-r2-g3',
    'source_map': author_map, 'previous_family': previous,
    'expected_pointer': pointer_image, 'promotions': readback, 'prior_inventory': predecessor,
    'archival_guide': archival, 'reading_guide_path': master_guide.as_posix(), 'rows': rows,
    'readme_preimage': readme, 'readme_mode': S_IMODE(Path('README.md').stat().st_mode),
})
asset_id = 'edition-asset-policy-family-local-publication-g3'
asset_path = HERE / (asset_id + '.json')
plan = DELEGATION['approved_plan']
write(asset_path, {'schema_version': 1, 'kind': 'edition_asset_policy', 'project': 'sys4ai-the-aether-flow',
       'plan': plan, 'task_path': str(TASK_PATH), 'task_id': TASK, 'execution': EXECUTION, 'generation': GENERATION,
       'manager_assignment': MANAGER, 'manager_actor': ACTOR, 'subtask': SID,
       'operation': 'publication', 'allowed_roles': ['physics-delivery-engineer']})
if asset_id not in state['artifacts']:
    register(asset_id, MANAGER, asset_path, 'Registered the exact family publication asset policy.',
             'Bind the fixed publication owner and complete current local destinations.')
notice = current_policy(SID, {AID: scope}, 'integration',
                'Return the exact complete local release, current journal and preservation checks, or the first concrete owner refusal.')
operator = ref(HERE / 'operate_g2_family_publication.py')
step, = [row for row in read(plan['path'])['tasks'] if row['task_id'] == 'TASK-024']
inputs = [plan, notice, artifact(asset_id), selection, operator, consent, readme,
          ref(HERE / 'update_g2_family_readme.py'),
          ref(worker_area('edition-publication-owner-worker') / 'operator-handoff.md'),
          *[row['accepted'] for row in rows]]
promotion = state['assignments']['family-private-promoter']
assert promotion['state'] == 'completed' and promotion['observations']
writes = [str(scope), publication.FAMILY, *(row['alias']['path'] for row in rows),
          *product_paths, master_guide.as_posix(), 'README.md',
          'Verification/aether-human-readable-workflow/family/publication']
approved_paths = [*ledger.reads, *supplemental_proof_reads(), *extra_old_paths,
                  'Verification/aether-human-readable-workflow/family/publication']
private_index_reads = {row['ref']['path'] for row in prior['approved_delivery_indexes']}
retained_promotion_reads = [path for path in promotion['fit']['reads'] if path not in private_index_reads]
reads = remove_redundant_paths([
    *retained_promotion_reads, *writes, *[item['path'] for item in inputs],
    previous['path'], archival['path'], readback['path'], predecessor['path'], author_map['path'],
    *[item['path'] for item in legacy.refs(old)],
    *[row['predecessor']['path'] for row in rows],
    *[row['prior_pdf']['path'] for row in rows],
    str(HERE / 'g3-boards' / SID / 'collaboration'), str(HERE / 'g3-family-local-release-approval.json'),
])
assert all(checked(path, approved_paths) for path in reads)
baseline = {
    'objective': step['action'], 'requirements': ['PLAN-20261115-1065D00E r2 / TASK-024', *step['requirement_ids']],
    'inputs': inputs, 'dependencies': [DEPENDENCY], 'criteria': step['acceptance_criteria'],
    'category': 'generic', 'rationale': 'One distinct publisher owns the reviewed complete local pointer, exact outputs and recovery journal.',
    'reads': reads, 'writes': writes,
    'protected': ['Tasks', 'Roles', 'TRDs', 'Implementation_Plans', 'MEMORY', 'control_records',
                  'tools/physics', '.agents/skills', 'Policies', previous['path'], archival['path']],
    'authority': 'Prepare the exact private offer and guide. Await manager release approval of that exact offer before using the installed publish owner. Update only the exact reading paragraph of the root README after successful release.',
    'implementation_required': True,
    'deliverable': 'The terminal nine-work shared owner release, durable previous complete edition and guide, current local README link, and exact journal and artifact receipts.',
    'stop': 'Return the observed terminal state or the first exact refusal with its unchanged or recoverable pointer state.',
    'slots': [{'slot': 'publisher', 'function': 'worker', 'solver_slot': None,
               'perspective': 'Distinct local publication owner and terminal edition readback'}],
}
if SID not in current()['orchestration']['subtasks']:
    event('subtask.define', 'g3-family-local-publication-defined', {'subtask_id': SID, 'baseline': baseline},
          'Defined the sole exact complete family publisher after current private promotion.',
          'Reserve the scoped native publisher to prepare the exact offer.', [selection['path']])
fit = {key: baseline[key] for key in ('objective', 'writes', 'deliverable', 'authority', 'stop', 'rationale')}
fit.update(reads=[*reads, baseline_ref(SID)['path']],
           capabilities=['Exact current local release and predecessor readback'],
           tools=['exec_command', 'send_message'], skills=['collaborate', 'communication'],
           risk='Preserve exact local pointer modes, pending interruption state and all unaffected files.')
assert len(fit['reads']) <= 500
reserve(SID, AID, 'publisher', 'physics-delivery-engineer', fit, roster_file, health_path=HEALTH)
print(json.dumps({'assignment': AID, 'subtask': SID, 'selection': selection,
                  'read_scopes': len(fit['reads'])}), flush=True)
