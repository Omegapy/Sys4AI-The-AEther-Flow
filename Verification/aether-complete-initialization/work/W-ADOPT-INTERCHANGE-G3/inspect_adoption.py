"""Bounded evidence inspection; writes only this assignment's inspection report."""
from pathlib import Path
import datetime
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
from ontology_core import canonical_bytes
from ontology_limits import limits
from ontology_standards import _prepare, _select_export


def read(path):
    return json.loads((ROOT / path).read_text())


def digest(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def ref(path):
    return {'path': path, 'sha256': digest(path)}


def checkref(value):
    actual = digest(value['path'])
    return {**value, 'actual_sha256': actual, 'matches': actual == value['sha256']}


prefix = 'Verification/aether-complete-initialization/'
prior = read(prefix + 'manager/g3/interchange-prior-subtask.json')
old_path = prefix + 'work/W-INTERCHANGE-G2/result.json'
old = read(old_path)
summary_path = prefix + 'manager/g3/standards-interchange-summary.json'
summary = read(summary_path)
original_refs = [checkref(r) for r in old['evidence']]
files = [checkref({'path': r['path'], 'sha256': r['sha256']}) for r in old['files_changed']]
current_refs = [checkref(summary[k]) for k in ('export', 'source', 'manifest', 'current_stage', 'preserved_prior_durable_draft')]
export = read(summary['export']['path'])
stage = read(summary['current_stage']['path'])
manifest = read(summary['manifest']['path'])
old_draft = read(summary['preserved_prior_durable_draft']['path'])
context_path = prefix + 'work/W-ADOPT-INTERCHANGE-G3/current-context-inspection.json'
current = read(context_path)
cfg, payload, project = _prepare(ROOT)
bound = limits(cfg['limits'])
available = {r['@id']: r for r in payload['records']}
selected = [available[k] for k in summary['selected_records']]
_select_export(payload, project, summary['selected_records'])
quads = stage['quads']
quad_set = {canonical_bytes(q) for q in quads}
source_checks = [checkref(v) for r in selected for v in r['sources']]
relation_checks = []
for record in selected:
    if record['kind'] == 'relation':
        quad = [record['subject'], record['predicate'], record['object'], manifest['graph_names']['asserted']]
        relation_checks.append({'record_id': record['@id'], 'quad': quad, 'present': canonical_bytes(quad) in quad_set})
semantic = hashlib.sha256(canonical_bytes(quads)).hexdigest()
content_hash = hashlib.sha256(export['content'].encode()).hexdigest()
content = (ROOT / summary['source']['path']).read_bytes()
checks = {
    'original_result_identity': digest(old_path) == 'dde59a2a89363063877ccd7deed156da2f249219307b5441817b02744daf563f',
    'bound_summary_identity': digest(summary_path) == '3dac493061313184cf31b981a9e7ae4f6f9a5ef142ae74230ff61efb5358888b',
    'seven_delivered_files_match': len(files) == 7 and all(x['matches'] for x in files),
    'original_evidence_artifacts_match': all(x['matches'] for x in original_refs),
    'current_summary_artifacts_match': all(x['matches'] for x in current_refs),
    'current_sources_match': all(x['matches'] for x in source_checks),
    'selected_records_approved_asserted': all(r['lifecycle'] == 'approved' and r['fact_kind'] == 'asserted' for r in selected),
    'manifest_equals_export_manifest': manifest == export['manifest'],
    'source_equals_export_content': content == export['content'].encode(),
    'content_hash_exact': content_hash == manifest['content_sha256'] == stage['content_sha256'] == summary['source']['sha256'],
    'semantic_72_quads_exact': len(quads) == 72 and semantic == manifest['semantic_sha256'] == stage['semantic_sha256'] == summary['semantic_sha256'],
    'selection_equals_current_preparation': payload['record_selection'] == manifest['record_selection'] == stage['export_selection']['record_selection'],
    'complete_selected_relation_semantics': len(relation_checks) == 1 and all(x['present'] for x in relation_checks),
    'selected_prov_sources_present': all(any(q[0] == r['@id'] and q[1] == 'http://www.w3.org/ns/prov#wasDerivedFrom' for q in quads) for r in selected),
    'export_current': current['export']['status'] == 'current' and current['export']['complete'] is True,
    'stage_current': current['stage']['status'] == 'current' and current['stage']['complete'] is True,
    'standards_ready': current['standards_health']['status'] == 'ready' and current['standards_health']['enabled'] is True,
    'stage_unapproved': stage['status'] == 'staged' and stage['complete'] is True and stage['approved'] is False and stage['proposal_kind'] == 'rdf-import' and stage['export_selection']['authority'] is False,
    'only_derived_projection_conflicts': len(stage['namespace_conflicts']) == 3 and all(x['graph'] == manifest['graph_names']['derived'] and x['predicate'] == 'http://www.w3.org/ns/prov#wasGeneratedBy' for x in stage['namespace_conflicts']),
    'retained_draft_unapproved': old_draft['approved'] is False,
    'export_within_existing_output_bound': len(canonical_bytes(export)) <= bound['output_bytes'],
    'stage_within_existing_output_bound': len(canonical_bytes(stage)) <= bound['output_bytes'],
}
fixture = read(prefix + 'work/W-INTERCHANGE-G2/fixture-certification-result.json')
old_fp = fixture['fingerprint']
new_fp = current['standards_health']['fingerprint']
differences = {k: {'historical': old_fp.get(k), 'current': new_fp.get(k)} for k in old_fp if old_fp.get(k) != new_fp.get(k)}
criterion_evidence = [
    'All seven source/test/reference bytes match original delivered hashes. Code and retained test23/24 show selection/rejection/full-default behavior. Current manager selection equals re-prepared selected IDs, exact current sources and explicit excluded scope; relation triple and PROV sources reopened.',
    'Manager final three-record JSON-LD export, manifest and 72 imported quads match exact content and semantic hashes, remain within unchanged output bound, and are current by direct read-only freshness. Stage remains rdf-import approved:false/authority:false; original durable draft remains unchanged historical evidence.',
    'Original exact seven-file diff, frozen file hashes, six plus one actual-backend test logs and pin-impact report reopened; no new test run. Current standards health confirms matching worker files. Root integration/certification and guard qualification remain manager-owned and separate.',
]
inspection = {
    'schema_version': 1,
    'assignment_id': 'W-ADOPT-INTERCHANGE-G3',
    'task_id': 'TASK-20261003-F0EBF352',
    'execution_id': 'EXEC-AETHER-COMPLETE-20261003',
    'generation': 3,
    'native_id': '/root/aether_complete_manager_g3/adopt_interchange',
    'observed_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'passed' if all(checks.values()) else 'failed',
    'checks': checks,
    'original_implementation': {
        'result': ref(old_path), 'producer': old['native_id'], 'assignment_id': old['assignment_id'], 'generation': 2,
        'tests_rerun_by_adoption_worker': False, 'evidence_refs': original_refs, 'delivered_files': files,
        'original_final_test_summary': old['checks'],
        'initial_failed_fixture': 'Original six-test attempt had one invalid_canonical rejection because fixture referenced absent dependsOn; original corrected fixture uses broader. Both failed and final successful logs are retained.',
    },
    'current_integration': {
        'summary': ref(summary_path), 'artifacts': current_refs, 'selected_records': selected,
        'selected_source_checks': source_checks, 'selected_relation_checks': relation_checks,
        'quads': len(quads), 'semantic_sha256': semantic, 'content_sha256': content_hash,
        'serialized_bytes': len(content),
        'result_bytes': {'export': len(canonical_bytes(export)), 'stage': len(canonical_bytes(stage))},
        'effective_output_bytes': bound['output_bytes'],
        'stage_worker_observation': stage['worker'], 'stage_versions': stage['versions'],
        'freshness_and_health': ref(context_path),
        'projection_scope': 'Current export uses the final context projection activity. Prior durable draft is exact preserved historical operation evidence; neither old bytes nor its projection activity is claimed to be current.',
        'namespace_conflicts': stage['namespace_conflicts'], 'import_approved': False, 'canonical_publication_claim': False,
    },
    'runtime_provenance': {
        'original_fixture_scope': fixture.get('scope'), 'original_fixture_versions': fixture.get('versions'),
        'original_fixture_certification_checks': fixture['checks'],
        'fingerprint_differences_from_current': differences,
        'interpretation': 'Original seven tests remain the original worker executions on the isolated fixture. Current owner context is established separately by manager export/stage artifacts and read-only freshness/health inspection; no old test is relabeled a generation3 execution.',
    },
    'code_review': [
        {'path': '.agents/skills/ontology/scripts/ontology_standards.py', 'finding': 'Selection validates nonempty unique exact IDs, valid canonical state, approved asserted lifecycle and current sources. Prepared payload replacement and preview/inference expansion fail. Exact selected records/sources are retained, excluded IDs and extension IDs are counted and hashed; context and freshness include selection. Omitted selection retains full export.'},
        {'path': '.agents/skills/ontology/scripts/ontology_backend.py', 'finding': 'Passes prepared record selection only to export serializer; existing confined dispatcher, limits and parse conflict checks are retained.'},
        {'path': '.agents/skills/ontology/scripts/ontology_interchange.py', 'finding': 'Selected record/source metadata and excluded graph scope are added to existing exact content/quad manifests; import carries them as authority:false and approved:false. Existing term preservation, parser security and semantic comparison remain.'},
        {'path': '.agents/skills/ontology/scripts/ontology_advanced_cli.py', 'finding': 'Repeatable --record-id feeds existing API. Destination allowlist, exact overwrite expectation and separate unapproved import owner remain unchanged.'},
        {'path': '.agents/skills/ontology/tests/test_advanced_standards.py', 'finding': 'Historical tests cover all three formats, exact semantics, PROV sources, full default, stale source rejection, invalid selection/preview/prepared replacement rejection, parser/SHACL/inference preservation, and CLI manifest. Inspected without rerunning.'},
    ],
    'criteria': [{'criterion': c, 'disposition': 'supported_current_adoption', 'evidence': e} for c, e in zip(prior['subtask']['baseline']['criteria'], criterion_evidence)],
    'scope': 'Evidence-only inspection; no production, canonical, runtime, configuration, documentation, Task or role mutations. No nested agents, publication, external action or scientific claim.',
    'inspection_attempt_note': 'First in-memory inspection attempt expected output_bytes directly in the empty config override map and stopped with KeyError before writing its report. The completed inspection uses the existing limits resolver; no production or configuration change was made.',
    'limitations': [
        'Current import keeps three derived projection-identity namespace conflicts requiring semantic review if future publication is selected. No asserted conflict or automatic approval is claimed.',
        'Record selection intentionally excludes all unselected records, extension statements and inference; selected relations do not implicitly select endpoint records.',
        'Historical fixture tests are retained at original execution provenance. Only read-only current freshness and standards health were invoked by this adopter.',
        'This bounded result is not main-Task acceptance or project-wide completion.',
    ],
}
(OUT / 'adoption-inspection.json').write_text(json.dumps(inspection, indent=2) + '\n')
print(json.dumps({'status': inspection['status'], 'checks': checks, 'original_evidence_refs': len(original_refs), 'fingerprint_difference_keys': list(differences), 'result_bytes': inspection['current_integration']['result_bytes']}, indent=2))
