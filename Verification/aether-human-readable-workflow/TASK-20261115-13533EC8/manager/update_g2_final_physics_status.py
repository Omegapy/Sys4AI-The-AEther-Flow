"""Refresh the task's selected reader guidance from the actual family release."""
import hashlib
import json
import os
from pathlib import Path
from stat import S_IMODE
import sys

import edition_delivery as delivery
import edition_records as edition
import native_delivery as native
import records_v2 as legacy
from source_records import ROOT, admitted_scope, reference, task_record


STATUS = 'docs/physics-status-and-capabilities.md'
FAMILY = 'Research/manuscript-family.json'
PILOT = 'Research/Problems/observer-rest-projector/migration-v2/research-manifest-v3.json'
OLD_PILOT = 'Research/Problems/observer-rest-projector/migration-v2/research-manifest.json'


def link(label, path):
    return f'[{label}]({os.path.relpath(path, Path(STATUS).parent)})'


def pair_parts(documents, reads):
    rows = []
    for position, doc in enumerate(documents, 1):
        assert doc['visual_status']=='every_page_reviewed_current'
        desc = doc['current_edition']
        installed = edition.read_record(desc,'published_edition',reads)
        assert installed['work_id']==doc['document_id']
        accepted = installed['accepted_edition']
        accepted_record = edition.read_record(accepted,'accepted_edition',reads)
        parts = edition.iter_rows(accepted_record['part_results'],edition._record_binding(accepted),
            reads=reads,row_kind='part_result',subject=accepted_record['manifest'],required=True)
        product = edition.iter_rows(installed['installed_parts'],edition._record_binding(desc),
            reads=reads,row_kind='installed_part',subject=accepted,required=True)
        current = []
        for original, selected in edition._joined_rows(parts,product,'edition_status_complete_part_set'):
            built = edition.read_record(original['candidate'],'part_candidate',reads)
            assert built['part_id']==selected['part_id'] and built['position']==selected['position']
            assert built['pdf']['sha256']==selected['pdf']['sha256'] and built['pdf_bytes']==selected['bytes']
            path = ROOT / edition._checked_ref(selected['pdf'],reads)
            assert path.stat().st_size==selected['bytes'] and S_IMODE(path.stat().st_mode)==selected['mode']
            current.append({'pdf':selected['pdf'],'pages':built['page_count']})
        assert current and all(row['pages']>0 for row in current)
        manifest = edition.read_record(accepted_record['manifest'],'edition_manifest',reads,family='artifact')
        assert doc['entrypoint']==legacy.composition(manifest['logical_composition'],reads)['entrypoint']
        reference(installed['reading_guide'],reads)
        rows.append({'position':position,'work':doc['document_id'],'title':manifest['title'],
                     'guide':installed['reading_guide'],'parts':current})
    return rows


def replacement(text, start, end, updated):
    assert text.count(start)==1 and text.count(end)==1
    left, section = text.split(start,1)
    _, right = section.split(end,1)
    return left + updated + end + right


def current_text(before, selected, family, rows):
    source = family['documents'][0]['entrypoint']['path']
    guide = family['reading_guide']['path']
    first = len(rows[0]['parts'])
    intro = (
        f"Start with the {link('family reading guide', guide)}. It gives the order of the "
        f"{first} comprehensive parts, the eight companion works, and the exact editable sources. "
        f"The {link('comprehensive Typst composition', source)} keeps the source assumptions "
        "and the adopted GR benchmark distinct. Its Foundations chapter states the research modes "
        "and the limits of the current results.\n\n"
    )
    text = replacement(before,'Read the [comprehensive manuscript source]','The Project app is a reader.',intro)
    physical = sum(len(row['parts']) for row in rows)
    pages = sum(part['pages'] for row in rows for part in row['parts'])
    lines = [
        f"The {link('current family record', FAMILY)} selects nine local editions across "
        f"{physical} PDF parts and {pages} independently observed pages. "
        f"The {link('family reading guide', guide)} links the current editable sources and PDFs. "
        f"The {link('legacy comprehensive PDF', 'aether-flow-ontology/aether_flow_ontology.pdf')} opens Part 1. "
        f"The {link('prior complete family guide', selected['archival_guide']['path'])} retains all nine earlier PDFs.",
        f"The {link('current projector and Dynamics pilot', PILOT)} links the complete two-part demonstration. "
        f"The {link('earlier projector manifest', OLD_PILOT)} retains the original version and separate incomplete example. "
        "The projector proof keeps its ordered algebraic scope in the adopted setting. Source-to-GR recovery "
        "and formal verification of the pilot’s upstream variation remain open. Project publication is local. Journal submission "
        "and external distribution require separate authorization.",
        '',
        '| Delivered work and guide | PDF parts | Reviewed pages |',
        '| --- | ---: | ---: |',
    ]
    for row in rows:
        title = row['title'].replace('|','\\|')
        count = sum(part['pages'] for part in row['parts'])
        lines.append(f"| {link(title,row['guide']['path'])} | {len(row['parts'])} | {count} |")
    lines.extend(('', ''))
    text = replacement(text,'The [family record](../Research/manuscript-family.json) identifies all nine',
                       'The [ten retained formal-reader observations]', '\n'.join(lines))
    evidence = (
        f"- {link('Current family delivery and owner readback',selected['publication_observation']['path'])}\n"
        f"- {link('Current nine-work edition and reading order',FAMILY)}\n"
        f"- {link('Current projector and Dynamics pilot',PILOT)}\n"
        f"- {link('Earlier projector and incomplete-example records',OLD_PILOT)}\n"
    )
    start = '- [Current scientific correspondence for all nine papers]'
    end = '- [Current source-boundary audit record]'
    original = text.split(start,1)[1].split(end,1)[0]
    older = [line for line in (start+original).splitlines() if line]
    assert len(older)==4
    history = older[0].replace('Current scientific correspondence','Earlier migration scientific correspondence')
    journal = older[2].replace('Family publication recovery journal','Earlier migration publication recovery journal')
    return replacement(text,start,end,evidence+history+'\n'+journal+'\n')


def main(raw_binding, selection_path):
    binding = json.loads(raw_binding)
    scope = admitted_scope(binding)
    task = task_record(binding)
    owner = task['orchestration']['assignments'][binding['assignment']]
    subtask = task['orchestration']['subtasks'][owner['subtask_id']]
    assert subtask['baseline']['requirements'][0]=='PLAN-20261115-1065D00E r2 / TASK-026'
    assert STATUS in owner['fit']['writes']
    selected_ref, = [item for item in owner['context'] if item['path']==selection_path]
    reads = owner['fit']['reads']
    selected = edition._read_ref(selected_ref,reads)
    assert selected['family']['path']==FAMILY and selected['pilot']['path']==PILOT
    assert selected['previous_pilot']['path']==OLD_PILOT
    observation = edition._read_ref(selected['publication_observation'],reads)
    assert observation['actual_pointer']==selected['family'] and observation['archival_guide']==selected['archival_guide']
    assert observation['installed_owner']['status']=='valid_current_family_inventory'
    assert observation['installed_owner']['publication_state']=='published' and observation['installed_owner']['pending'] is None
    for key in ('pilot','previous_pilot','archival_guide'):
        reference(selected[key],reads)
    family = edition.read_record(selected['family'],'family',reads,family='research')
    assert tuple(row['document_id'] for row in family['documents'])==tuple(legacy.FAMILY_OUTPUTS)
    reference(family['reading_guide'],reads)
    rows = pair_parts(family['documents'],reads)
    assert [part['pdf'] for row in rows for part in row['parts']]==observation['installed_pdfs']
    prior = reference(selected['status_preimage'],reads).read_bytes()
    new = current_text(prior.decode(),selected,family,rows).encode()
    assert prior!=new
    file = ROOT / STATUS
    assert not any(path.is_symlink() for path in (file,*file.parents))
    mode = selected['status_mode']
    with delivery._lock(scope/'status-guidance'):
        assert task_record(binding)==task
        existing = file.read_bytes()
        assert S_IMODE(file.stat().st_mode)==mode
        if existing!=new:
            assert existing==prior and file.stat().st_nlink==1
            pending = scope/'status-guidance'/'physics-status-and-capabilities.pending.md'
            if not pending.exists():
                native.durable(pending,new)
            with os.fdopen(os.open(pending,os.O_RDONLY|os.O_NOFOLLOW),'rb') as stream:
                assert stream.read()==new
                os.fchmod(stream.fileno(),mode)
                os.fsync(stream.fileno())
            assert file.read_bytes()==prior and S_IMODE(file.stat().st_mode)==mode
            assert task_record(binding)==task
            os.replace(pending,file)
            native._fsync_parent(file)
        actual = native.ref(file)
        assert actual['sha256']==hashlib.sha256(new).hexdigest() and file.read_bytes()==new
        assert S_IMODE(file.stat().st_mode)==mode and task_record(binding)==task
        output = delivery._keep(scope/'status-guidance'/'observation.json',{
            'revision':task['revision'],'owner':binding,'input':selected_ref,
            'prior':selected['status_preimage'],'selected_release':selected['family'],'mode':mode,
            'current':actual,'observed_works':rows,
            'changes': ['Current complete reading entry route', 'Actual work, physical part and reviewed page counts',
                        'Current pilot and family evidence with exact earlier versions'],
        })
    print(json.dumps({'status':actual,'checked':output}),flush=True)


if __name__ == '__main__':
    main(*sys.argv[1:])
