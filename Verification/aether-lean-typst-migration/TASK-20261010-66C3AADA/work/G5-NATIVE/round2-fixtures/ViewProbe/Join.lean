import ViewProbe.Left
import ViewProbe.Right
namespace ViewProbe.Join
theorem target (n : Nat) : ViewProbe.Left.value (ViewProbe.Right.value n) = n := rfl
end ViewProbe.Join
