import Init
namespace NativeWitness
def shared (n : Nat) : Nat := n
theorem target (n : Nat) : shared n = shared n := rfl
end NativeWitness
