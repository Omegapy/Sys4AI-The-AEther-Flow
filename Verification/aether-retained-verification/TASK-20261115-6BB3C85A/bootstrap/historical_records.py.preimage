"""Pure retained delivery provenance; never qualifies a current build or writer."""
from source_records import ROOT, load_json, reference, retained_scope, require


def delivery(delivery_ref, reads=None):
    """Verify the immutable v1 manifest, admission, sources, PDF and page review.

    Historical tool/implementation pins describe the old environment. They are
    not executed or compared to a newly installed implementation as a current
    qualification. Their original references remain in the preserved record.
    """
    path = reference(delivery_ref['record'], reads)
    record = load_json(path)
    manifest = load_json(reference(delivery_ref['manifest'], reads))
    require(type(manifest['schema_version']) is int and manifest['schema_version'] == 1,
            'historical_manifest_version')
    require(record['owner'] == manifest['owner'], 'historical_delivery_owner')
    scope = retained_scope(record['owner'], {k: record['owner_admission'][k] for k in ('path','sha256')})
    require(path.is_relative_to(scope), 'historical_record_scope')
    require({k: record['manifest'][k] for k in ('path','sha256')} == delivery_ref['manifest'],
            'historical_manifest_binding')
    require(record['state'] == 'accepted', 'historical_acceptance_missing')
    declared = {d['id']: d for d in manifest['documents']}
    built = {d['id']: d for d in record['documents']}
    require(len(built) == len(record['documents']) and set(built) == set(declared), 'historical_coverage')
    review = load_json(reference({k:record['layout_review'][k] for k in ('path','sha256')}, reads))
    require(review['candidate_record_sha256'] == record['originating_candidate_record_sha256']
            and review['reviewer'] and review['method'], 'historical_review_binding')
    reviewed = {d['id']: d for d in review['documents']}
    require(len(reviewed) == len(review['documents']) and set(reviewed) == set(built), 'historical_review_coverage')
    for identity, doc in built.items():
        require({(r['path'],r['sha256']) for r in doc['sources']} ==
                {(r['path'],r['sha256']) for r in declared[identity]['dependencies']}, 'historical_source_binding')
        for item in doc['sources'] + doc['outputs'] + doc['page_previews']:
            reference({k:item[k] for k in ('path','sha256')}, reads)
        r = reviewed[identity]
        require(doc['page_count'] >= 1 and len(doc['page_previews']) == doc['page_count']
                and r['pages_inspected'] == list(range(1,doc['page_count']+1))
                and r['pdf_sha256'] == doc['outputs'][0]['sha256']
                and r['page_preview_sha256'] == [p['sha256'] for p in doc['page_previews']]
                and r['material_clipping'] is False and r['context_sufficient'] is True,
                'historical_review_failed')
    doc = built.get(delivery_ref['document_id'])
    require(doc is not None and delivery_ref['pdf'] in
            [{k:p[k] for k in ('path','sha256')} for p in doc['outputs']], 'historical_pdf_binding')
    return {'status':'historical', 'record':delivery_ref['record'], 'documents':len(built),
            'current_qualification':False, 'write_lease':False}
