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


def _load_manifest_v1(path, binding, *, check_hashes=True, writing=True, admission=None):
    from run_confined import MAXIMA
    scope = admitted_scope(binding) if writing else retained_scope(binding, {k: admission[k] for k in ('path', 'sha256')})
    p = local_path(path, regular=True)
    if not p.is_relative_to(scope):
        raise DeliveryError('manifest_owner_scope')
    if p.stat().st_size > 250000:
        raise DeliveryError('bounded_manifest_size')
    m = json.loads(p.read_text())
    required = {'schema_version', 'delivery_id', 'version', 'owner', 'documents', 'excluded', 'delivery_root', 'limits', 'research_roots'}
    if set(m) != required or m['schema_version'] != 1 or m['owner'] != binding:
        raise DeliveryError('manifest_schema_or_owner')
    for key in ('delivery_id', 'version'):
        if not isinstance(m[key], str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,64}', m[key]):
            raise DeliveryError('identity')
    dest = local_path(ROOT / safe_relative(m['delivery_root']))
    if not dest.is_relative_to(scope) or dest == scope:
        raise DeliveryError('delivery_owner_scope')
    if set(m['limits']) != set(MAXIMA):
        raise DeliveryError('resource_profile')
    for k, v in m['limits'].items():
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 < v <= MAXIMA[k]:
            raise DeliveryError('resource_limit')
        if k != 'total_seconds' and not isinstance(v, int):
            raise DeliveryError('integer_resource_limit')
    owner_source = ROOT / admission['path'] if admission else ROOT / binding['task_path']
    task = json.loads(local_path(owner_source, regular=True).read_text())
    reads = task['orchestration']['assignments'][binding['assignment']]['fit']['reads']
    def declared_read(row):
        dep = local_path(ROOT / safe_relative(row['path']), regular=True)
        if not any(dep.is_relative_to(ROOT / r) for r in reads):
            raise DeliveryError('undeclared_task_read')
        if not re.fullmatch('[0-9a-f]{64}', row['sha256']) or row.get('non_secret') is not True:
            raise DeliveryError('dependency_digest_or_nonsecret')
        if check_hashes and sha(dep) != row['sha256']:
            raise DeliveryError('source_stale:' + row['path'])
        return dep
    if not isinstance(m['documents'], list) or not 1 <= len(m['documents']) <= 200:
        raise DeliveryError('documents')
    ids, outputs = set(), set()
    for d in m['documents']:
        fields = {'id', 'kind', 'audience', 'owner', 'source_version', 'problem_refs', 'result_refs', 'entrypoint', 'fragments', 'dependencies', 'expected_pdf', 'argument_status', 'scientific_review_refs', 'editorial_review_refs', 'bibliography'}
        if set(d) != fields or d['owner'] != binding['assignment'] or d['kind'] not in KINDS:
            raise DeliveryError('document_schema')
        if not re.fullmatch('[A-Za-z0-9_-]{1,64}', d['id']) or d['id'].casefold() in ids:
            raise DeliveryError('document_id_collision')
        ids.add(d['id'].casefold())
        for key in ('audience', 'source_version', 'argument_status'):
            if not isinstance(d[key], str) or not d[key].strip():
                raise DeliveryError('document_context')
        for key in ('problem_refs', 'result_refs', 'scientific_review_refs', 'editorial_review_refs'):
            if not isinstance(d[key], list) or not all(isinstance(x, str) for x in d[key]):
                raise DeliveryError('review_or_result_refs')
        pdf = safe_relative(d['expected_pdf'])
        if str(pdf) != 'documents/' + d['id'] + '/document.pdf' or str(pdf).casefold() in outputs:
            raise DeliveryError('pdf_collision_or_path')
        outputs.add(str(pdf).casefold())
        logical = {}
        for row in d['dependencies']:
            if set(row) != {'path', 'logical_path', 'sha256', 'role', 'non_secret'} or row['role'] not in ROLES:
                raise DeliveryError('dependency_schema')
            name = str(safe_relative(row['logical_path']))
            if name.casefold() in logical:
                raise DeliveryError('dependency_alias')
            logical[name.casefold()] = row
            declared_read(row)
        if d['entrypoint'].casefold() not in logical or Path(d['entrypoint']).suffix != '.tex':
            raise DeliveryError('entrypoint')
        if any(x.casefold() not in logical or logical[x.casefold()]['role'] != 'fragment' for x in d['fragments']):
            raise DeliveryError('fragments')
        if d['kind'] == 'assembled' and not d['fragments']:
            raise DeliveryError('assembled_fragments')
        if d['kind'] == 'independent_fragment' and (not d['fragments'] or 'wrapper' not in d['entrypoint']):
            raise DeliveryError('fragment_wrapper')
        bib = d['bibliography']
        if bib is not None:
            if set(bib) != {'backend', 'style', 'databases', 'generated'} or bib['backend'] != 'biber' or bib['style'] != 'apa' or not bib['databases']:
                raise DeliveryError('bibliography_profile')
            generated = {}
            for row in bib['generated']:
                if set(row) != {'path', 'source'}:
                    raise DeliveryError('generated_bibliography_schema')
                name = str(safe_relative(row['path']))
                if not name.endswith('.bib') or name.casefold() in logical or name.casefold() in generated:
                    raise DeliveryError('generated_bibliography_collision')
                span = row['source']
                if span['path'] not in {r['path'] for r in d['dependencies']}:
                    raise DeliveryError('generated_bibliography_source')
                generated[name.casefold()] = embedded_bibliography(row, logical, check_hashes=check_hashes)
            names = [str(safe_relative(name)) for name in bib['databases']]
            if len(set(n.casefold() for n in names)) != len(names):
                raise DeliveryError('bibliography_alias')
            if any(not name.endswith('.bib') or not (name.casefold() in generated or
                   name.casefold() in logical and logical[name.casefold()]['role'] == 'bibliography') for name in names):
                raise DeliveryError('bibliography_dependency')
            if set(generated) - {n.casefold() for n in names}:
                raise DeliveryError('unused_generated_bibliography')
    if not isinstance(m['excluded'], list):
        raise DeliveryError('exclusion_schema')
    for row in m['excluded']:
        if set(row) != {'path', 'sha256', 'non_secret', 'classification', 'reason', 'assertion_free_review'} or row['classification'] not in ('infrastructure', 'vendor', 'generated_temporary') or not row['reason'] or not row['assertion_free_review']:
            raise DeliveryError('exclusion_review')
        dep = declared_read(row)
        # Conservative obvious-content guard; owner source review remains necessary.
        if dep.suffix in ('.tex', '.sty') and re.search(r'\\begin\s*\{(?:proof|theorem|proposition|lemma|corollary|conjecture|counterexample)\}', dep.read_text()):
            raise DeliveryError('substantive_research_excluded')
    # Inventory independently discovers TEX in declared canonical research roots.
    # Build staging is elsewhere; only individually reviewed exclusions apply here.
    represented = {row['path'] for d in m['documents'] for row in d['dependencies']}
    represented.update(row['path'] for row in m['excluded'])
    if not isinstance(m['research_roots'], list) or not m['research_roots']:
        raise DeliveryError('research_inventory_roots')
    roots = []
    for value in m['research_roots']:
        directory = local_path(ROOT / safe_relative(value))
        if not directory.is_dir() or not any(directory.is_relative_to(ROOT / r) for r in reads):
            raise DeliveryError('research_inventory_scope')
        roots.append(directory)
        for item in directory.rglob('*'):
            if item.suffix.lower() not in ('.tex', '.sty'):
                continue
            item = local_path(item, regular=True)
            if str(item.relative_to(ROOT)) not in represented:
                raise DeliveryError('unrepresented_research_tex:' + str(item.relative_to(ROOT)))
    for d in m['documents']:
        for row in d['dependencies']:
            if Path(row['path']).suffix == '.tex' and not any((ROOT / row['path']).is_relative_to(r) for r in roots):
                raise DeliveryError('tex_outside_declared_research_inventory')
    return m, scope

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

def inspect_current(manifest_path, binding, record, checkpoint):
    from run_confined import verify_tool_pin, verify_biber_cache
    if checkpoint not in CHECKPOINTS:
        raise DeliveryError('checkpoint')
    m, scope = load_manifest(manifest_path, binding, writing=False, admission=record['owner_admission'])
    if record['owner'] != binding:
        raise DeliveryError('record_owner')
    check_reference(record['owner_admission'])
    if record['manifest']['sha256'] != sha(manifest_path):
        raise DeliveryError('manifest_changed')
    for ref in record['implementation'] + [record['tool_profile']]:
        check_reference(ref)
    profile = json.loads(check_reference(record['tool_profile']).read_text())
    if profile.get('biber_cache'):
        verify_biber_cache(profile['biber_cache'])
    for tool in record['tools']:
        verify_tool_pin(tool)
    for group in record['trusted_configuration']:
        for ref in group['files']:
            check_reference(ref)
    if len(record['documents']) != len(m['documents']):
        raise DeliveryError('coverage_missing')
    byid = {d['id']: d for d in record['documents']}
    if len(byid) != len(record['documents']):
        raise DeliveryError('duplicate_record_document')
    for declared in m['documents']:
        summary = byid.get(declared['id'])
        built = document_detail(summary) if summary else None
        if not built or built['expected_pdf'] != declared['expected_pdf'] or {(r['path'], r['sha256']) for r in built['sources']} != {(r['path'], r['sha256']) for r in declared['dependencies']}:
            raise DeliveryError('coverage_document')
        if built.get('reused_from'):
            check_reference(built['reused_from'])
            check_reference(built['prior_owner_admission'])
            if built.get('prior_page_review'):
                check_reference(built['prior_page_review'])
        if summary.get('detail'):
            runner = next(r['sha256'] for r in record['implementation'] if r['path'] == 'tools/physics/run_confined.py')
            inspect_run_records(built, runner, record['limits'])
        for ref in built['sources'] + built['observed_dependencies'] + built['outputs']:
            check_reference(ref)
        if built['page_count'] != len(built['page_previews']) or built['page_count'] < 1:
            raise DeliveryError('page_coverage')
        for ref in built['page_previews']:
            check_reference(ref)
    for excluded in m['excluded']:
        check_reference(excluded)
    if record.get('state') == 'accepted':
        review = json.loads(check_reference(record['layout_review']).read_text())
        validate_review(record, review, record.get('originating_candidate_record_sha256'))
    return {'checkpoint': checkpoint, 'hashes_current': True, 'documents': len(m['documents'])}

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


def _freshness_v1(manifest_path, binding, *, checkpoint='saved_checkpoint', record_path=None):
    try:
        # Reading has no live write-lease requirement. A captured actual admission
        # also supports historical generations after subsequent owner transitions.
        source = local_path(manifest_path, regular=True)
        m = json.loads(source.read_text())
        task = json.loads(local_path(ROOT / binding['task_path'], regular=True).read_text())
        candidates = [local_path(ROOT / safe_relative(binding['task_path']).parent / 'artifacts/orchestration/work' / safe_relative(binding['assignment'])),
                      local_path(ROOT / 'Verification/aether-initialization' / safe_relative(task['task_id']) / 'work' / safe_relative(binding['assignment']))]
        destination = local_path(ROOT / safe_relative(m['delivery_root']))
        scopes = [scope for scope in candidates if source.is_relative_to(scope) and destination.is_relative_to(scope)]
        if len(scopes) != 1:
            raise DeliveryError('retained_scope')
        scope = scopes[0]
        if record_path is None:
            current = local_path(destination / 'current.json', regular=True)
            pointer = json.loads(current.read_text())
            if pointer['delivery_status'] != 'current':
                raise DeliveryError('previous_output_historical_stale')
            record_path = check_reference(pointer['record'])
            if pointer.get('publication'):
                publication = json.loads(check_reference(pointer['publication']).read_text())
                if publication['state'] != 'published':
                    raise DeliveryError('canonical_publication_incomplete')
                for step in publication['steps']:
                    if step['state'] != 'published':
                        raise DeliveryError('canonical_publication_incomplete')
                    check_reference({'path': step['path'], 'sha256': step['candidate_sha256']})
                check_reference(publication['family'])
        p = local_path(record_path, regular=True)
        if not p.is_relative_to(scope):
            raise DeliveryError('record_scope')
        record = load_delivery_record(p)
        result = inspect_current(manifest_path, binding, record, checkpoint)
        if record['state'] != 'accepted' or not record.get('layout_review'):
            raise DeliveryError('layout_or_acceptance_pending')
        return {'status': 'current', **result, 'record': reference(p), 'scientific_status': 'Separate from build/layout freshness; original argument and review references remain authoritative.'}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return {'status': 'stale_or_blocked', 'checkpoint': checkpoint, 'code': str(exc)}


def load_manifest(path, binding, *, check_hashes=True, writing=True, admission=None):
    from validate_research import record_version
    value = load_json(path)
    version = record_version(value)
    if version == 1:
        raise DeliveryError('historical_v1_not_active')
    from records_v2 import artifact_manifest
    return artifact_manifest(path, binding, writing=writing, admission=admission)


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
        if record_version(value) == 1:
            return {'status':'historical', 'checkpoint':checkpoint,
                    'code':'historical_v1_not_current', 'current_qualification':False}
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
