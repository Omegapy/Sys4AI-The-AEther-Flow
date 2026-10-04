#!/usr/bin/env python3
"""Renew the one approved schema-reference-only family publication binding."""
from __future__ import annotations
import argparse
import copy
import json
import os
from pathlib import Path
import uuid

from source_records import ROOT, admitted_scope, local_path, retained_scope
from validate_delivery import DeliveryError, check_reference, freshness, reference, sha
from build import atomic_json, encoded_json

REQUEST = {'path': 'Verification/aether-initialization/qualification-manager/publication-refresh-closure-v9.json',
           'sha256': '3fd11c8e78a13c7cd77db0c68efe437479b2b5e0823909268cf34ad4897a680f'}
CORRECTION = {'path': 'Verification/aether-initialization/research-records/result-v5.json',
              'sha256': 'bfbad676a42791036a12d94a5a8b7a0b3e54b830863be1b07ef5dd0fdde144ee'}
MAX_BYTES = 250000


def require(condition, code):
    if not condition:
        raise DeliveryError(code)


def two(ref):
    return {key: ref[key] for key in ('path', 'sha256')}


def read_json(ref):
    path = local_path(check_reference(ref), regular=True)
    require(path.stat().st_size <= MAX_BYTES, 'refresh_record_size')
    return json.loads(path.read_text())


def schema_only_delta(before, after, old_schema, new_schema):
    old, new = json.loads(before), json.loads(after)
    require(old['schema'] == old_schema and new['schema'] == new_schema, 'refresh_schema_reference')
    expected = copy.deepcopy(old); expected['schema'] = new_schema
    require(expected == new, 'refresh_family_delta')
    source, target = old_schema['sha256'].encode(), new_schema['sha256'].encode()
    require(before.count(source) == 1 and before.replace(source, target, 1) == after,
            'refresh_family_byte_delta')
    return new


def confined_paths(scope, delivery, pointer, journal):
    for path in (delivery, pointer, journal):
        require(local_path(path).is_relative_to(scope), 'refresh_write_scope')
    require(pointer == delivery / 'current.json' and journal.parent.is_relative_to(delivery / 'publications'),
            'refresh_destination')


def inspect_request():
    """Read-only exact request inspection; it creates no current write authority."""
    request = read_json(REQUEST); correction = read_json(CORRECTION)
    for ref in request['protected_implementation']:
        check_reference(ref)
    old_path = local_path(check_reference(request['original_family_snapshot']), regular=True)
    family_path = local_path(check_reference(request['corrected_family']), regular=True)
    check_reference(request['new_schema'])
    family = schema_only_delta(old_path.read_bytes(), family_path.read_bytes(), request['old_schema'], request['new_schema'])
    changes = {row['path']: row for row in correction['changed_files']}
    prefix = 'Projects/' + ROOT.name + '/'
    for name, before, after in (('Research/manuscript-family.json', request['original_family_snapshot'], request['corrected_family']),
                                ('tools/physics/schema/research-manifest-v1.json', request['old_schema'], request['new_schema'])):
        change = changes.get(prefix + name, {})
        require(change.get('before_sha256') == before['sha256'] and change.get('sha256') == after['sha256'],
                'refresh_correction_provenance')
    record = read_json(request['accepted_record']); old = read_json(request['old_publication'])
    require(record['state'] == 'accepted' and old['state'] == 'published' and old['owner'] == record['owner'],
            'refresh_original_owner')
    require(record['owner']['assignment'] == 'AETHER-CORPUS', 'refresh_corpus_owner')
    require(two(old['record']) == request['accepted_record'] and two(record['layout_review']) == request['layout_review'],
            'refresh_accepted_version')
    check_reference(request['layout_review']); check_reference(old['request'])
    require(old['family']['path'] == request['corrected_family']['path'] and
            old['family']['sha256'] == request['original_family_snapshot']['sha256'], 'refresh_old_family_binding')
    manifest_path = local_path(check_reference(record['manifest']), regular=True)
    manifest = json.loads(manifest_path.read_text())
    scope = retained_scope(record['owner'], record['owner_admission'])
    delivery = local_path(ROOT / manifest['delivery_root'])
    pointer_path = local_path(ROOT / request['pointer']['path'], regular=True)
    journal_path = local_path(check_reference(request['old_publication']).parent /
                              ('journal-schema-' + REQUEST['sha256'][:16] + '.json'))
    confined_paths(scope, delivery, pointer_path, journal_path)
    steps = {step['path']: step for step in old['steps']}
    require(len(steps) == len(old['steps']) == len(family['documents']) == len(record['documents']) == 9,
            'refresh_pdf_coverage')
    built = {row['id']: row for row in record['documents']}
    for document in family['documents']:
        step = steps.get(document['pdf_path']); produced = built.get(document['document_id'])
        require(step and produced and step['state'] == 'published' and
                step['candidate_sha256'] == produced['outputs'][0]['sha256'], 'refresh_pdf_binding')
        check_reference({'path': step['path'], 'sha256': step['candidate_sha256']})
    # Explicit record selection revalidates all source/runtime/implementation,
    # run/detail, PDF/render and all-page-review gates without treating the known
    # old publication-family digest as an accepted new binding.
    state = freshness(manifest_path, record['owner'], checkpoint='final_delivery',
                      record_path=ROOT / request['accepted_record']['path'])
    require(state['status'] == 'current' and two(state['record']) == request['accepted_record'],
            'refresh_accepted_delivery_stale')
    pointer = json.loads(pointer_path.read_text())
    existing = None
    if sha(pointer_path) == request['pointer']['sha256']:
        require(two(pointer['publication']) == request['old_publication'] and
                two(pointer['record']) == request['accepted_record'] and
                two(pointer['manifest']) == two(record['manifest']), 'refresh_pointer_binding')
        prior_pointer = pointer
    else:
        require(journal_path.exists() and two(pointer.get('publication', {})) == two(reference(journal_path)),
                'refresh_pointer_changed')
        existing = read_json(reference(journal_path)); prior_pointer = existing['refresh']['previous_pointer']
        require(sha_bytes(encoded_json(prior_pointer)) == request['pointer']['sha256'], 'refresh_prior_pointer')
        expected = copy.deepcopy(prior_pointer); expected['publication'] = reference(journal_path)
        require(pointer == expected, 'refresh_pointer_changed')
    return request, record, old, family_path, scope, delivery, pointer_path, journal_path, prior_pointer, existing


def sha_bytes(data):
    import hashlib
    return hashlib.sha256(data).hexdigest()


def immutable_journal(path, value):
    data = encoded_json(value); require(len(data) <= MAX_BYTES, 'refresh_journal_size')
    if path.exists():
        require(local_path(path, regular=True).read_bytes() == data, 'refresh_journal_collision')
        return reference(path)
    temporary = local_path(path.with_name(path.name + '.' + uuid.uuid4().hex + '.tmp'))
    descriptor = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    try:
        with os.fdopen(descriptor, 'wb') as output:
            output.write(data); output.flush(); os.fsync(output.fileno())
        os.link(temporary, path, follow_symlinks=False)  # Exclusive atomic publication.
        directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        temporary.unlink(missing_ok=True)
    return reference(path)


def refresh(binding):
    request, record, old, family_path, scope, delivery, pointer_path, journal_path, prior_pointer, existing = inspect_request()
    require(binding == record['owner'], 'refresh_original_native_owner_required')
    require(admitted_scope(binding) == scope, 'refresh_current_owner_scope')
    task = json.loads((ROOT / binding['task_path']).read_text())
    actor = task['orchestration']['assignments'][binding['assignment']]
    require(REQUEST in actor['context'] and two(reference(Path(__file__).resolve())) in actor['context'],
            'refresh_exact_inputs_required')
    helper = reference(Path(__file__).resolve())
    renewed = copy.deepcopy(old)
    renewed.update(family=reference(family_path), sequence=old['sequence'] + 1,
                   previous_publication=request['old_publication'])
    renewed['refresh'] = {'request': REQUEST, 'correction': CORRECTION, 'helper': helper,
                          'previous_family_snapshot': request['original_family_snapshot'],
                          'previous_pointer': prior_pointer, 'old_schema': request['old_schema'],
                          'new_schema': request['new_schema'],
                          'operation': 'Exact schema-reference-only renewal; no PDF/family/build/review mutation.',
                          'currentness': 'Effective only when current.json selects this exact immutable journal.'}
    if existing is not None:
        require(existing == renewed, 'refresh_existing_journal_changed')
        return {'status': 'already_refreshed', 'publication': reference(journal_path), 'pointer': reference(pointer_path)}
    # Recheck the exact owner and mutation preconditions after the read-only
    # evidence pass. Native single-writer ownership is cooperative, not OS auth.
    admitted_scope(binding)
    check_reference(request['pointer']); check_reference(request['corrected_family'])
    check_reference(request['old_publication']); check_reference(request['accepted_record'])
    journal_ref = immutable_journal(journal_path, renewed)
    check_reference(request['pointer']); check_reference(request['corrected_family'])
    pointer = copy.deepcopy(prior_pointer); pointer['publication'] = journal_ref
    atomic_json(pointer_path, pointer)
    return {'status': 'refreshed', 'publication': journal_ref, 'pointer': reference(pointer_path),
            'accepted_record_unchanged': request['accepted_record'], 'family': reference(family_path)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=('check', 'apply')); parser.add_argument('--binding-json')
    args = parser.parse_args()
    try:
        if args.operation == 'check':
            data = inspect_request()
            result = {'status': 'metadata_checked_no_write', 'request': REQUEST, 'required_original_owner': data[1]['owner'],
                      'new_journal_path': str(data[7].relative_to(ROOT))}
        else:
            require(args.binding_json is not None, 'refresh_binding_required')
            result = refresh(json.loads(args.binding_json))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        result = {'status': 'blocked', 'code': str(exc)}
    print(json.dumps(result)); return 78 if result['status'] == 'blocked' else 0


if __name__ == '__main__':
    raise SystemExit(main())
