"""Adapt exact admitted earlier test scripts without following their imports."""

import ast

from stage_package import WORK, put, read, replace_once


PRIOR = WORK.parent / 'edition-final-capacity-stager'


def adapted(name, pin, changes):
    source = read(PRIOR, name, {'sha256': pin}).decode()
    for before, after in changes:
        source = replace_once(source, before, after)
    return source


def main():
    fixture = adapted('fixture_tools.py', '785d996698c21752e7fe9585bae5eb78d4f19433b96c407a440d610d2a8bf3b3', (
        ("PROOF_SUBTASK = 'EDITION-CAPACITY-FINAL-READBACK'",
         "PROOF_SUBTASK = 'EDITION-CAPACITY-CLOSEOUT-READBACK'"),
        ("PROOF_ASSIGNMENT = 'edition-final-capacity-check'", "PROOF_ASSIGNMENT = 'edition-closeout-capacity-check'"),
        ("PROOF_RESULT = 'edition-final-capacity-check-g2-result'",
         "PROOF_RESULT = 'edition-closeout-capacity-check-g2-result'"),
        ("PROOF_ARTIFACT = 'g2-final-capacity-provider-outcome'",
         "PROOF_ARTIFACT = 'g2-closeout-capacity-provider-outcome'"),
        ("fixture_final_capacity_readback", "fixture_closeout_capacity_readback"),
        ("director/capacity-final-cutover", "director/capacity-closeout-cutover"),
        ("edition-family-capacity-stager-catalog-r730.json", "edition-final-capacity-check-catalog-r989.json"),
        ("'fixture-final-capacity-' + label", "'fixture-closeout-capacity-' + label"),
        ("    analytical = current['results'][orch._EDITION_FAMILY_RESULT]\n"
         "    selected = [r for r in analytical['checks'] if r['path'] in orch._EDITION_INSPECTION_OPERANDS]",
         "    final = current['results'][orch._EDITION_FINAL_RESULT]\n"
         "    selected = [r for r in final['checks'] if r['path'] in orch._EDITION_INSPECTION_OPERANDS]"),
        ("'edition_final_inspection_outcome'", "'edition_closeout_inspection_outcome'"),
    ))
    for old, new in (
        ('8_050_000', '8_800_000'), ('8_400_000', '9_150_000'),
        ('8_046_000', '8_796_000'), ('8_040_000', '8_790_000'),
        ('8_380_000', '9_130_000'), ('341642', '341650'),
    ):
        if old not in fixture:
            raise ValueError('Expected selected recovery control: ' + old)
        fixture = fixture.replace(old, new)
    ast.parse(fixture)
    put(WORK, 'fixture_tools.py', fixture.encode())

    runner = adapted('run_confined_owner.py',
                     '86afa0b35a8f29f2d7d54dbd3b75baa3db5a0df5668fe3079aefdfca08b96df6', (
        ("'staged-adoption-r2.json'", "'staged-adoption.json'"),
        ("                      'lineages': list(report['continuity']['originals']),",
         "                      'isolated_invocation_root': report['isolated_invocation_root'],\n"
         "                      'lineages': list(report['continuity']['originals']),"),
    ))
    ast.parse(runner)
    put(WORK, 'run_confined_owner.py', runner.encode())


if __name__ == '__main__':
    main()
