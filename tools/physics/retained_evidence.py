"""Archived source operands for the selected formal and delivery readers."""

from source_records import reference

_MIGRATION = 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/'
_DELIVERY_READER = _MIGRATION + 'native-delivery-reader-edition-v3/'
_CLEANUP = 'Verification/aether-physics-cleanup/TASK-20261114-8242A6AF/bootstrap/'
_READER_REPAIR = 'Verification/aether-retained-verification/TASK-20261115-6BB3C85A/bootstrap/'

PRE_CLEANUP_RUNNER = {
    'path': 'tools/physics/run_confined.py',
    'sha256': 'e1ae6c35d08df2f579f0d5bbab552ee63aaa3d589f58d907af533fd77adb7ef0',
}
PRE_CLEANUP_PDF = {
    'path': 'tools/physics/native_pdf.py',
    'sha256': '1c32d4528260206957b7df3ff8f87dc9bbe7ca4535d641ef713a28813c139905',
}
PREVIOUS_FORMAL_READER = {
    'path': 'tools/physics/formal_check.py',
    'sha256': 'aaba723fe4c3b6e77b8b5243ddc0d757438e9cf0fc1edda2e1e3fd1fb68214e4',
}

_PREIMAGES = {
    ('tests/physics/test_changed_research_adapter.py', '821c4a909b287c75ec6ca323b38bebf019b973570c71f74c7887513552cfa368'):
        'Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/work/edition-records-worker/preimages/tests/physics/test_changed_research_adapter.py',
    ('tools/physics/source_records.py', 'd89722e132af19cd60dd78d1c8aa8bb83d5f664635a2d5cdeffedebd3704c538'):
        'Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/work/edition-admission-worker/preimages/tools/physics/source_records.py',
    ('tools/physics/build.py', 'cdd93865dd4935e593f16463de05d7cf5802b6623a04232e300877f5f4933adf'):
        'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE-DELIVERY/round3/preimages/build.py',
    (PRE_CLEANUP_RUNNER['path'], PRE_CLEANUP_RUNNER['sha256']): _CLEANUP + 'run_confined.py.preimage',
    (PRE_CLEANUP_PDF['path'], PRE_CLEANUP_PDF['sha256']): _CLEANUP + 'native_pdf.py.preimage',
    (PREVIOUS_FORMAL_READER['path'], PREVIOUS_FORMAL_READER['sha256']): _READER_REPAIR + 'formal_check.py.preimage',
    ('tools/physics/formal_check.py', 'd58fa19222a1586b09fc0dea915c07f5ed1f37f90aaf2f1d1cfbcc2de8abf43e'):
        _MIGRATION + 'formal-mechanism-reader-v2/formal_check.reader-r2.original-bytes',
    ('tools/physics/native_delivery.py', 'ea8289c03db90813b9bbbefbce90b1267041af1f28c344983dcf49d62208f44f'):
        _DELIVERY_READER + 'native_delivery.py.original-bytes',
    ('tools/physics/validate_delivery.py', '0c53d64c5043728aefe920bd487fbcea7bcf0da5b9450cb859b7be5b676b101f'):
        _DELIVERY_READER + 'validate_delivery.py.original-bytes',
    ('tools/physics/native_delivery.py', 'db06618bb85d5c43b08721e0d20311d2657fdc8c350d6effbafdcac3b807b081'):
        _READER_REPAIR + 'native_delivery.py.preimage',
    ('tools/physics/validate_delivery.py', '06d2ca21769b0a30628ca33ac64555533a22e01c2ddb09e5275a9e54e4fc6e46'):
        _READER_REPAIR + 'validate_delivery.py.preimage',
}


def retained_source(ref):
    """Reopen an operand after its owning historical record has been selected."""
    path = _PREIMAGES.get((ref['path'], ref['sha256']))
    return reference(dict(ref, path=path) if path is not None else ref)
