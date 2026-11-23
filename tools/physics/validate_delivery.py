#!/usr/bin/env python3
"""Version-bound physics delivery checks; no Task or claim-state authority."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
from source_records import ROOT, admitted_scope, retained_scope, local_path, load_json

CHECKPOINTS = ('saved_checkpoint', 'candidate_submission', 'review_handoff', 'final_delivery')
KINDS = ('standalone', 'assembled', 'independent_fragment', 'draft', 'review_note', 'incomplete_note', 'counterexample')
ROLES = ('source', 'fragment', 'macro', 'class', 'bibliography', 'figure', 'code', 'data')
class DeliveryError(ValueError):
    pass

def sha(path):
    value = hashlib.sha256()
    with Path(path).open('rb') as source:
        for chunk in iter(lambda: source.read(65536), b''):
            value.update(chunk)
    return value.hexdigest()

def reference(path):
    p = Path(path)
    return {'path': str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p), 'sha256': sha(p), 'bytes': p.stat().st_size}

def safe_relative(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9_.\-/]+', value):
        raise DeliveryError('path_syntax')
    p = Path(value)
    if p.is_absolute() or any(x in ('', '.', '..') for x in value.split('/')):
        raise DeliveryError('path_escape')
    return p

def check_reference(ref):
    p = Path(ref['path'])
    if not p.is_absolute():
        p = local_path(ROOT / safe_relative(ref['path']), regular=True)
    if not p.is_file() or sha(p) != ref['sha256']:
        raise DeliveryError('dependency_or_output_changed:' + ref['path'])
    if 'bytes' in ref and p.stat().st_size != ref['bytes']:
        raise DeliveryError('size_changed:' + ref['path'])
    return p

def embedded_bibliography(row, logical=None, *, check_hashes=True):
    """Exact declared line bytes, including the source's filecontents boundary."""
    ref = row['source']
    if set(ref) != {'path', 'sha256', 'start_line', 'end_line', 'span_sha256'}:
        raise DeliveryError('generated_span_schema')
    source = local_path(ROOT / safe_relative(ref['path']), regular=True)
    if check_hashes and sha(source) != ref['sha256']:
        raise DeliveryError('generated_source_changed')
    lines = source.read_bytes().splitlines(keepends=True)
    start, end = ref['start_line'], ref['end_line']
    if isinstance(start, bool) or isinstance(end, bool) or not isinstance(start, int) or not isinstance(end, int) or not 2 <= start <= end < len(lines):
        raise DeliveryError('generated_span_bounds')
    content = b''.join(lines[start-1:end])
    if sha_bytes(content) != ref['span_sha256']:
        raise DeliveryError('generated_span_changed')
    before, after = lines[start-2].decode(), lines[end].decode()
    # Only the corpus's actual embedded form is admitted, never an arbitrary slice.
    if before.strip() != r'\begin{filecontents*}[overwrite,noheader]{\jobname.bib}' or after.strip() != r'\end{filecontents*}' or row['path'] != 'document.bib':
        raise DeliveryError('generated_filecontents_boundary')
    return content


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


SUMMARY_FIELDS = ('id', 'kind', 'audience', 'owner', 'source_version', 'expected_pdf',
                  'argument_status', 'scientific_review_refs', 'editorial_review_refs',
                  'sources', 'page_count', 'page_previews', 'bounds_observed')
LEAF_BYTES_MAX = 250000


def relocate_references(value, old, new):
    if isinstance(value, dict):
        if isinstance(value.get('path'), str) and (value['path'] == old or value['path'].startswith(old + '/')):
            value['path'] = new + value['path'][len(old):]
        for child in value.values():
            relocate_references(child, old, new)
    elif isinstance(value, list):
        for child in value:
            relocate_references(child, old, new)


def document_summary(document, detail):
    result = {key: document[key] for key in SUMMARY_FIELDS}
    result['outputs'] = [document['outputs'][0]]
    result['detail'] = detail
    return result


def read_leaf(ref, *, run=False):
    path = local_path(check_reference(ref), regular=True)
    if path.stat().st_size > LEAF_BYTES_MAX:
        raise DeliveryError('bounded_leaf_size')
    value = json.loads(path.read_text())
    old = str(safe_relative(value.pop('stored_job_root')))
    new = str((path.parent.parent if run else path.parent).relative_to(ROOT))
    relocate_references(value, old, new)
    return value


def document_detail(summary):
    if 'detail' not in summary:
        return summary  # Historical full records remain readable by their own gates.
    value = read_leaf(summary['detail'])
    expected = document_summary(value, summary['detail'])
    if any(summary.get(key) != expected[key] for key in expected):
        raise DeliveryError('document_summary_changed')
    for key in ('reused_from', 'prior_owner_admission', 'prior_page_review'):
        if key in summary:
            value[key] = summary[key]
    return value


def inspect_run_records(document, runner_sha256, limits):
    if not document.get('runs'):
        raise DeliveryError('run_measurements_missing')
    for row in document['runs']:
        if 'record' not in row:
            raise DeliveryError('durable_run_receipt_required')
        run = read_leaf(row['record'], run=True)
        if run.get('status') != 'passed' or run.get('exit_code') != 0 or run.get('terminal_reaped_with_wait4') is not True:
            raise DeliveryError('run_not_passed_and_reaped')
        if run.get('source_runner_sha256') != runner_sha256:
            raise DeliveryError('run_runner_changed')
        for key in ('elapsed_seconds', 'peak_rss_bytes', 'staging_and_diagnostics_bytes'):
            if key not in run or row.get(key) != run[key]:
                raise DeliveryError('run_measurement_changed')
        if run['elapsed_seconds'] > limits['total_seconds'] or run['peak_rss_bytes'] > limits['observed_rss_bytes'] or run['staging_and_diagnostics_bytes'] > limits['staging_output_bytes']:
            raise DeliveryError('recorded_resource_excess')
        check_reference(run['stdout']); check_reference(run['stderr'])


def load_delivery_record(path):
    path = local_path(path, regular=True)
    if path.stat().st_size > LEAF_BYTES_MAX:
        raise DeliveryError('bounded_delivery_record')
    value = json.loads(path.read_text())
    if value.get('context') and value.get('state') == 'failed':
        context_path = local_path(check_reference(value['context']), regular=True)
        if context_path.parent != path.parent or context_path.stat().st_size > LEAF_BYTES_MAX:
            raise DeliveryError('failure_context_scope')
        base = json.loads(context_path.read_text())
        documents = []
        for item in value['document_records']:
            detail_path = local_path(check_reference(item['detail']), regular=True)
            if not detail_path.is_relative_to(path.parent / 'documents'):
                raise DeliveryError('failure_document_scope')
            document = read_leaf(item['detail'])
            if document['id'] != item['id']:
                raise DeliveryError('failure_document_identity')
            documents.append(document_summary(document, item['detail']))
        value = {**base, **value, 'documents': documents}
    return value


def validate_review(record, review, candidate_sha256):
    if set(review) != {'candidate_record_sha256', 'reviewer', 'method', 'documents'} or review['candidate_record_sha256'] != candidate_sha256 or not review['reviewer'] or not review['method']:
        raise DeliveryError('layout_review_version')
    if len(review['documents']) != len(record['documents']):
        raise DeliveryError('layout_review_coverage')
    reviewed = {r['id']: r for r in review['documents']}
    if len(reviewed) != len(review['documents']):
        raise DeliveryError('layout_review_duplicate_document')
    for doc in record['documents']:
        r = reviewed.get(doc['id'])
        if not r or r['pdf_sha256'] != doc['outputs'][0]['sha256'] or r['page_preview_sha256'] != [p['sha256'] for p in doc['page_previews']] or r['pages_inspected'] != list(range(1, doc['page_count'] + 1)) or r['material_clipping'] is not False or r['context_sufficient'] is not True or not r['findings']:
            raise DeliveryError('layout_review_failed_or_incomplete')
    return True


def load_manifest(path, binding, *, check_hashes=True, writing=True, admission=None):
    """Read the selected native manifest through its versioned record owner."""
    from source_records import require, safe_relative, task_record
    from validate_research import record_version
    import records_v2 as records

    retained = None if writing else {key: admission[key] for key in ('path', 'sha256')}
    scope = admitted_scope(binding) if writing else retained_scope(binding, retained)
    path = local_path(path, regular=True)
    require(path.is_relative_to(scope), 'manifest_owner_scope')
    value = load_json(path)
    version = record_version(value)
    if version == 1:
        raise DeliveryError('historical_v1_not_active')
    if version == 3:
        from edition_records import load_manifest as load_edition_manifest

        task = task_record(binding, retained)
        reads = task['orchestration']['assignments'][binding['assignment']]['fit']['reads']

        def check_current(_):
            require(admitted_scope(binding) == scope, 'edition_manifest_owner_scope_changed')

        return load_edition_manifest(path, binding, scope=scope, reads=reads,
                                     check_current=check_current if writing else None)
    records.shape(value, 'artifact_manifest', artifact=True)
    require(value['owner'] == binding, 'manifest_schema_or_owner')
    destination = local_path(ROOT / safe_relative(value['delivery_root']))
    require(destination.is_relative_to(scope) and destination != scope, 'delivery_owner_scope')
    task = task_record(binding, retained)
    reads = task['orchestration']['assignments'][binding['assignment']]['fit']['reads']
    # The closed document schema repeats every shared font and dependency.
    # The manifest remains size-bounded. Keep the existing reference cap on
    # exact distinct pairs and let exact_refs reject aliases/versions.
    exact = {(r['path'], r['sha256']): r for r in records.refs(value)}
    records.exact_refs(list(exact.values()), reads)
    roots = [local_path(ROOT / safe_relative(root)) for root in value['research_roots']]
    require(all(path.is_dir() and any(path.is_relative_to(ROOT / grant) for grant in reads) for path in roots),
            'research_inventory_scope')
    ids, outputs, canonical, represented = set(), set(), set(), set()
    formal_requirements = {}
    for doc in value['documents']:
        require(doc['owner'] == binding['assignment'] and doc['id'].casefold() not in ids, 'document_owner_or_collision')
        ids.add(doc['id'].casefold())
        require(str(safe_relative(doc['expected_pdf'])) == f'documents/{doc["id"]}/document.pdf'
                and doc['expected_pdf'].casefold() not in outputs, 'pdf_collision_or_path')
        outputs.add(doc['expected_pdf'].casefold())
        dest = str(safe_relative(doc['canonical_pdf']))
        require(dest.endswith('.pdf') and dest.casefold() not in canonical, 'canonical_pdf_path')
        canonical.add(dest.casefold())
        logical = {}
        for dep in doc['dependencies']:
            name = str(safe_relative(dep['logical_path']))
            require(name.casefold() not in logical, 'dependency_alias')
            logical[name.casefold()] = dep
            require(not name.endswith(('.tex', '.sty', '.cls', '.bbl', '.aux')), 'native_dependency_format')
            represented.add(dep['source']['path'])
        require(doc['entrypoint'].endswith('.typ') and doc['entrypoint'].casefold() in logical and
                logical[doc['entrypoint'].casefold()]['role'] == 'source', 'entrypoint')
        require(all(fragment.casefold() in logical and logical[fragment.casefold()]['role'] == 'include'
                    for fragment in doc['fragments']), 'fragments')
        c = records.composition(doc['composition'], reads)
        require(c['document_id'] == doc['id'] and c['entrypoint'] == logical[doc['entrypoint'].casefold()]['source'],
                'artifact_composition')
        declared = {records.identity(dependency['source']) for dependency in doc['dependencies']}
        require(all(records.identity(r) in declared for r in records.refs(c)), 'composition_dependency_coverage')
        if doc['bibliography']:
            require(all(b.casefold() in logical and logical[b.casefold()]['role'] == 'bibliography'
                        for b in doc['bibliography']['databases']), 'bibliography_dependency')
        for r in doc['formal_evidence']:
            identity = records.identity(r)
            require(identity in declared, 'formal_dependency_missing')
            formal_requirements.setdefault(identity, r)
        for r in doc['correspondence_refs']:
            require(records.identity(r) in declared, 'correspondence_dependency_missing')
            records.leaf(r, 'correspondence', reads)
        if doc['channel'] == 'accepted_result':
            require(doc['correspondence_refs'], 'accepted_correspondence_missing')
    for row in value['excluded']:
        require(row['source']['path'] not in represented,'exclusion_overlap')
        represented.add(row['source']['path'])
    for root in roots:
        for path in root.rglob('*.typ'):
            if any(part in ('.lake', 'candidates', 'staging', 'historical') for part in path.relative_to(root).parts):
                continue
            require(str(local_path(path, regular=True).relative_to(ROOT)) in represented, 'unrepresented_research_typst')
    # Every declaring document passed its own source and evidence coverage.
    # Authenticate each exact proof package once in this one manifest read,
    # under the same retained/current owner's read scope.
    for r in formal_requirements.values():
        records.formal(r, reads)
    return value, scope


def validate_labels(composition_ref, locators, delivery):
    """Native query evidence is supplied by the qualified delivery adapter."""
    adapter = _native_adapter()
    if not callable(getattr(adapter, 'validate_labels', None)):
        raise DeliveryError('typst_query_validator_unavailable')
    observed = adapter.validate_labels(composition_ref, locators, delivery)
    if not isinstance(observed, dict) or observed.get('status') != 'current' or observed.get('composition') != composition_ref:
        raise DeliveryError('typst_labels_not_current')
    return observed


def _native_adapter():
    import importlib
    try:
        return importlib.import_module('native_delivery')
    except ModuleNotFoundError as exc:
        if exc.name != 'native_delivery':
            raise
        raise DeliveryError('native_delivery_validator_unavailable') from exc


def freshness(manifest_path, binding, *, checkpoint='saved_checkpoint', record_path=None):
    from validate_research import record_version
    try:
        value = load_json(manifest_path)
        version = record_version(value)
        if version == 1:
            return {'status':'historical', 'checkpoint':checkpoint,
                    'code':'historical_v1_not_current', 'current_qualification':False}
        if version == 3:
            from edition_records import freshness as edition_freshness

            return edition_freshness(manifest_path, binding, checkpoint=checkpoint,
                                     record_path=record_path)
        adapter = _native_adapter()
        if not callable(getattr(adapter, 'freshness', None)):
            raise DeliveryError('native_delivery_validator_unavailable')
        return adapter.freshness(manifest_path, binding, checkpoint=checkpoint, record_path=record_path)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return {'status':'stale_or_blocked', 'checkpoint':checkpoint, 'code':str(exc)}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('manifest'); p.add_argument('--binding-json', required=True)
    p.add_argument('--checkpoint', choices=CHECKPOINTS, default=CHECKPOINTS[0]); p.add_argument('--record')
    a = p.parse_args(); result = freshness(ROOT / a.manifest, json.loads(a.binding_json), checkpoint=a.checkpoint, record_path=a.record)
    print(json.dumps(result)); return 0 if result['status'] == 'current' else 78
if __name__ == '__main__':
    raise SystemExit(main())
