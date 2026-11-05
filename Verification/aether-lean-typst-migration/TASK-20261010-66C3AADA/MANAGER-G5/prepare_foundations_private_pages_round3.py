"""Prepare private manager views from exact already-produced page previews."""
from pathlib import Path
import hashlib
import json
import pymupdf

ROOT = Path.cwd()
BASE = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
OUT = BASE / 'foundations-round3-private-page-inspection'
OUT.mkdir(exist_ok=False)
WORK = 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/'
ROWS = [
    ('A', WORK + 'G5-FOUNDATIONS-A/round3/native-delivery-edition3/editions/96a47d5c69274fe58d6f43df2ae79060/accepted.json', '02fc412741b9e86936cacce2f3901a83ca83cf52f18d10f79a21c5a19c9f84c8', 27),
    ('B', WORK + 'G5-FOUNDATIONS-B/round3/delivery-draft03/output/editions/933b6b2299a74a868cce9c10f3afe3c2/accepted.json', '71ce01393b9e3dca6621f71cf423c83c064d9f26f009f46e70506a9deccb13c3', 18),
]
def ref(path):
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
def check(binding):
    path = ROOT / binding['path']
    assert ref(path) == {key: binding[key] for key in ('path', 'sha256')}
    return path

result = {
    'kind': 'manager_private_existing_preview_layout_inspection_preparation',
    'status': 'not_yet_visually_inspected', 'no_native_or_validator_invocation': True,
    'source': ref(Path(__file__)),
    'preserved_predecessor_failure': {'tool_chunk': '0218da', 'exit_code': 1, 'exception': 'ModuleNotFoundError: No module named PIL', 'phase': 'Inline helper import, before output directory creation or candidate read.', 'correction': 'Use already installed PyMuPDF for the same private contact-sheet preparation; no installation or native replay.'},
    'records': [], 'sheets': [],
}
for actor, raw, digest, count in ROWS:
    record = check({'path': raw, 'sha256': digest})
    data = json.loads(record.read_bytes())
    assert len(data['documents']) == 1
    item = data['documents'][0]
    assert item['page_count'] == len(item['page_previews']) == count and len(item['outputs']) == 1
    pdf = check(item['outputs'][0])
    pages = [check(binding) for binding in item['page_previews']]
    with pymupdf.open(pdf) as document:
        assert len(document) == count
        texts = [{'page': i + 1, 'text': page.get_text()} for i, page in enumerate(document)]
    textfile = OUT / (actor + '-page-text.json')
    textfile.write_text(json.dumps(texts, ensure_ascii=False, indent=2) + '\n')
    result['records'].append({'candidate': actor, 'accepted': ref(record), 'pdf': ref(pdf), 'pages': item['page_previews'], 'page_count': count, 'text': ref(textfile)})
    for start in range(0, count, 3):
        with pymupdf.open() as sheet:
            page = sheet.new_page(width=2550, height=1240)
            selected = []
            for j, path in enumerate(pages[start:start + 3]):
                page.insert_image(pymupdf.Rect(j * 850 + 10, 32, j * 850 + 840, 1230), filename=str(path), keep_proportion=True)
                page.insert_text((j * 850 + 15, 20), f'{actor} page {start + j + 1} of {count}', fontsize=15)
                selected.append(item['page_previews'][start + j])
            target = OUT / f'{actor}-{start + 1:02d}-{min(start + 3, count):02d}.png'
            page.get_pixmap(alpha=False).save(target)
        result['sheets'].append({'candidate': actor, 'first_page': start + 1, 'last_page': min(start + 3, count), 'source_previews': selected, 'sheet': ref(target), 'scope': 'Scaled layout contact sheet; source equations/text inspected separately.'})
manifest = OUT / 'preparation.json'
manifest.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'manifest': ref(manifest), 'page_counts': [row['page_count'] for row in result['records']], 'sheet_count': len(result['sheets']), 'native_calls': 0}), flush=True)
