import Init

namespace ClockWindows

/-- Integer comparisons in 1/10000 cycle units. Each possible tick is enclosed
within 625 units of its integer-cycle center. The respective stop bounds
are outward-rounded and the starting phase lies between 1500 and 3500. -/
def Partition (lo hi n : Int) : Prop :=
  ∀ k : Int,
    (k ≤ 0 → 10000 * k + 625 < 1500) ∧
    (1 ≤ k ∧ k ≤ n →
      3500 < 10000 * k - 625 ∧ 10000 * k + 625 < lo) ∧
    (n < k → hi < 10000 * k - 625)

theorem fromMargins (lo hi n : Int)
    (lastTick : 10000 * n + 625 < lo)
    (nextTick : hi < 10000 * (n + 1) - 625) : Partition lo hi n := by
  intro k
  constructor
  · omega
  constructor
  · omega
  · omega

theorem experiment :
    Partition 1283468 1286532 128 ∧
    Partition 1255897 1259025 125 ∧
    Partition 1310975 1314103 131 := by
  exact ⟨fromMargins _ _ _ (by decide) (by decide),
         fromMargins _ _ _ (by decide) (by decide),
         fromMargins _ _ _ (by decide) (by decide)⟩

#print axioms ClockWindows.fromMargins
#print axioms ClockWindows.experiment

end ClockWindows
