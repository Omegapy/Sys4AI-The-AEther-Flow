import Init
namespace NativeWitness
def shared (n : Nat) : Nat := n
theorem target (n : Nat) : shared n = n := rfl
end NativeWitness
