"""Record the admitted package preparer's public reading and private evidence operands."""

from contextlib import contextmanager
from hashlib import sha256
import json
from pathlib import Path
from posixpath import normpath
import re
import sys
from urllib.parse import urlsplit
from unittest.mock import patch

import edition_delivery as builds
import edition_records as edition
import edition_review as review
import native_delivery as native
from source_records import ROOT, local_path


@contextmanager
def capture_reads(reads):
    selected = set()
    checked, capture, reference = edition._checked_ref, edition._capture, review.reference

    def keep(path):
        file = Path(path)
        if file.is_absolute():
            file = file.relative_to(ROOT)
        assert review._in_scope(file.as_posix(), reads)
        selected.add(file.as_posix())

    def inspect_ref(value, permitted=None):
        path = checked(value, permitted)
        keep(path)
        return path

    def inspect_capture(path, expected=None):
        keep(path)
        return capture(path, expected)

    def inspect_reference(value, permitted=None):
        path = reference(value, permitted)
        keep(value['path'])
        return path

    with patch.object(edition, '_checked_ref', inspect_ref), patch.object(edition, '_capture', inspect_capture), \
            patch.object(review, 'reference', inspect_reference):
        yield selected


def body(file, reads):
    return edition._read_ref(file, reads)


def table_observation(ref, rows, opened):
    table_folder = Path(ref['path']).parent
    root = table_folder.parent if table_folder.name.startswith('root-') else table_folder
    nodes = [native.ref(ROOT / path) for path in sorted(opened)
             if Path(path).is_relative_to(root) and Path(path).name.startswith(('leaf-', 'branch-'))]
    return {'table':ref,'nodes':nodes,'rows':rows}


def audit(binding, selected_work):
    ledger = review._Ledger(binding)
    reads = ledger.reads
    root = ledger.stage(review.PREPARE_STEPS)
    result_dir = root / 'package-checks' / f'{selected_work:02d}'
    observed = review._ref(result_dir / 'owner-observations.json', reads)
    receipt = body(observed, reads)
    assert receipt['binding'] == binding and receipt['position'] == selected_work
    assert (receipt['task_revision'], receipt['task_sha256']) == (ledger.task['revision'], sha256(ledger.raw).hexdigest())
    package_ref, manifest_ref, candidate_ref = [receipt[key] for key in ('package','manifest','candidate')]
    package = edition.read_record(package_ref,'review_package',reads)
    assert (package['candidate'],package['manifest']) == (candidate_ref,manifest_ref)
    candidate = edition.read_record(candidate_ref,'edition_candidate',reads)
    manifest = edition.read_record(manifest_ref,'edition_manifest',reads,family='artifact')
    assert candidate['work_id'] == manifest['work_id'] == receipt['work_id']
    explanation = edition.read_record(manifest['explanation'],'explanation',reads,family='research')
    authors = [explanation[key] for key in ('argument_map','correspondence','content_map','decisions','continuation')]
    logical = manifest['logical_composition']
    folder = Path(package_ref['path']).parent
    authority_ref = review._ref(ROOT / folder / 'authority.json',reads)
    authority = builds._record(authority_ref, 'edition_review_package_authority', 'owner admission package', reads)
    assert authority['package'] == package_ref
    assert authority['admission']['path'] == (folder / 'admission.json').as_posix()
    admissions = [candidate['owner_admission'],authority['admission']]
    for admission in admissions:
        assert native.ref(ROOT / edition._checked_ref(admission,reads)) == admission
    private_native = [observed,candidate_ref,manifest_ref,manifest['companions'],authority_ref]
    binding_ref = edition._record_binding(package_ref)
    alias = None
    with capture_reads(reads) as opened:
        assert body(package_ref,reads) == package
        declared_ref = package['declared_context']
        declared = body(declared_ref,reads)
        profile = edition.read_record(package['reader_profile'],'reader_profile',reads,family='research')
        assert declared['prerequisites'] == profile['prerequisites']
        parts = list(edition.iter_rows(package['ordered_pdfs'],binding_ref,reads=reads,
                                       row_kind='ordered_pdf',subject=candidate_ref,required=True))
        prerequisites = list(edition.iter_rows(declared['prerequisites'],binding_ref,reads=reads,
                                               row_kind='source',subject=logical))
        anchors = list(edition.iter_rows(declared['section_anchors'],binding_ref,reads=reads,
                                         row_kind='source',subject=candidate_ref,required=True))
        for number,row in enumerate(anchors,1):
            anchor = body(row['source'],reads)
            assert set(anchor) == {'position','locator'} and anchor['position'] == row['position'] == number
            assert Path(row['source']['path']).parent == folder/'anchors'
        if receipt['work_id'] == 'aether-flow-dynamics':
            guide = review.reference(package['guide'],reads)
            literal = '[Reader prerequisites](reader-prerequisites.md)'
            assert literal in guide.read_text()
            alias = review._ref(guide.with_name('reader-prerequisites.md'),reads)
            assert any(alias['sha256'] == row['source']['sha256'] for row in prerequisites)
        explicit = [package['guide'],*[row['source'] for row in prerequisites],*[row['pdf'] for row in parts]]
        if alias is not None:
            explicit.append(alias)
        for item in explicit:
            assert edition._checked_ref(item,reads) == item['path']
            review.reference(item,reads)
    subjects = {candidate_ref['path'],logical['path']}
    assert subjects <= opened
    public = opened - {edition.schema_ref(name)['path'] for name in edition.SCHEMAS} - subjects
    withheld = {*[item['path'] for item in [*authors,*admissions,*private_native]],
                logical['path'],manifest['explanation']['path']}
    assert not (public & withheld)
    for path in map(Path,public):
        assert not any(term in path.name.casefold() for term in ('admission','authority','reconstruct','fidelity'))

    pdfs = table_observation(package['ordered_pdfs'],[{key:r[key] for key in ('position','part_id','pdf')} for r in parts],public)
    prereqs = table_observation(declared['prerequisites'],[{'position':r['position'],'document':r['source']} for r in prerequisites],public)
    if alias is not None:
        prereqs['literal_alias'] = alias
    sections = table_observation(declared['section_anchors'],[r['source'] for r in anchors],public)
    sections['count'] = len(anchors)
    guide_path = review.reference(package['guide'],reads)
    links = []
    for label,literal in re.findall(r'\[([^\[\]\r\n]+)\]\(([^()\r\n]+)\)',guide_path.read_text()):
        parts_url = urlsplit(literal)
        if parts_url.scheme or parts_url.netloc or not parts_url.path:
            continue
        project_path = normpath(f"{Path(package['guide']['path']).parent}/{parts_url.path}")
        links.append({'label':label,'literal':literal,'target':project_path,
                      'access':'actual_public_read' if project_path in public else 'metadata_only'})
    layout = []
    for item in review._parts(candidate_ref,candidate,reads):
        ref = item['candidate']
        part = edition.read_record(ref,'part_candidate',reads)
        layout.append({**{key:part[key] for key in ('position','part_id','page_count','page_index','pdf')},
                       'candidate':ref,'page_index_access':'metadata_only'})
    ledger.unchanged()
    audit = {
        'schema_version':1,'kind':'family_reading_package_scope_audit','position':selected_work,
        'work_id':receipt['work_id'],'package':package_ref,'observed':observed,
        'task_revision':ledger.task['revision'],'task_sha256':receipt['task_sha256'],
        'public':{'declared_context':declared_ref,'digest_only':{'candidate_sha256':candidate_ref['sha256'],
                  'logical_composition_sha256':logical['sha256']},'guide':package['guide'],'guide_links':links,
                  'ordered_pdfs':pdfs,'prerequisites':prereqs,'reader_profile':package['reader_profile'],
                  'refs':[native.ref(ROOT/path) for path in sorted(public)],'section_anchors':sections},
        'technical':{'author_argument_operands':authors,'candidate':candidate_ref,'explanation':manifest['explanation'],
                     'layout':layout,'logical_composition':logical,'manifest':manifest_ref},
        'withheld':{'author':authors,'private_native':private_native,'raw_admissions':admissions},
        'checks':{'anchor_count':len(anchors),'pdf_parts':len(parts),'prerequisite_count':len(prerequisites),
                  'public_private_path_intersection':[],
                  'note':'Reopened the exact public reading operands and recorded nested private evidence by its existing attribution.'},
    }
    target = local_path(Path(root) / 'scope-audits')
    with builds._lock(target):
        return builds._keep(target / f'{selected_work:02d}.json',audit)


if __name__ == '__main__':
    raw_binding, position = sys.argv[1:]
    print(json.dumps(audit(json.loads(raw_binding),int(position))),flush=True)
