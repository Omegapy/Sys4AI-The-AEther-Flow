from pathlib import Path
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
a=s.index("                    if re.findall");b=s.index("                    previous =",a)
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
