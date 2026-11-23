"""Small source and reading controls for the approved final verification."""
from copy import deepcopy
import unittest

import test_edition_continuation_review as continuation
from source_records import RecordError


class ProjectorPremises(unittest.TestCase):
    def test_removing_only_normalization_changes_the_two_identities(self):
        def observe(metric_sign):
            def pairing(left, right):
                return metric_sign * left * right

            def project(value):
                return value + pairing(1, value)

            return pairing(1, project(1)), project(1), project(project(1))

        # In both cases V=R and u=v=c=1. The sign alone changes g(u,u).
        self.assertEqual(observe(-1), (0, 0, 0))
        self.assertEqual(observe(1), (2, 2, 4))

    def test_two_algebraic_identities_do_not_establish_rest_space_positivity(self):
        def pairing(left, right):
            return -sum(x * y for x, y in zip(left, right, strict=True))

        u, v = (1, 0), (2, 1)

        def project(value):
            coefficient = pairing(u, value)
            return tuple(component + coefficient * observer_component
                         for component, observer_component in zip(value, u, strict=True))

        projected = project(v)
        self.assertEqual(pairing(u, u), -1)
        self.assertEqual(projected, (0, 1))
        self.assertEqual(pairing(u, projected), 0)
        self.assertEqual(project(projected), projected)
        self.assertEqual(pairing(projected, projected), -1)


class RelatedTargetBinding(continuation.fixtures.NativeRecords):
    def test_a_readable_related_declaration_keeps_its_own_frozen_target(self):
        related = self.lean_statement()
        self.assertEqual(self.v.locator(related)['export'], related['export'])
        result = deepcopy(self.result)
        result['statement'] = related
        result['disposition'] = 'formal_statement_only'
        self.assertEqual(self.v.result(result, self.question, self.doc)['formal_observation'], 'unverified')
        required = self.write(self.base + '/required-target.typ',
                              'The result to establish is positive definiteness of the rest-space form.')
        different_target = deepcopy(self.question)
        different_target['target']['subtarget'] = {'kind':'source_span','span':self.span(required)}
        self.v.question(different_target)
        with self.assertRaisesRegex(RecordError, '^formal_question_mismatch$'):
            self.v.result(result, different_target, self.doc)


class ResearchAndReadingControls(continuation.EditionContinuationReview):
    def test_adopting_the_target_cannot_be_relabelled_as_recovery(self):
        question = deepcopy(self.question)
        source = question['source_to_target']
        source['imports_target_as_premise'] = True
        source['circularity_evidence'] = [self.source]
        question['source_assumptions'][0]['origin'] = 'imported_benchmark'
        self.v.result(self.result, question, self.doc)
        promoted = deepcopy(self.result)
        promoted['outcome']['source_to_target_claim'] = True
        with self.assertRaisesRegex(RecordError, '^target_import_is_not_recovery$'):
            self.v.result(promoted, question, self.doc)

    def assessment(self, *, declared, basis, cited=None, finding=None):
        explanation, _, _ = self.explanation(self.comp)
        candidate = self.leaf({'fixture':'two ordered reader parts'})
        pdfs = [
            self.write(self.base + '/before-boundary.pdf', '%PDF fixture part 1'),
            self.write(self.base + '/after-boundary.pdf', '%PDF fixture part 2'),
        ]
        ordered = self.table('ordered_pdf', candidate, [
            {'position':position, 'part_id':continuation.ed.part_identifier(position), 'pdf':pdf}
            for position, pdf in enumerate(pdfs, 1)
        ])
        declared_rows = [{'position':1,'source':declared}] if declared is not None else []
        context = self.leaf({'prerequisites':self.table('source', self.comp, declared_rows)})
        package = {'declared_context':context, 'ordered_pdfs':ordered, 'candidate':candidate}
        package_ref = self.leaf(package)
        account = self.write(self.base + '/reading-account.typ',
                             'The second part uses P(v) = v + g(u,v) u/c². '
                             'The normalization g(u,u) = −c² cancels the two terms in g(u,P(v)).')
        coverage = self.table('reconstruction', package_ref, [{
            'position':1, 'locator':self.provenance, 'basis':basis,
            'source':cited if cited is not None else pdfs[1],
            'account':account, 'finding':finding,
        }])
        report = {'function':'reconstruction', 'coverage':coverage, 'package':package_ref}
        manifest = {'explanation':explanation, 'logical_composition':self.comp}
        continuation.review._assessment(self.context, self.leaf(report), report,
                                        package, manifest, [self.base])

    def test_missing_part_boundary_definition_holds_the_assessment(self):
        definition = self.write(self.base + '/reader-prerequisite.md',
                                'The projector P(v) = v + g(u,v) u/c² uses c > 0 and g(u,u) = −c².')
        self.assessment(declared=definition, basis='declared_prerequisite', cited=definition)
        with self.assertRaisesRegex(RecordError, '^edition_review_undeclared_prerequisite$'):
            self.assessment(declared=None, basis='declared_prerequisite', cited=definition)

    def test_tactic_only_text_with_a_material_reader_repair_holds(self):
        tactic = self.write(self.base + '/tactic-only.typ', 'by simp [projector]')
        finding = self.leaf({'source':tactic, 'defect':'The printed text omits the cancellation transition.',
                             'supplied':'Expand g(u,P(v)) by bilinearity, then apply g(u,u) = −c².'})
        with self.assertRaisesRegex(RecordError, '^edition_review_unresolved_finding$'):
            self.assessment(declared=None, basis='reviewer_supplied', finding=finding)

    def test_omitted_content_is_detected_against_the_frozen_original(self):
        rows = [
            {'position':position, 'unit_id':identity, 'original':self.provenance,
             'destinations':self.table('source', self.comp, []), 'disposition':'retained',
             'reason':'The retained source has this distinct unit.', 'review':None}
            for position, identity in enumerate(('first-premise', 'second-consequence'), 1)
        ]
        both = self.indexed('content', 'unit_id', self.comp, rows)
        one = self.indexed('content', 'unit_id', self.comp, rows[:1])

        def ordered(reference):
            return continuation.ed.indexed_rows(reference, continuation.ed._record_binding(reference),
                                                row_kind='content', key='unit_id', subject=self.comp)

        self.assertEqual(list(continuation.ed._joined_rows(ordered(both), ordered(both), 'content_coverage')),
                         list(zip(rows, rows, strict=True)))
        self.assertEqual(list(ordered(one)), rows[:1])
        with self.assertRaisesRegex(RecordError, '^content_coverage$'):
            list(continuation.ed._joined_rows(ordered(both), ordered(one), 'content_coverage'))
