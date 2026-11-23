#!/usr/bin/env python3
"""Admitted native Typst build, all-page promotion and exact-request publication."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from source_records import ROOT


def encoded_json(value):
    """Preserve the existing exact publication-refresh metadata serialization."""
    return (json.dumps(value, indent=2) + '\n').encode()


def atomic_json(path, value):
    """Compatibility for the separately admitted metadata-only refresh owner."""
    import os
    import uuid
    from native_delivery import durable, _fsync_parent
    from source_records import local_path
    path = local_path(path)
    temporary = path.with_name(path.name + '.' + uuid.uuid4().hex + '.tmp')
    durable(temporary, encoded_json(value))
    os.replace(temporary, path); _fsync_parent(path)


def build(manifest_path, binding, *, cancel=None, prior_record_path=None, part_position=None):
    from native_delivery import build as native_build
    return native_build(manifest_path, binding, cancel=cancel, prior_record_path=prior_record_path,
                        part_position=part_position)


def promote(manifest_path, binding, candidate_record, layout_review_path, *, edition_evidence=None):
    from native_delivery import promote as native_promote
    return native_promote(manifest_path, binding, candidate_record, layout_review_path,
                          edition_evidence=edition_evidence)


def publish(manifest_path, binding, request_path):
    from native_delivery import publish as native_publish
    return native_publish(manifest_path, binding, request_path)


def unchanged_document(document, declaration):
    from native_delivery import unchanged_document as unchanged
    return unchanged(document, declaration)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('operation', choices=('build', 'promote', 'publish'))
    p.add_argument('manifest'); p.add_argument('--binding-json', required=True)
    p.add_argument('--candidate-record'); p.add_argument('--layout-review')
    p.add_argument('--publication-request'); p.add_argument('--prior-record')
    p.add_argument('--part-position', type=int); p.add_argument('--edition-evidence')
    a = p.parse_args()
    if a.operation != 'build' and a.part_position is not None:
        p.error('--part-position requires build')
    if a.operation != 'promote' and a.edition_evidence is not None:
        p.error('--edition-evidence requires promote')
    try:
        binding = json.loads(a.binding_json)
        if a.operation == 'build':
            result = build(ROOT / a.manifest, binding, part_position=a.part_position,
                           prior_record_path=ROOT / a.prior_record if a.prior_record else None)
        elif a.operation == 'promote':
            result = promote(ROOT / a.manifest, binding, ROOT / a.candidate_record, ROOT / a.layout_review,
                             edition_evidence=ROOT / a.edition_evidence if a.edition_evidence else None)
        else:
            result = publish(ROOT / a.manifest, binding, ROOT / a.publication_request)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        result = {'status': 'blocked', 'code': str(exc)}
    print(json.dumps(result))
    return 0 if result['status'] in ('part_pending_review', 'edition_assembly_pending', 'awaiting_all_page_review', 'accepted', 'published') else 78


if __name__ == '__main__':
    raise SystemExit(main())
