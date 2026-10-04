from pathlib import Path
p=Path('tools/physics/validate_delivery.py');s=p.read_text().replace("from run_confined import ROOT, MAXIMA, ConfinementError, admitted_scope, retained_scope, local_path, verify_tool_pin", "from run_confined import MAXIMA, verify_tool_pin\nfrom source_records import ROOT, admitted_scope, retained_scope, local_path, task_provider")
s=s.replace("retained_scope(binding, admission)","retained_scope(binding, {k: admission[k] for k in ('path', 'sha256')})")
s=s.replace("    m = json.loads(p.read_text())", "    if p.stat().st_size > 250000:\n        raise DeliveryError('bounded_manifest_size')\n    m = json.loads(p.read_text())",1)
s=s.replace("            if set(bib) != {'style', 'databases'} or bib['style'] != 'plain' or not bib['databases']:\n                raise DeliveryError('bibliography_profile')\n            if any((name + '.bib').casefold() not in logical or logical[(name + '.bib').casefold()]['role'] != 'bibliography' for name in bib['databases']):\n                raise DeliveryError('bibliography_dependency')",'''            if set(bib) != {'backend', 'style', 'databases', 'generated'} or bib['backend'] != 'biber' or bib['style'] != 'apa' or not bib['databases']:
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
                raise DeliveryError('unused_generated_bibliography')''')
a=s.index('\ndef load_manifest(')
s=s[:a]+'''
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
    if before.strip() != r'\\begin{filecontents*}[overwrite,noheader]{\\jobname.bib}' or after.strip() != r'\\end{filecontents*}' or row['path'] != 'document.bib':
        raise DeliveryError('generated_filecontents_boundary')
    return content


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()

''' + s[a:]
s=s.replace("    byid = {d['id']: d for d in record['documents']}","    byid = {d['id']: d for d in record['documents']}\n    if len(byid) != len(record['documents']):\n        raise DeliveryError('duplicate_record_document')")
s=s.replace("        if not built or built['expected_pdf'] != declared['expected_pdf']:","        if not built or built['expected_pdf'] != declared['expected_pdf'] or {(r['path'], r['sha256']) for r in built['sources']} != {(r['path'], r['sha256']) for r in declared['dependencies']}:")
s=s.replace("        check_reference(record['layout_review'])", "        review = json.loads(check_reference(record['layout_review']).read_text())\n        validate_review(record, review, record.get('originating_candidate_record_sha256'))")
a=s.index('\ndef freshness(')
s=s[:a]+'''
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

''' + s[a:]
p.write_text(s)
p=Path('tools/physics/build.py');s=p.read_text();s=s.replace('from validate_delivery import DeliveryError, load_manifest, reference, sha, inspect_current, check_reference','from validate_delivery import DeliveryError, load_manifest, reference, sha, inspect_current, check_reference, embedded_bibliography, validate_review\nfrom source_records import task_provider')
s=s.replace("'tools/physics/schema/artifact-manifest-v1.json')", "'tools/physics/schema/artifact-manifest-v1.json', 'tools/physics/source_records.py')")
s=s.replace("'document.toc', 'document.out')", "'document.toc', 'document.out', 'document.bcf', 'document.run.xml')")
s=s.replace('RECORD_BYTES_MAX = 2 * 1024 * 1024',"RECORD_BYTES_MAX = 1_000_000  # The actual installed Task owner MAX_JSON_BYTES, rechecked at admission.")
a=s.index('    # BibTeX reports');b=s.index('    required = ',a)
s=s[:a]+'''    # Biber consumes .bcf plus exact declared full .bib logical paths.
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
''' + s[b:]
s=s.replace("    generated = {str((job / name).resolve()) for name in (*SLOTS, 'document.bbl', 'document.blg')}","    generated = {str((job / name).resolve()) for name in (*SLOTS, 'document.bbl', 'document.blg')}\n    if document['bibliography']:\n        generated.update(str((job / r['path']).resolve()) for r in document['bibliography']['generated'])")
s=s.replace("    task_source = local_path(ROOT / binding['task_path'], regular=True)","    task_source = local_path(ROOT / binding['task_path'], regular=True)\n    if task_provider().MAX_JSON_BYTES != RECORD_BYTES_MAX:\n        raise DeliveryError('owner_snapshot_bound_changed')\n    # Preflight actual tool qualification before creating a failed staging attempt.\n    Session(binding=binding, limits=m['limits'])")
s=s.replace("    owner_snapshot.write_bytes(snapshot_bytes)","    owner_snapshot.write_bytes(snapshot_bytes)")
s=s.replace("              'delivery_id': m['delivery_id']", "              'delivery_id': m['delivery_id']")
s=s.replace("'owner_admission': reference(owner_snapshot)","'owner_admission': {k: reference(owner_snapshot)[k] for k in ('path', 'sha256')}")
s=s.replace("            for name in (*SLOTS, 'document.bbl'", "            generated_paths = []\n            if document['bibliography']:\n                for generated in document['bibliography']['generated']:\n                    dest = local_path(job / generated['path']); dest.parent.mkdir(parents=True, exist_ok=True)\n                    content = embedded_bibliography(generated)\n                    if copied + len(content) >= session_bytes:\n                        raise DeliveryError('generated_staging_budget')\n                    dest.write_bytes(content); copied += len(content); generated_paths.append(dest)\n            for name in (*SLOTS, 'document.bbl'",1)
s=s.replace("[ *staged", "[*staged")
s=s.replace("                     [*staged, job / 'document.bbl'], [job / n for n in SLOTS], job, runs, cancel)","                     [*staged, job / 'document.bbl'], [*[job / n for n in SLOTS], *generated_paths], job, runs, cancel)")
a=s.index("                    if re.findall(r'\\bibstyle");b=s.index("                    previous =",a)
s=s[:a]+'''                    import xml.etree.ElementTree as ET
                    tree = ET.parse(job / 'document.bcf').getroot()
                    databases = [n.text for n in tree.iter() if n.tag.endswith('}datasource')]
                    if sorted(databases) != sorted(bib['databases']):
                        raise DeliveryError('bibliography_bcf_contract')
                    for generated in bib['generated']:
                        if (job / generated['path']).read_bytes() != embedded_bibliography(generated):
                            raise DeliveryError('generated_bibliography_changed')
                    bibinputs = [job / 'document.bcf', *[job / x for x in bib['databases']]]
                    _run(session, 'biber', ['document'], bibinputs, [job / 'document.bbl', job / 'document.blg'], job, runs, cancel)
''' + s[b:]
s=s.replace("'bounds_observed': {'engine_passes': session.passes", "'bounds_observed': {'bibliography_passes': session.bibliography_passes, 'engine_passes': session.passes")
a=s.index("    if set(review) != ");b=s.index("    edition = ",a);s=s[:a]+"    validate_review(record, review, sha(candidate_record))\n"+s[b:]
# Preserve the original candidate record rather than overwriting it during acceptance.
s=s.replace("    write_json(candidate_record, record)\n    os.rename(attempt, edition)","    write_json(attempt / 'accepted-record.json', record)\n    os.rename(attempt, edition)")
s=s.replace("edition / 'record.json'", "edition / 'accepted-record.json'")
p.write_text(s)
