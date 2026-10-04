#!/usr/bin/env python3
"""Direct-engine staged physics delivery; explicit page review precedes promotion."""
from __future__ import annotations
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import time
import uuid
from run_confined import ROOT, Session, local_path, admitted_scope
from validate_delivery import DeliveryError, load_manifest, reference, sha, inspect_current, check_reference, embedded_bibliography, validate_review, document_summary, document_detail, inspect_run_records, load_delivery_record, LEAF_BYTES_MAX
from source_records import task_provider

IMPLEMENTATION = ('tools/physics/build.py', 'tools/physics/validate_delivery.py', 'tools/physics/run_confined.py', 'tools/physics/schema/artifact-manifest-v1.json', 'tools/physics/source_records.py')
SLOTS = ('document.aux', 'document.log', 'document.pdf', 'document.fls', 'document.toc', 'document.out', 'document.bcf', 'document.run.xml')
FATAL = re.compile(r'(?:There were undefined references|There were undefined citations|Reference .+ undefined|Citation .+ undefined|Missing character:|Please \(re\)run Biber|Rerun to get cross-references right)', re.I)
LAYOUT = re.compile(r'Overfull \\[hv]box[^\n]*')
RECORD_BYTES_MAX = 1_000_000  # The actual installed Task owner MAX_JSON_BYTES, rechecked at admission.
# Exact actual shared inputs plus these bounded future metadata slots are
# suballocated before any copy. Actual retained sizes are recorded at each gate.
METADATA_OUTPUT_RESERVATION = 4 * RECORD_BYTES_MAX  # candidate, accepted provenance, review, pointer

def encoded_json(value):
    return (json.dumps(value, indent=2) + '\n').encode()

def write_json(path, value, *, limit=LEAF_BYTES_MAX):
    p = local_path(path)
    data = encoded_json(value)
    if len(data) > limit:
        raise DeliveryError('bounded_record_size')
    durable_bytes(p, data)

def durable_bytes(path, data):
    p = local_path(path, regular=Path(path).exists())
    descriptor = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | os.O_NOFOLLOW, 0o600)
    with os.fdopen(descriptor, 'wb') as output:
        output.write(data); output.flush(); os.fsync(output.fileno())
    directory = os.open(p.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


def persist_run(row, job, index):
    directory = local_path(job / 'evidence'); directory.mkdir(exist_ok=True)
    saved = dict(row, stored_job_root=str(job.relative_to(ROOT)))
    for stream in ('stdout', 'stderr'):
        data = row.get(stream, '').encode('utf-8')
        if len(data) > LEAF_BYTES_MAX:
            raise DeliveryError('bounded_diagnostic_size')
        path = directory / ('run-%03d-%s.txt' % (index, stream))
        durable_bytes(path, data); saved[stream] = reference(path)
    path = directory / ('run-%03d.json' % index)
    write_json(path, saved)
    keys = ('status', 'exit_code', 'elapsed_seconds', 'peak_rss_bytes', 'staging_and_diagnostics_bytes', 'scratch')
    return {'record': reference(path), **{key: row[key] for key in keys if key in row}}


def persist_document(document, job):
    path = local_path(job / 'document-record.json')
    write_json(path, dict(document, stored_job_root=str(job.relative_to(ROOT))))
    return document_summary(document, reference(path))


def persist_failure(attempt, record, error, runs):
    # Do not serialize the possibly oversized aggregate or repeat its accounting.
    rows = [{'id': d['id'], 'detail': d['detail']} for d in record.get('documents', []) if d.get('detail')]
    failure = {'schema_version': 1, 'state': 'failed', 'owner': record['owner'],
               'context': reference(attempt / 'context.json'), 'manifest': record['manifest'],
               'owner_admission': record['owner_admission'], 'document_records': rows,
               'last_run_records': [r['record'] for r in runs if r.get('record')],
               'code': str(error)[:2000], 'source_preservation': 'No canonical sources or PDFs replaced; exact run and document leaves remain retained.'}
    if len(rows) > 200 or len(failure['last_run_records']) > 32:
        raise DeliveryError('bounded_failure_reference_count')
    path = attempt / 'failure.json'; write_json(path, failure)
    return reference(path)


def atomic_json(path, value):
    p = local_path(path)
    temp = local_path(p.with_name(p.name + '.' + uuid.uuid4().hex + '.tmp'))
    write_json(temp, value)
    os.replace(temp, p)

def bounded_copy(source, destination, allowance, expected_sha256, *, deadline, cancel):
    """No-follow copy which cannot write more than its remaining byte allowance."""
    src = local_path(source, regular=True); dst = local_path(destination)
    value = hashlib.sha256(); copied = 0
    descriptor = os.open(src, os.O_RDONLY | os.O_NOFOLLOW)
    try:
        info = os.fstat(descriptor)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size > allowance:
            raise DeliveryError('source_copy_size_or_alias')
        target = os.open(dst, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        with os.fdopen(target, 'wb') as output:
            while True:
                if time.monotonic() >= deadline or (cancel is not None and cancel.is_set()):
                    raise DeliveryError('source_copy_cancelled_or_timeout')
                chunk = os.read(descriptor, min(65536, allowance - copied + 1))
                if not chunk:
                    break
                if len(chunk) > allowance - copied:
                    raise DeliveryError('source_grew_beyond_copy_allowance')
                output.write(chunk); value.update(chunk); copied += len(chunk)
    finally:
        os.close(descriptor)
    if value.hexdigest() != expected_sha256:
        raise DeliveryError('source_changed_during_staging')
    return copied

def staging_accounting(record, attempt, selected_limit, *, review_bytes=0, pointer=None, pointer_ref_key='record'):
    """Include actual shared input, snapshot, JSON diagnostics, review and pointer."""
    known = record['staging_accounting']['shared_known_input_bytes']
    accounting = record['staging_accounting']
    accounting['review_bytes'] = review_bytes
    for _ in range(16):
        record_bytes = len(encoded_json(record))
        if record_bytes > LEAF_BYTES_MAX or review_bytes > RECORD_BYTES_MAX:
            raise DeliveryError('bounded_record_size')
        if pointer is not None:
            pointer[pointer_ref_key]['bytes'] = record_bytes
        pointer_bytes = len(encoded_json(pointer)) if pointer is not None else 0
        if pointer_bytes > RECORD_BYTES_MAX:
            raise DeliveryError('bounded_pointer_size')
        previous = (accounting.get('provenance_bytes'), accounting.get('pointer_bytes'), accounting.get('documents'))
        accounting['provenance_bytes'] = record_bytes
        accounting['pointer_bytes'] = pointer_bytes
        rows = []
        ids = sorted(p.name for p in (attempt / 'documents').iterdir() if p.is_dir()) if (attempt / 'documents').exists() else []
        for ident in ids:
            size = sum(p.stat().st_size for p in (attempt / 'documents' / ident).rglob('*') if p.is_file())
            candidate_bytes = accounting.get('preserved_candidate_bytes', 0)
            total = size + known + record_bytes + review_bytes + pointer_bytes + candidate_bytes
            if total > selected_limit:
                raise DeliveryError('complete_retained_staging_budget')
            rows.append({'id': ident, 'job_file_bytes': size, 'shared_input_and_owner_snapshot_bytes': known,
                         'shared_provenance_review_pointer_bytes': record_bytes + review_bytes + pointer_bytes + candidate_bytes,
                         'total_retained_bytes': total, 'approved_limit_bytes': selected_limit})
        for doc in record.get('documents', []):
            if not doc.get('reused_from'):
                continue
            full = document_detail(doc)
            paths = {r['path']: r for r in full['outputs']}
            if doc.get('detail'):
                paths[doc['detail']['path']] = doc['detail']
                for run in full['runs']:
                    paths[run['record']['path']] = run['record']
                    from validate_delivery import read_leaf
                    receipt = read_leaf(run['record'], run=True)
                    for stream in ('stdout', 'stderr'):
                        paths[receipt[stream]['path']] = receipt[stream]
            size = sum(local_path(ROOT / path, regular=True).stat().st_size for path in paths)
            historical_snapshot = check_reference(doc['prior_owner_admission']).stat().st_size
            total = size + historical_snapshot + known + record_bytes + review_bytes + pointer_bytes
            if total > selected_limit:
                raise DeliveryError('reused_retained_staging_budget')
            rows.append({'id': doc['id'], 'job_file_bytes': size, 'prior_owner_snapshot_bytes': historical_snapshot,
                         'reused_from': doc['reused_from'], 'total_retained_bytes': total, 'approved_limit_bytes': selected_limit})
        accounting['documents'] = rows
        if previous == (accounting['provenance_bytes'], accounting['pointer_bytes'], rows):
            return
    raise DeliveryError('metadata_accounting_did_not_settle')

def _run(session, tool, args, inputs, outputs, cwd, runs, cancel):
    row = session.run(tool, [str(x) for x in args], inputs=inputs, outputs=outputs, cwd=cwd, cancel=cancel)
    runs.append(persist_run(row, cwd, len(runs) + 1))
    if row['status'] != 'passed' or row.get('exit_code') != 0:
        raise DeliveryError('bounded_tool:' + tool + ':' + row['status'])
    return row

def observed_dependencies(job, document, profile):
    staged = {str((job / row['logical_path']).resolve()): row for row in document['dependencies']}
    generated = {str((job / name).resolve()) for name in (*SLOTS, 'document.bbl', 'document.blg')}
    if document['bibliography']:
        generated.update(str((job / r['path']).resolve()) for r in document['bibliography']['generated'])
    texroot = Path(next(x for x in profile['tools'] if x['name'] == 'tex_engine')['resolved_path']).parents[2]
    observed, declared_seen = {}, set()
    for line in (job / 'document.fls').read_text(errors='replace').splitlines():
        if not line.startswith('INPUT '):
            continue
        p = Path(line[6:])
        p = p if p.is_absolute() else job / p
        p = p.resolve(strict=True)
        key = str(p)
        if key in staged:
            row = staged[key]; canonical = local_path(ROOT / row['path'], regular=True)
            if sha(p) != row['sha256']:
                raise DeliveryError('staged_input_changed')
            observed[str(canonical)] = reference(canonical); declared_seen.add(row['logical_path'])
        elif key in generated:
            continue
        elif p.is_relative_to(texroot) and p.is_file():
            observed[key] = reference(p)
        else:
            raise DeliveryError('unexpected_observed_dependency:' + key)
    # Biber consumes .bcf plus exact declared full .bib logical paths.
    if document['bibliography']:
        import xml.etree.ElementTree as ET
        root = ET.parse(job / 'document.bcf').getroot()
        databases = [n.text for n in root.iter() if n.tag.endswith('}datasource')]
        expected = document['bibliography']['databases']
        if sorted(databases) != sorted(expected):
            raise DeliveryError('biber_bcf_database_observation')
        blg = (job / 'document.blg').read_text(errors='replace')
        if 'ERROR -' in blg or 'WARN -' in blg:
            raise DeliveryError('biber_diagnostics_require_review')
        for name in expected:
            if name not in blg:
                raise DeliveryError('biber_database_not_observed')
            row = next((r for r in document['dependencies'] if r['logical_path'] == name), None)
            if row:
                observed[row['path']] = reference(ROOT / row['path']); declared_seen.add(name)
            else:
                generated = next(r for r in document['bibliography']['generated'] if r['path'] == name)
                if (job / name).read_bytes() != embedded_bibliography(generated):
                    raise DeliveryError('generated_bibliography_changed')
    required = {row['logical_path'] for row in document['dependencies'] if row['role'] in ('source', 'fragment', 'macro', 'class', 'bibliography', 'figure')}
    if not required <= declared_seen:
        raise DeliveryError('declared_dependency_not_observed:' + ','.join(sorted(required - declared_seen)))
    return list(observed.values()), sorted(declared_seen)

def unchanged_document(document, declaration):
    if document.get('document_contract') != declaration:
        return False
    return all(sha(local_path(ROOT / row['path'], regular=True)) == row['sha256'] for row in document['sources'])


def reusable_documents(prior_path, manifest, binding, scope):
    """Reuse only exact successful document evidence from this same owner namespace."""
    from source_records import retained_scope
    from validate_delivery import verify_tool_pin
    if prior_path is None:
        return {}, None
    prior_path = local_path(prior_path, regular=True)
    if not prior_path.is_relative_to(scope) or prior_path.stat().st_size > RECORD_BYTES_MAX:
        raise DeliveryError('prior_record_scope_or_size')
    prior = load_delivery_record(prior_path)
    if prior.get('owner') != binding or prior.get('state') not in ('failed', 'awaiting_all_page_review', 'accepted'):
        raise DeliveryError('prior_record_owner_or_state')
    if retained_scope(binding, prior['owner_admission']) != scope:
        raise DeliveryError('prior_admission_scope')
    check_reference(prior['owner_admission'])
    for ref in prior['implementation'] + [prior['tool_profile']]:
        check_reference(ref)
    if prior['limits'] != manifest['limits']:
        raise DeliveryError('prior_limits_changed')
    for tool in prior['tools']:
        verify_tool_pin(tool)
    for group in prior['trusted_configuration']:
        for ref in group['files']:
            check_reference(ref)
    if prior['state'] == 'accepted':
        review = json.loads(check_reference(prior['layout_review']).read_text())
        validate_review(prior, review, prior['originating_candidate_record_sha256'])
    reusable = {}
    desired = {d['id']: d for d in manifest['documents']}
    for summary in prior['documents']:
        document = document_detail(summary)
        if document['id'] in reusable:
            raise DeliveryError('prior_duplicate_document')
        # A changed declaration/source is rebuilt; a corrupt output is a diagnosed
        # failure, never silently accepted or hidden by a cached success label.
        if not unchanged_document(document, desired.get(document['id'])):
            continue
        for ref in document['observed_dependencies'] + document['outputs'] + document['page_previews']:
            check_reference(ref)
        if document['page_count'] < 1 or document['page_count'] != len(document['page_previews']):
            raise DeliveryError('prior_page_inventory')
        if any(not local_path(ROOT / ref['path'], regular=True).is_relative_to(scope) for ref in document['outputs'] + document['page_previews']):
            raise DeliveryError('prior_output_scope')
        if summary.get('detail'):
            runner = next(r['sha256'] for r in prior['implementation'] if r['path'] == 'tools/physics/run_confined.py')
            inspect_run_records(document, runner, prior['limits'])
        copy = json.loads(json.dumps(summary))
        copy['reused_from'] = reference(prior_path)
        copy['prior_owner_admission'] = prior['owner_admission']
        if prior.get('layout_review'):
            copy['prior_page_review'] = prior['layout_review']
        reusable[document['id']] = copy
    return reusable, reference(prior_path)


def build(manifest_path, binding, *, cancel=None, prior_record_path=None):
    m, scope = load_manifest(manifest_path, binding)
    delivery = local_path(ROOT / m['delivery_root'])
    profile_path = ROOT / 'control_records/physics/tool-profile.json'
    profile = json.loads(profile_path.read_text())
    task_source = local_path(ROOT / binding['task_path'], regular=True)
    if task_provider().MAX_JSON_BYTES != RECORD_BYTES_MAX:
        raise DeliveryError('owner_snapshot_bound_changed')
    # Preflight actual tool qualification before creating a failed staging attempt.
    Session(binding=binding, limits=m['limits'])
    if task_source.stat().st_size > RECORD_BYTES_MAX:
        return {'status': 'blocked', 'executed': False, 'code': 'owner_snapshot_size'}
    snapshot_bytes = task_source.read_bytes()
    if len(snapshot_bytes) > RECORD_BYTES_MAX:
        return {'status': 'blocked', 'executed': False, 'code': 'owner_snapshot_size'}
    shared_known = len(snapshot_bytes) + Path(manifest_path).stat().st_size + profile_path.stat().st_size
    shared_known += sum((ROOT / x).stat().st_size for x in IMPLEMENTATION)
    reusable, prior_reference = reusable_documents(prior_record_path, m, binding, scope)
    if prior_reference:
        shared_known += prior_reference['bytes']
    session_bytes = int(m['limits']['staging_output_bytes']) - shared_known - METADATA_OUTPUT_RESERVATION
    if session_bytes <= 0:
        return {'status': 'blocked', 'executed': False, 'code': 'shared_metadata_staging_budget',
                'shared_known_input_bytes': shared_known, 'reserved_metadata_output_bytes': METADATA_OUTPUT_RESERVATION}
    for document in m['documents']:
        source_total = sum(local_path(ROOT / r['path'], regular=True).stat().st_size for r in document['dependencies'])
        if source_total >= session_bytes:
            return {'status': 'blocked', 'executed': False, 'code': 'source_staging_budget_before_copy',
                    'document': document['id'], 'source_bytes': source_total, 'copy_allowance_bytes': session_bytes}
    # No staging file or directory is written until every document's preflight passes.
    delivery.mkdir(parents=True, exist_ok=True)
    attempt = delivery / 'attempts' / (m['version'] + '-' + uuid.uuid4().hex)
    local_path(attempt).mkdir(parents=True, exist_ok=False)
    owner_snapshot = attempt / 'owner-admission-task.json'
    owner_snapshot.write_bytes(snapshot_bytes)
    record = {'schema_version': 1, 'state': 'building', 'owner': binding, 'manifest': reference(manifest_path),
              'delivery_id': m['delivery_id'], 'version': m['version'], 'owner_admission': {k: reference(owner_snapshot)[k] for k in ('path', 'sha256')}, 'implementation': [reference(ROOT / x) for x in IMPLEMENTATION],
              'tool_profile': reference(profile_path), 'tools': profile['tools'], 'trusted_configuration': profile['packages_formats_and_trusted_config'],
              'limits': m['limits'], 'documents': [], 'layout_review': None, 'prior_record': prior_reference,
              'staging_accounting': {'shared_known_input_bytes': shared_known, 'owner_snapshot_bytes': len(snapshot_bytes),
                                     'bounded_metadata_reservation_bytes': METADATA_OUTPUT_RESERVATION,
                                     'session_staging_limit_bytes': session_bytes,
                                     'diagnostics': 'Raw process diagnostics are included in the bounded serialized provenance; Session also conservatively counts retained raw buffers.'},
              'source_immutability': 'Declared canonical inputs are copied and hashed; engine processes write only predeclared staging slots. No canonical or reviewed source is edited.',
              'authority': 'Cooperative-v1 current Task/assignment lease; no Task, research, review, knowledge or external distribution acceptance.'}
    current_runs = []
    write_json(attempt / 'context.json', record)
    record['staging_accounting']['shared_known_input_bytes'] += (attempt / 'context.json').stat().st_size
    try:
        for document in m['documents']:
            if document['id'] in reusable:
                admitted_scope(binding)
                record['documents'].append(reusable[document['id']])
                continue
            job = attempt / 'documents' / document['id']; job.mkdir(parents=True)
            effective_limits = dict(m['limits'], staging_output_bytes=session_bytes)
            session = Session(binding=binding, limits=effective_limits)
            staged = []
            copied = 0
            for row in document['dependencies']:
                logical = Path(row['logical_path'])
                if logical.name in (*SLOTS, 'document.bbl', 'document.blg', 'text.txt', 'inspect-slot') or logical.parts[0] in ('tex-cache', 'empty-config', 'biber-scratch') or re.fullmatch(r'page-\d+\.png', logical.name):
                    raise DeliveryError('source_output_collision')
                dest = local_path(job / logical); dest.parent.mkdir(parents=True, exist_ok=True)
                copied += bounded_copy(ROOT / row['path'], dest, session_bytes - copied, row['sha256'],
                                       deadline=session.started + session.limits['total_seconds'], cancel=cancel)
                staged.append(dest)
            generated_paths = []
            if document['bibliography']:
                for generated in document['bibliography']['generated']:
                    dest = local_path(job / generated['path']); dest.parent.mkdir(parents=True, exist_ok=True)
                    content = embedded_bibliography(generated)
                    if copied + len(content) >= session_bytes:
                        raise DeliveryError('generated_staging_budget')
                    dest.write_bytes(content); copied += len(content); generated_paths.append(dest)
            for name in (*SLOTS, 'document.bbl', 'document.blg', 'text.txt', 'inspect-slot'):
                (job / name).touch()
            runs = []; current_runs = runs; previous = None; converged = False; last_bcf = None
            for index in range(int(m['limits']['engine_passes'])):
                _run(session, 'tex_engine', ['--jobname=document', str(job / document['entrypoint'])],
                     [*staged, job / 'document.bbl'], [*[job / n for n in SLOTS], *generated_paths], job, runs, cancel)
                auxiliary = (job / 'document.aux').read_text(errors='replace')
                bcf_sha = sha(job / 'document.bcf') if document['bibliography'] else None
                if document['bibliography'] and bcf_sha != last_bcf:
                    bib = document['bibliography']
                    import xml.etree.ElementTree as ET
                    tree = ET.parse(job / 'document.bcf').getroot()
                    databases = [n.text for n in tree.iter() if n.tag.endswith('}datasource')]
                    if sorted(databases) != sorted(bib['databases']):
                        raise DeliveryError('bibliography_bcf_contract')
                    for generated in bib['generated']:
                        if (job / generated['path']).read_bytes() != embedded_bibliography(generated):
                            raise DeliveryError('generated_bibliography_changed')
                    bibinputs = [job / 'document.bcf', *[job / x for x in bib['databases']]]
                    _run(session, 'biber', ['document'], bibinputs, [job / 'document.bbl', job / 'document.blg'], job, runs, cancel)
                    last_bcf = bcf_sha; previous = None; continue
                current = tuple(sha(job / name) for name in ('document.aux', 'document.toc', 'document.out', 'document.bcf'))
                if index > 0 and current == previous:
                    converged = True; break
                previous = current
            if not converged:
                raise DeliveryError('engine_did_not_converge_within_pass_limit')
            log = (job / 'document.log').read_text(errors='replace')
            fatal = FATAL.findall(log)
            if fatal:
                raise DeliveryError('references_citations_or_glyphs:' + ';'.join(fatal))
            if not (job / 'document.pdf').read_bytes().startswith(b'%PDF-'):
                raise DeliveryError('missing_pdf')
            observed, seen = observed_dependencies(job, document, profile)
            info = _run(session, 'pdfinfo', ['-box', str(job / 'document.pdf')], [job / 'document.pdf'], [job / 'inspect-slot'], job, runs, cancel)
            match = re.search(r'^Pages:\s*(\d+)\s*$', info['stdout'], re.M)
            if not match or int(match[1]) < 1:
                raise DeliveryError('page_count_unavailable')
            count = int(match[1])
            # Bound trusted page-slot inventory as well as child output bytes.
            if count > 4096:
                raise DeliveryError('initial_page_inventory_exceeds_4096')
            text = _run(session, 'pdftotext', ['-layout', str(job / 'document.pdf'), str(job / 'text.txt')], [job / 'document.pdf'], [job / 'text.txt'], job, runs, cancel)
            searchable = (job / 'text.txt').read_text(errors='replace')
            if not searchable.strip() or '\ufffd' in searchable:
                raise DeliveryError('searchable_text_or_glyphs')
            width = len(str(count)); previews = [job / ('page-' + str(i).zfill(width) + '.png') for i in range(1, count + 1)]
            for p in previews: p.touch()
            _run(session, 'renderer_binary', ['-r', '120', '-png', '-f', '1', '-l', str(count), str(job / 'document.pdf'), str(job / 'page')],
                 [job / 'document.pdf'], previews, job, runs, cancel)
            if any(not p.read_bytes().startswith(b'\x89PNG\r\n\x1a\n') for p in previews):
                raise DeliveryError('missing_page_preview')
            # Recheck all original source hashes after every imported tool has stopped.
            for row in document['dependencies']:
                check_reference(row)
            doc = {'document_contract': document, 'id': document['id'], 'kind': document['kind'], 'audience': document['audience'], 'owner': document['owner'],
                   'source_version': document['source_version'], 'expected_pdf': document['expected_pdf'],
                   'argument_status': document['argument_status'], 'scientific_review_refs': document['scientific_review_refs'],
                   'editorial_review_refs': document['editorial_review_refs'],
                   'sources': [reference(ROOT / r['path']) for r in document['dependencies']],
                   'editable_source_bundle': [reference(p) for p in staged], 'observed_dependencies': observed,
                   'declared_observed_logical_paths': seen, 'outputs': [reference(job / 'document.pdf'), *[reference(p) for p in sorted(job.rglob('*')) if p.is_file() and p != job / 'document.pdf' and 'evidence' not in p.relative_to(job).parts]],
                   'page_count': count, 'page_previews': [reference(p) for p in previews], 'runs': runs,
                   'final_diagnostics': {'fatal': [], 'layout_warnings': LAYOUT.findall(log), 'log': reference(job / 'document.log')},
                   'bounds_observed': {'bibliography_passes': session.bibliography_passes, 'engine_passes': session.passes, 'elapsed_seconds': runs[-1]['elapsed_seconds'],
                                      'maximum_process_rss_bytes': max(r['peak_rss_bytes'] for r in runs),
                                      'maximum_sampled_biber_scratch_bytes': max((r.get('scratch') or {}).get('peak_sampled_bytes', 0) for r in runs),
                                      'maximum_biber_retained_plus_scratch_bytes': max((r.get('scratch') or {}).get('retained_plus_peak_bytes', 0) for r in runs),
                                      'staging_and_diagnostics_bytes': runs[-1]['staging_and_diagnostics_bytes']}}
            record['documents'].append(persist_document(doc, job))
        record['state'] = 'awaiting_all_page_review'
        record['build_completed_at'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        staging_accounting(record, attempt, m['limits']['staging_output_bytes'])
        write_json(attempt / 'record.json', record)
        return {'status': 'awaiting_all_page_review', 'record': reference(attempt / 'record.json'), 'attempt': str(attempt.relative_to(ROOT)), 'page_counts': {d['id']: d['page_count'] for d in record['documents']}}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        try:
            failure_ref = persist_failure(attempt, record, exc, current_runs)
            pointer = delivery / 'current.json'
            if pointer.exists():
                previous = json.loads(local_path(pointer, regular=True).read_text())
                previous.update(delivery_status='historical_stale', latest_failure=failure_ref)
                atomic_json(pointer, previous)
            return {'status': 'failed', 'code': str(exc)[:2000], 'failure': failure_ref, 'attempt': str(attempt.relative_to(ROOT))}
        except (OSError, ValueError, KeyError, TypeError) as persistence_error:
            return {'status': 'blocked', 'code': str(exc)[:2000], 'persistence_error': str(persistence_error)[:2000],
                    'context': reference(attempt / 'context.json'), 'attempt': str(attempt.relative_to(ROOT)),
                    'recovery': 'Previously fsynced run/document leaves are retained; no accepted output was published.'}


def promote(manifest_path, binding, candidate_record, layout_review_path):
    m, scope = load_manifest(manifest_path, binding)
    candidate_record = local_path(candidate_record, regular=True)
    delivery = local_path(ROOT / m['delivery_root']); attempt = candidate_record.parent
    if not attempt.is_relative_to(delivery / 'attempts') or candidate_record.name != 'record.json':
        raise DeliveryError('candidate_scope')
    record = json.loads(candidate_record.read_text())
    if record['state'] != 'awaiting_all_page_review':
        raise DeliveryError('candidate_state')
    inspect_current(manifest_path, binding, record, 'candidate_submission')
    reviewpath = local_path(layout_review_path, regular=True)
    if not reviewpath.is_relative_to(scope):
        raise DeliveryError('review_owner_scope')
    if reviewpath.stat().st_size > RECORD_BYTES_MAX:
        raise DeliveryError('bounded_review_size')
    review = json.loads(reviewpath.read_text())
    validate_review(record, review, sha(candidate_record))
    edition = delivery / 'editions' / attempt.name
    local_path(edition).parent.mkdir(parents=True, exist_ok=True)
    if edition.exists():
        raise DeliveryError('edition_collision')
    oldprefix, newprefix = str(attempt.relative_to(ROOT)), str(edition.relative_to(ROOT))
    def relocate(obj):
        if isinstance(obj, dict):
            if isinstance(obj.get('path'), str) and (obj['path'] == oldprefix or obj['path'].startswith(oldprefix + '/')):
                obj['path'] = newprefix + obj['path'][len(oldprefix):]
            for v in obj.values(): relocate(v)
        elif isinstance(obj, list):
            for v in obj: relocate(v)
    record['staging_accounting']['preserved_candidate_bytes'] = candidate_record.stat().st_size
    record['state'] = 'accepted'; record['layout_review'] = reference(reviewpath)
    record['accepted_at'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    record['originating_candidate_record_sha256'] = sha(candidate_record)
    record['originating_staging_prefix'] = oldprefix
    relocate(record)
    pointer = delivery / 'current.json'; history = []
    if pointer.exists():
        if pointer.stat().st_size > RECORD_BYTES_MAX:
            raise DeliveryError('bounded_pointer_size')
        old = json.loads(local_path(pointer, regular=True).read_text()); history = [*old.get('history', []), old['record']]
    prospective_pointer = {'delivery_status': 'current',
                           'record': {'path': str((edition / 'accepted-record.json').relative_to(ROOT)),
                                      'sha256': record['originating_candidate_record_sha256'], 'bytes': len(encoded_json(record))},
                           'history': history, 'manifest': reference(manifest_path)}
    staging_accounting(record, attempt, m['limits']['staging_output_bytes'],
                       review_bytes=reviewpath.stat().st_size, pointer=prospective_pointer)
    admitted_scope(binding)
    inspect_current(manifest_path, binding, json.loads(candidate_record.read_text()), 'candidate_submission')
    check_reference(record['layout_review'])
    write_json(attempt / 'accepted-record.json', record)
    os.rename(attempt, edition)  # One complete directory publication, no per-PDF replacement.
    recordref = reference(edition / 'accepted-record.json')
    prospective_pointer['record'] = recordref
    atomic_json(pointer, prospective_pointer)
    return {'status': 'accepted', 'record': recordref, 'current_pointer': reference(pointer), 'edition': str(edition.relative_to(ROOT))}

def publish(manifest_path, binding, request_path):
    """Replace only exact granted corpus PDFs after admitted current all-page review.

    Each replacement is atomic; the multi-file operation is explicitly journaled,
    not falsely described as one atomic publication. An exact request can resume.
    """
    from validate_delivery import freshness, safe_relative
    m, scope = load_manifest(manifest_path, binding)
    request_path = local_path(request_path, regular=True)
    if not request_path.is_relative_to(scope) or request_path.stat().st_size > 250000:
        raise DeliveryError('publication_request_scope_or_size')
    request = json.loads(request_path.read_text())
    if set(request) != {'schema_version', 'manifest', 'record', 'family_snapshot', 'family_path', 'family_sha256', 'destinations'} or request['schema_version'] != 1:
        raise DeliveryError('publication_request_schema')
    if check_reference(request['manifest']) != Path(manifest_path):
        raise DeliveryError('publication_manifest')
    current = freshness(manifest_path, binding, checkpoint='final_delivery')
    if current['status'] != 'current' or {k: current['record'][k] for k in ('path', 'sha256')} != request['record']:
        raise DeliveryError('publication_requires_current_reviewed_edition')
    record_path = check_reference(request['record']); record = json.loads(record_path.read_text())
    family_snapshot = check_reference(request['family_snapshot'])
    if not family_snapshot.is_relative_to(scope):
        raise DeliveryError('family_snapshot_scope')
    family = json.loads(family_snapshot.read_text())
    family_path = local_path(ROOT / safe_relative(request['family_path']), regular=True)
    if request['family_path'] != 'Research/manuscript-family.json' or sha(family_snapshot) != request['family_sha256']:
        raise DeliveryError('family_expected_version')
    task = json.loads((ROOT / binding['task_path']).read_text())
    grants = task['orchestration']['assignments'][binding['assignment']]['fit']['writes']
    if request['family_path'] not in grants:
        raise DeliveryError('exact_family_write_grant_required')
    byid = {d['id']: d for d in record['documents']}
    family_byid = {d['document_id']: d for d in family['documents']}
    if len(request['destinations']) != len(byid) or {r['document_id'] for r in request['destinations']} != set(byid):
        raise DeliveryError('publication_coverage')
    prepared = []
    for row in request['destinations']:
        if set(row) != {'document_id', 'path', 'expected_sha256', 'original_pdf', 'candidate_sha256'}:
            raise DeliveryError('publication_destination_schema')
        doc = byid[row['document_id']]; original = family_byid[row['document_id']]
        if row['path'] != original['pdf_path'] or row['path'] not in grants or row['original_pdf'] != original['original_pdf']:
            raise DeliveryError('exact_pdf_write_grant_or_original_required')
        recovery = check_reference(row['original_pdf'])
        if not recovery.is_relative_to(ROOT / 'Verification/aether-initialization/research-records/original-pdfs'):
            raise DeliveryError('original_recovery_scope')
        candidate = check_reference(doc['outputs'][0])
        if sha(candidate) != row['candidate_sha256'] or not candidate.read_bytes().startswith(b'%PDF-'):
            raise DeliveryError('publication_candidate_hash')
        target = local_path(ROOT / safe_relative(row['path']), regular=True)
        if target.suffix != '.pdf' or not target.is_relative_to(ROOT / 'aether-flow-ontology'):
            raise DeliveryError('publication_target')
        prepared.append((row, candidate, target, doc, original))
    delivery = local_path(ROOT / m['delivery_root'])
    transaction = local_path(delivery / 'publications' / sha(request_path))
    transaction.mkdir(parents=True, exist_ok=True)
    journal_path = transaction / 'journal.json'
    journal = (json.loads(local_path(journal_path, regular=True).read_text()) if journal_path.exists() else
               {'schema_version': 1, 'state': 'prepared', 'request': reference(request_path), 'owner': binding,
                'record': request['record'], 'steps': [], 'family': None, 'sequence': 0})
    if journal['request']['sha256'] != sha(request_path) or journal['owner'] != binding:
        raise DeliveryError('publication_resume_identity')
    def checkpoint():
        journal['sequence'] += 1
        write_json(transaction / ('journal-%04d.json' % journal['sequence']), journal)
        atomic_json(journal_path, journal)
    try:
        completed = {r['path']: r for r in journal['steps']}
        if journal.get('family_pending') and sha(family_path) == journal['family_pending']['sha256']:
            journal['family'] = reference(family_path); journal.pop('family_pending'); checkpoint()
        expected_family = journal['family']['sha256'] if journal['family'] else request['family_sha256']
        if sha(family_path) != expected_family:
            raise DeliveryError('family_changed_before_publication')
        for row, candidate, target, doc, original in prepared:
            existing = completed.get(row['path'])
            expected = row['candidate_sha256'] if existing and existing['state'] == 'published' else row['expected_sha256']
            if sha(target) != expected:
                # A crash between atomic replacement and its journal update is
                # reconciled only against the exact request and retained backup.
                if not existing or existing['state'] != 'prepared' or sha(target) != row['candidate_sha256']:
                    raise DeliveryError('publication_target_changed:' + row['path'])
                check_reference(existing['backup']); existing['state'] = 'published'; checkpoint()
        for row, candidate, target, doc, original in prepared:
            step = completed.get(row['path'])
            if step and step['state'] == 'published':
                continue
            admitted_scope(binding)
            inspect_current(manifest_path, binding, record, 'final_delivery')
            if step is None:
                backup = transaction / (row['document_id'] + '-previous.pdf')
                bounded_copy(target, backup, int(m['limits']['staging_output_bytes']), row['expected_sha256'], deadline=time.monotonic()+30, cancel=None)
                step = {'path': row['path'], 'state': 'prepared', 'expected_sha256': row['expected_sha256'],
                        'candidate_sha256': row['candidate_sha256'], 'previous_mode': stat.S_IMODE(target.stat().st_mode), 'backup': reference(backup)}
                journal['steps'].append(step); completed[row['path']] = step; checkpoint()
            else:
                check_reference(step['backup'])
            staged = transaction / (row['document_id'] + '-' + uuid.uuid4().hex + '.pdf')
            bounded_copy(candidate, staged, int(m['limits']['staging_output_bytes']), row['candidate_sha256'], deadline=time.monotonic()+30, cancel=None)
            if sha(target) != row['expected_sha256']:
                raise DeliveryError('publication_target_changed_before_replace')
            os.chmod(staged, step['previous_mode'])
            os.replace(staged, target)
            if sha(target) != row['candidate_sha256']:
                raise DeliveryError('publication_posthash')
            step['state'] = 'published'; checkpoint()
        for row, candidate, target, doc, original in prepared:
            original['current_delivery'] = {'manifest': request['manifest'], 'record': request['record'],
                                            'document_id': doc['id'],
                                            'pdf': {k: doc['outputs'][0][k] for k in ('path', 'sha256')}}
            original['build_status'] = 'current_compatible_build'
            original['visual_status'] = 'every_page_reviewed_current'
            original['task_status'] = 'linked_target_local_execution'
        if journal['family'] is None:
            admitted_scope(binding); inspect_current(manifest_path, binding, record, 'final_delivery')
            if sha(family_path) != request['family_sha256']:
                raise DeliveryError('family_changed_before_replace')
            staged = transaction / 'family-next.json'; write_json(staged, family)
            journal['family_pending'] = reference(staged); checkpoint()
            os.chmod(staged, stat.S_IMODE(family_path.stat().st_mode))
            os.replace(staged, family_path)
            journal['family'] = reference(family_path); journal.pop('family_pending', None); checkpoint()
        journal['state'] = 'published'; checkpoint()
        pointer = delivery / 'current.json'
        pointer_value = json.loads(local_path(pointer, regular=True).read_text()); pointer_value['publication'] = reference(transaction / ('journal-%04d.json' % journal['sequence']))
        atomic_json(pointer, pointer_value)
        return {'status': 'published', 'journal': reference(journal_path), 'family': journal['family'], 'record': request['record']}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        journal['state'] = 'partial_or_blocked'; journal['failure'] = str(exc); checkpoint()
        return {'status': 'partial_or_blocked', 'code': str(exc), 'journal': reference(journal_path),
                'recovery': 'Preserve backups and exact request. Reconcile changed paths; resume only this identical request under a current exact grant. No automatic rollback.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('operation', choices=('build', 'promote', 'publish')); p.add_argument('manifest'); p.add_argument('--binding-json', required=True)
    p.add_argument('--candidate-record'); p.add_argument('--layout-review'); p.add_argument('--publication-request'); p.add_argument('--prior-record')
    a = p.parse_args()
    try:
        binding = json.loads(a.binding_json)
        if a.operation == 'build':
            r = build(ROOT / a.manifest, binding, prior_record_path=ROOT / a.prior_record if a.prior_record else None)
        elif a.operation == 'promote':
            r = promote(ROOT / a.manifest, binding, ROOT / a.candidate_record, ROOT / a.layout_review)
        else:
            r = publish(ROOT / a.manifest, binding, ROOT / a.publication_request)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        r = {'status': 'blocked', 'code': str(exc)}
    print(json.dumps(r)); return 0 if r['status'] in ('awaiting_all_page_review', 'accepted', 'published') else 78
if __name__ == '__main__':
    raise SystemExit(main())
