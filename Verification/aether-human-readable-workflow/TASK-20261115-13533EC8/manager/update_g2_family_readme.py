"""Update the one authorized root README paragraph after actual family release."""
import hashlib
import json
import os
from pathlib import Path
import sys

import edition_delivery as builds
import edition_publication as publication
import edition_records as ed
import edition_review as review
import native_delivery as native
from source_records import ROOT, reference


ORIGINAL = (
    'Read the [comprehensive PDF](aether-flow-ontology/aether_flow_ontology.pdf) or its '
    '[editable Typst manuscript](aether-flow-ontology/publication/aether_flow_ontology.typ). '
    'The [family record](Research/manuscript-family.json) identifies the current delivery and '
    'source composition for the comprehensive volume and eight standalone papers. The '
    '[original TeX manuscript](aether-flow-ontology/aether_flow_ontology.tex) preserves the historical edition.'
)
raw_binding, selection_path, receipt_path = sys.argv[1:]
binding = json.loads(raw_binding)
ledger = review._Ledger(binding)
scope = ledger.stage(publication.STEPS[publication.FAMILY])
assert 'README.md' in ledger.actor['fit']['writes']
selection = review._ref(selection_path, ledger.reads)
assert selection in ledger.actor['context']
selected = ed._read_ref(selection, ledger.reads)
receipt = review._ref(receipt_path, ledger.reads)
assert Path(receipt['path']).is_relative_to(Path(scope).relative_to(ROOT))
native_result = ed._read_ref(receipt, ledger.reads)
assert native_result['status'] == 'published' and native_result['pending'] is None
actual_pointer = native_result['pointer']
assert actual_pointer['path'] == publication.FAMILY
require = publication._exact
require(ledger, actual_pointer)
request = ed._read_ref(native_result['request'], ledger.reads)
assert request['owner'] == binding and request['publication_id'] == selected['publication_id']
assert request['target'] == publication.FAMILY
assert request['family_candidate']['sha256'] == actual_pointer['sha256']
head = (ROOT / native_result['request']['path']).with_name('head.json')
assert ed._read_ref(review._ref(head, ledger.reads), ledger.reads)['latest'] == native_result['journal']
family_ref = review._ref(publication.FAMILY, ledger.reads)
family = ed.read_record(family_ref, 'family', ledger.reads, family='research')
guide = family['reading_guide']
assert guide['path'] == selected['reading_guide_path']
reference(guide, ledger.reads)
first = family['documents'][0]
assert first['document_id'] == 'aether-flow-ontology' and first['entrypoint'] == selected['rows'][0]['source']
new_paragraph = (
    f"Start with the [family reading guide]({guide['path']}) for the comprehensive edition and eight standalone papers. "
    'The [legacy comprehensive PDF](aether-flow-ontology/aether_flow_ontology.pdf) opens Part 1. '
    f"The [complete editable Typst composition]({first['entrypoint']['path']}) and "
    '[family record](Research/manuscript-family.json) identify the current delivery. The '
    '[original TeX manuscript](aether-flow-ontology/aether_flow_ontology.tex) preserves the historical edition.'
)
before = reference(selected['readme_preimage'], ledger.reads).read_bytes()
assert before.count(ORIGINAL.encode()) == 1
after = before.replace(ORIGINAL.encode(), new_paragraph.encode(), 1)
mode = selected['readme_mode']
preimage = {'path': 'README.md', 'sha256': hashlib.sha256(before).hexdigest(), 'mode': mode}
postimage = {'path': 'README.md', 'sha256': hashlib.sha256(after).hexdigest(), 'mode': mode}
directory = Path(scope) / 'readme-update'
with builds._lock(directory):
    destination = publication._path('README.md')
    actual = publication._image(ledger, 'README.md')
    if actual != postimage:
        assert actual == preimage
        temp = directory / 'README.new'
        if not temp.exists():
            native.durable(temp, after)
        fd = os.open(temp, os.O_RDONLY | os.O_NOFOLLOW)
        with os.fdopen(fd, 'rb') as stream:
            assert hashlib.sha256(stream.read()).hexdigest() == postimage['sha256']
            os.fchmod(stream.fileno(), mode)
            os.fsync(stream.fileno())
        require(ledger, actual_pointer)
        require(ledger, preimage)
        ledger.unchanged()
        os.replace(temp, destination)
        native._fsync_parent(destination)
    require(ledger, postimage)
    assert destination.read_bytes() == after
    ledger.unchanged()
    checked = builds._keep(directory / 'observation.json', {
        'binding': binding, 'revision': ledger.task['revision'], 'receipt': receipt,
        'pointer': family_ref, 'guide': guide, 'preimage': selected['readme_preimage'], 'postimage': postimage,
        'changed_paragraph': 'Reading the manuscripts', 'unrelated_bytes_preserved': True})
print(json.dumps({'readme': native.ref(destination), 'observation': checked}), flush=True)
