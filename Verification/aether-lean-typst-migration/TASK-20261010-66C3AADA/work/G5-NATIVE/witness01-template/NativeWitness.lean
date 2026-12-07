import Init
namespace NativeWitness
def shared (n : Nat) : Nat := n
theorem target (n : Nat) : shared n = n := by sorry
end NativeWitness
