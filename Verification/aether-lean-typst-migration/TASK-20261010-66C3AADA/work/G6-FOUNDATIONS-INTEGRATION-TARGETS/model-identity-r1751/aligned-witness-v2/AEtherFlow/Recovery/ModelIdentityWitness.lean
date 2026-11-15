import AEtherFlow.Recovery.ModelIdentity

/-! At the unique Unit probe, change the matter datum and hold the other data
fixed. The state relabeling exchanges the two Boolean states. The source admits
false at the first datum and true at the second. The transported model admits
the opposite labels, with matched observations 5 and 13 respectively. -/

namespace AEtherFlow.Recovery.ModelIdentityWitness

open ModelIdentity

abbrev Data := ParameterBundle Bool Unit Unit Unit Unit

def firstData : Data := ⟨false, (), (), (), ()⟩
def secondData : Data := ⟨true, (), (), (), ()⟩

def source : Model Data Bool Unit Nat where
  admissible d s := s = d.matter
  evaluate d s _ := if d.matter then (if s then 13 else 11) else (if s then 7 else 5)

def relabel : Bool ≃ Bool where
  toFun := Bool.not
  invFun := Bool.not
  left_inv := by intro s; cases s <;> rfl
  right_inv := by intro s; cases s <;> rfl

def target : Model Data Bool Unit Nat := transport source relabel

theorem distinct_parameter_data : firstData ≠ secondData := by
  intro h
  have hMatter := congrArg (fun d : Data => d.matter) h
  cases hMatter

theorem state_maps_both_ways :
    relabel false = true ∧ relabel true = false ∧
      relabel.symm true = false ∧ relabel.symm false = true :=
  ⟨rfl, rfl, rfl, rfl⟩

theorem first_parameter_states :
    source.admissible firstData false ∧ target.admissible firstData true ∧
      ¬ source.admissible firstData true ∧ ¬ target.admissible firstData false := by
  refine ⟨rfl, rfl, ?_, ?_⟩
  · intro h
    change true = false at h
    cases h
  · intro h
    change true = false at h
    cases h

theorem second_parameter_states :
    source.admissible secondData true ∧ target.admissible secondData false ∧
      ¬ source.admissible secondData false ∧ ¬ target.admissible secondData true := by
  refine ⟨rfl, rfl, ?_, ?_⟩
  · intro h
    change false = true at h
    cases h
  · intro h
    change false = true at h
    cases h

theorem first_fixed_probe_observations :
    source.evaluate firstData false () = 5 ∧ target.evaluate firstData true () = 5 :=
  ⟨rfl, rfl⟩

theorem second_fixed_probe_observations :
    source.evaluate secondData true () = 13 ∧ target.evaluate secondData false () = 13 :=
  ⟨rfl, rfl⟩

theorem first_observation_is_attained :
    LogicalScope.Compatible (source.admissible firstData) (fun s => source.evaluate firstData s () = 5) ∧
    LogicalScope.Compatible (target.admissible firstData) (fun t => target.evaluate firstData t () = 5) :=
  ⟨⟨false, rfl, rfl⟩, ⟨true, rfl, rfl⟩⟩

theorem second_observation_is_attained :
    LogicalScope.Compatible (source.admissible secondData) (fun s => source.evaluate secondData s () = 13) ∧
    LogicalScope.Compatible (target.admissible secondData) (fun t => target.evaluate secondData t () = 13) :=
  ⟨⟨true, rfl, rfl⟩, ⟨false, rfl, rfl⟩⟩

end AEtherFlow.Recovery.ModelIdentityWitness
