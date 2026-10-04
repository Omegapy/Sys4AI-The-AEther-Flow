#!/usr/bin/env python3
"""Direct-engine staged mathematics delivery; explicit page review precedes promotion."""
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
from validate_delivery import DeliveryError, load_manifest, reference, sha, inspect_current, check_reference

IMPLEMENTATION = ('tools/mathematics/build.py', 'tools/mathematics/validate_delivery.py', 'tools/mathematics/run_confined.py', 'tools/mathematics/schema/artifact-manifest-v1.json')
SLOTS = ('document.aux', 'document.log', 'document.pdf', 'document.fls', 'document.toc', 'document.out')
FATAL = re.compile(r'(?:There were undefined references|There were undefined citations|Reference .+ undefined|Citation .+ undefined|Missing character:)', re.I)
LAYOUT = re.compile(r'Overfull \\[hv]box[^\n]*')
RECORD_BYTES_MAX = 2 * 1024 * 1024
# Exact actual shared inputs plus these bounded future metadata slots are
# suballocated before any copy. Actual retained sizes are recorded at each gate.
METADATA_OUTPUT_RESERVATION = 3 * RECORD_BYTES_MAX  # provenance, review, pointer

def encoded_json(value):
    return (json.dumps(value, indent=2) + '\n').encode()

def write_json(path, value):
    p = local_path(path)
    data = encoded_json(value)
    if len(data) > RECORD_BYTES_MAX:
        raise DeliveryError('bounded_record_size')
    p.write_bytes(data)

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
        if record_bytes > RECORD_BYTES_MAX or review_bytes > RECORD_BYTES_MAX:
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
            total = size + known + record_bytes + review_bytes + pointer_bytes
            if total > selected_limit:
                raise DeliveryError('complete_retained_staging_budget')
            rows.append({'id': ident, 'job_file_bytes': size, 'shared_input_and_owner_snapshot_bytes': known,
                         'shared_provenance_review_pointer_bytes': record_bytes + review_bytes + pointer_bytes,
                         'total_retained_bytes': total, 'approved_limit_bytes': selected_limit})
        accounting['documents'] = rows
        if previous == (accounting['provenance_bytes'], accounting['pointer_bytes'], rows):
            return
    raise DeliveryError('metadata_accounting_did_not_settle')

def _run(session, tool, args, inputs, outputs, cwd, runs, cancel):
    row = session.run(tool, [str(x) for x in args], inputs=inputs, outputs=outputs, cwd=cwd, cancel=cancel)
    runs.append(row)
    if row['status'] != 'passed' or row.get('exit_code') != 0:
        raise DeliveryError('bounded_tool:' + tool + ':' + row['status'])
    return row

def observed_dependencies(job, document, profile):
    staged = {str((job / row['logical_path']).resolve()): row for row in document['dependencies']}
    generated = {str((job / name).resolve()) for name in (*SLOTS, 'document.bbl', 'document.blg')}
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
    # BibTeX reports its database/style separately from TeX's recorder.
    if document['bibliography']:
        blg = (job / 'document.blg').read_text(errors='replace')
        style = document['bibliography']['style']
        if 'The style file: ' + style + '.bst' not in blg:
            raise DeliveryError('bibtex_style_observation')
        for name in document['bibliography']['databases']:
            if not re.search(r'Database file #\d+: ' + re.escape(name + '.bib'), blg):
                raise DeliveryError('bibtex_database_observation')
            row = next(r for r in document['dependencies'] if r['logical_path'] == name + '.bib')
            observed[row['path']] = reference(ROOT / row['path']); declared_seen.add(row['logical_path'])
        stylepath = texroot / 'texmf-dist/bibtex/bst/base/plain.bst'
        observed[str(stylepath)] = reference(stylepath)
    required = {row['logical_path'] for row in document['dependencies'] if row['role'] in ('source', 'fragment', 'macro', 'class', 'bibliography', 'figure')}
    if not required <= declared_seen:
        raise DeliveryError('declared_dependency_not_observed:' + ','.join(sorted(required - declared_seen)))
    return list(observed.values()), sorted(declared_seen)

def build(manifest_path, binding, *, cancel=None):
    m, scope = load_manifest(manifest_path, binding)
    delivery = local_path(ROOT / m['delivery_root'])
    profile_path = ROOT / 'control_records/mathematics/tool-profile.json'
    profile = json.loads(profile_path.read_text())
    task_source = local_path(ROOT / binding['task_path'], regular=True)
    if task_source.stat().st_size > RECORD_BYTES_MAX:
        return {'status': 'blocked', 'executed': False, 'code': 'owner_snapshot_size'}
    snapshot_bytes = task_source.read_bytes()
    if len(snapshot_bytes) > RECORD_BYTES_MAX:
        return {'status': 'blocked', 'executed': False, 'code': 'owner_snapshot_size'}
    shared_known = len(snapshot_bytes) + Path(manifest_path).stat().st_size + profile_path.stat().st_size
    shared_known += sum((ROOT / x).stat().st_size for x in IMPLEMENTATION)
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
              'delivery_id': m['delivery_id'], 'version': m['version'], 'owner_admission': reference(owner_snapshot), 'implementation': [reference(ROOT / x) for x in IMPLEMENTATION],
              'tool_profile': reference(profile_path), 'tools': profile['tools'], 'trusted_configuration': profile['packages_formats_and_trusted_config'],
              'limits': m['limits'], 'documents': [], 'layout_review': None,
              'staging_accounting': {'shared_known_input_bytes': shared_known, 'owner_snapshot_bytes': len(snapshot_bytes),
                                     'bounded_metadata_reservation_bytes': METADATA_OUTPUT_RESERVATION,
                                     'session_staging_limit_bytes': session_bytes,
                                     'diagnostics': 'Raw process diagnostics are included in the bounded serialized provenance; Session also conservatively counts retained raw buffers.'},
              'source_immutability': 'Declared canonical inputs are copied and hashed; engine processes write only predeclared staging slots. No canonical or reviewed source is edited.',
              'authority': 'Cooperative-v1 current Task/assignment lease; no Task, research, review, knowledge or external distribution acceptance.'}
    current_runs = []
    try:
        for document in m['documents']:
            job = attempt / 'documents' / document['id']; job.mkdir(parents=True)
            effective_limits = dict(m['limits'], staging_output_bytes=session_bytes)
            session = Session(binding=binding, limits=effective_limits)
            staged = []
            copied = 0
            for row in document['dependencies']:
                logical = Path(row['logical_path'])
                if logical.name in (*SLOTS, 'document.bbl', 'document.blg', 'text.txt', 'inspect-slot') or logical.parts[0] in ('tex-cache', 'empty-config') or re.fullmatch(r'page-\d+\.png', logical.name):
                    raise DeliveryError('source_output_collision')
                dest = local_path(job / logical); dest.parent.mkdir(parents=True, exist_ok=True)
                copied += bounded_copy(ROOT / row['path'], dest, session_bytes - copied, row['sha256'],
                                       deadline=session.started + session.limits['total_seconds'], cancel=cancel)
                staged.append(dest)
            for name in (*SLOTS, 'document.bbl', 'document.blg', 'text.txt', 'inspect-slot'):
                (job / name).touch()
            runs = []; current_runs = runs; previous = None; converged = False
            for index in range(int(m['limits']['engine_passes'])):
                _run(session, 'tex_engine', ['--jobname=document', str(job / document['entrypoint'])],
                     [*staged, job / 'document.bbl'], [job / n for n in SLOTS], job, runs, cancel)
                auxiliary = (job / 'document.aux').read_text(errors='replace')
                if index == 0 and document['bibliography']:
                    bib = document['bibliography']
                    if re.findall(r'\\bibstyle\{([^}]+)\}', auxiliary) != [bib['style']] or re.findall(r'\\bibdata\{([^}]+)\}', auxiliary) != [','.join(bib['databases'])]:
                        raise DeliveryError('bibliography_aux_contract')
                    bibinputs = [job / 'document.aux', *[job / (x + '.bib') for x in bib['databases']]]
                    _run(session, 'bibtex', ['document'], bibinputs, [job / 'document.bbl', job / 'document.blg'], job, runs, cancel)
                    previous = sha(job / 'document.aux'); continue
                current = sha(job / 'document.aux')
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
            doc = {'id': document['id'], 'kind': document['kind'], 'audience': document['audience'], 'owner': document['owner'],
                   'source_version': document['source_version'], 'expected_pdf': document['expected_pdf'],
                   'argument_status': document['argument_status'], 'mathematical_review_refs': document['mathematical_review_refs'],
                   'editorial_review_refs': document['editorial_review_refs'],
                   'sources': [reference(ROOT / r['path']) for r in document['dependencies']],
                   'editable_source_bundle': [reference(p) for p in staged], 'observed_dependencies': observed,
                   'declared_observed_logical_paths': seen, 'outputs': [reference(job / 'document.pdf'), *[reference(p) for p in sorted(job.rglob('*')) if p.is_file() and p != job / 'document.pdf']],
                   'page_count': count, 'page_previews': [reference(p) for p in previews], 'runs': runs,
                   'final_diagnostics': {'fatal': [], 'layout_warnings': LAYOUT.findall(log), 'log': reference(job / 'document.log')},
                   'bounds_observed': {'engine_passes': session.passes, 'elapsed_seconds': runs[-1]['elapsed_seconds'],
                                      'maximum_process_rss_bytes': max(r['peak_rss_bytes'] for r in runs),
                                      'staging_and_diagnostics_bytes': runs[-1]['staging_and_diagnostics_bytes']}}
            record['documents'].append(doc)
        record['state'] = 'awaiting_all_page_review'
        record['build_completed_at'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        staging_accounting(record, attempt, m['limits']['staging_output_bytes'])
        write_json(attempt / 'record.json', record)
        return {'status': 'awaiting_all_page_review', 'record': reference(attempt / 'record.json'), 'attempt': str(attempt.relative_to(ROOT)), 'page_counts': {d['id']: d['page_count'] for d in record['documents']}}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        failure = {'state': 'failed', 'manifest': reference(manifest_path), 'code': str(exc), 'completed_documents': record['documents'], 'last_document_runs': current_runs,
                   'staging_accounting': record['staging_accounting'],
                   'source_preservation': 'Canonical sources untouched; failed staging and bounded diagnostics retained. No partial accepted output set.'}
        pointer = delivery / 'current.json'
        previous = None
        if pointer.exists():
            previous = json.loads(local_path(pointer, regular=True).read_text())
            previous['delivery_status'] = 'historical_stale'
            # Only an in-memory byte-size estimate; the actual failure digest is
            # computed from the written evidence before any pointer publication.
            previous['latest_failure'] = {'path': str((attempt / 'failure.json').relative_to(ROOT)),
                                          'sha256': sha(manifest_path), 'bytes': len(encoded_json(failure))}
        staging_accounting(failure, attempt, m['limits']['staging_output_bytes'], pointer=previous, pointer_ref_key='latest_failure')
        write_json(attempt / 'failure.json', failure)
        if previous is not None:
            previous['latest_failure'] = reference(attempt / 'failure.json')
            atomic_json(pointer, previous)
        return {'status': 'failed', 'code': str(exc), 'failure': reference(attempt / 'failure.json'), 'attempt': str(attempt.relative_to(ROOT))}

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
    if set(review) != {'candidate_record_sha256', 'reviewer', 'method', 'documents'} or review['candidate_record_sha256'] != sha(candidate_record) or not review['reviewer'] or not review['method']:
        raise DeliveryError('layout_review_version')
    if len(review['documents']) != len(record['documents']):
        raise DeliveryError('layout_review_coverage')
    reviewed = {r['id']: r for r in review['documents']}
    for doc in record['documents']:
        r = reviewed.get(doc['id'])
        if not r or r['pdf_sha256'] != doc['outputs'][0]['sha256'] or r['page_preview_sha256'] != [p['sha256'] for p in doc['page_previews']] or r['pages_inspected'] != list(range(1, doc['page_count'] + 1)) or r['material_clipping'] is not False or r['context_sufficient'] is not True or not r['findings']:
            raise DeliveryError('layout_review_failed_or_incomplete')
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
                           'record': {'path': str((edition / 'record.json').relative_to(ROOT)),
                                      'sha256': record['originating_candidate_record_sha256'], 'bytes': len(encoded_json(record))},
                           'history': history, 'manifest': reference(manifest_path)}
    staging_accounting(record, attempt, m['limits']['staging_output_bytes'],
                       review_bytes=reviewpath.stat().st_size, pointer=prospective_pointer)
    write_json(candidate_record, record)
    os.rename(attempt, edition)  # One complete directory publication, no per-PDF replacement.
    recordref = reference(edition / 'record.json')
    prospective_pointer['record'] = recordref
    atomic_json(pointer, prospective_pointer)
    return {'status': 'accepted', 'record': recordref, 'current_pointer': reference(pointer), 'edition': str(edition.relative_to(ROOT))}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('operation', choices=('build', 'promote')); p.add_argument('manifest'); p.add_argument('--binding-json', required=True)
    p.add_argument('--candidate-record'); p.add_argument('--layout-review')
    a = p.parse_args()
    try:
        binding = json.loads(a.binding_json)
        r = build(ROOT / a.manifest, binding) if a.operation == 'build' else promote(ROOT / a.manifest, binding, ROOT / a.candidate_record, ROOT / a.layout_review)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        r = {'status': 'blocked', 'code': str(exc)}
    print(json.dumps(r)); return 0 if r['status'] in ('awaiting_all_page_review', 'accepted') else 78
if __name__ == '__main__':
    raise SystemExit(main())
