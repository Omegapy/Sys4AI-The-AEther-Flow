structure Correspondence (a : Model P A Probe Obs) (b : Model P B Probe Obs) where
  forward : A → B
  backward : B → A
  forward_admissible : ∀ d s, a.admissible d s → b.admissible d (forward s)
  backward_admissible : ∀ d t, b.admissible d t → a.admissible d (backward t)
  forward_observation :
    ∀ d s, a.admissible d s → ∀ p, b.evaluate d (forward s) p = a.evaluate d s p
  backward_observation :
    ∀ d t, b.admissible d t → ∀ p, a.evaluate d (backward t) p = b.evaluate d t p
