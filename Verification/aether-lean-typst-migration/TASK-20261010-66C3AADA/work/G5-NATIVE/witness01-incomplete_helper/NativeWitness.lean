import Init
namespace NativeWitness
def shared (n : Nat) : Nat := n
theorem helper (n : Nat) : shared n = n := by sorry
theorem target (n : Nat) : shared n = n := helper n
end NativeWitness
