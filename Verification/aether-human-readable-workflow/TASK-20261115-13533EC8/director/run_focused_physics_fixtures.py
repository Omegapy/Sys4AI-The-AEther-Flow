from hashlib import sha256
from pathlib import Path
import json, os, sys, tempfile, unittest
root=Path.cwd().resolve()
area=Path('Verification/aether-human-readable-workflow/TASK-20261115-13533EC8')
for folder in (root/'tests/physics',root/'tools/physics',root/'.agents/skills/collaborate/scripts',root/area/'manager'):
 sys.path.insert(0,str(folder))
import staged_g2_required_semantic_controls as semantic
import test_edition_publication as publication
from collaboration_task import OWNER_PROFILES
old_semantic_setup=semantic.ResearchAndReadingControls.setUp
def setup_semantic_reads(self):
 old_semantic_setup(self)
 self.context.reads=self.context.a['fit']['reads']
semantic.ResearchAndReadingControls.setUp=setup_semantic_reads
original_copy_owner=publication.admission_fixture.copy_owner
def copy_exact_provider(fixture_root):
 for relative, expected in OWNER_PROFILES['current']['files'].items():
  source=root/relative
  data=source.read_bytes()
  assert sha256(data).hexdigest()==expected,relative
  target=fixture_root/relative
  target.parent.mkdir(parents=True,exist_ok=True)
  if target.exists():assert target.read_bytes()==data,relative
  else:target.write_bytes(data)
 owner=original_copy_owner(fixture_root)
 assert owner._collaboration_profile=='current'
 return owner
publication.admission_fixture.copy_owner=copy_exact_provider
names=[
 'staged_g2_required_semantic_controls.ProjectorPremises.test_removing_only_normalization_changes_the_two_identities',
 'staged_g2_required_semantic_controls.ProjectorPremises.test_two_algebraic_identities_do_not_establish_rest_space_positivity',
 'staged_g2_required_semantic_controls.RelatedTargetBinding.test_a_readable_related_declaration_keeps_its_own_frozen_target',
 'staged_g2_required_semantic_controls.ResearchAndReadingControls.test_adopting_the_target_cannot_be_relabelled_as_recovery',
 'staged_g2_required_semantic_controls.ResearchAndReadingControls.test_missing_part_boundary_definition_holds_the_assessment',
 'staged_g2_required_semantic_controls.ResearchAndReadingControls.test_tactic_only_text_with_a_material_reader_repair_holds',
 'staged_g2_required_semantic_controls.ResearchAndReadingControls.test_omitted_content_is_detected_against_the_frozen_original',
 'staged_g2_publication_changed_operands.ChangedSealedOperands.test_exact_request_refuses_changed_selected_composition_source',
 'staged_g2_publication_changed_operands.ChangedSealedOperands.test_exact_request_refuses_other_admitted_fixture_identity',
 'test_edition_publication.EditionPublication.test_pilot_part_and_pointer_gap_recover_through_fixed_facade',
 'test_edition_continuation_review.EditionContinuationReview.test_shared_and_part_changes_preserve_only_unaffected_closure',
 'test_edition_continuation_review.EditionContinuationReview.test_coordinated_family_holds_missing_wrong_mixed_or_detached_members',
 'test_changed_delivery_adapter.ChangedEditionParts.test_aggregate_part_budget_and_v3_cross_owner_dispatch',
 'test_changed_research_adapter.NativeRecords.test_frozen_packet_context_does_not_upgrade_status']
with tempfile.TemporaryDirectory(prefix='aether-current-focused-regressions-') as temporary:
 os.environ['PHYSICS_TEST_WORK']=str(Path(temporary).resolve())
 loader=unittest.TestLoader()
 suite=loader.loadTestsFromNames(names)
 result=unittest.TextTestRunner(stream=sys.stdout,verbosity=2).run(suite)
 paths=[root/area/'manager/staged_g2_required_semantic_controls.py',root/area/'manager/staged_g2_publication_changed_operands.py']+[root/'tests/physics'/p for p in ['test_edition_publication.py','test_edition_continuation_review.py','test_changed_delivery_adapter.py','test_changed_research_adapter.py']]
 print(json.dumps({'phase':'focused_existing_fixture_result_with_current_inputs','tests_run':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skipped':len(result.skipped),
                   'tests':names,'test_files':{p.relative_to(root).as_posix():sha256(p.read_bytes()).hexdigest() for p in paths}},ensure_ascii=False),flush=True)
 sys.exit(0 if result.wasSuccessful() else 1)
