import Init
namespace NativeWitness
def shared (n : Nat) : Nat := n
theorem helper (n : Nat) : n = n := Eq.refl n
theorem target (n : Nat) : shared n = n := helper n
end NativeWitness
