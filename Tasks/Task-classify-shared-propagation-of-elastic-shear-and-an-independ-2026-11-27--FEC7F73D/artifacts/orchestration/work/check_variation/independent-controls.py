"""Check the exact witness independently of the candidate's jet code."""
from fractions import Fraction as F
import json

stretch, slope, gradient = F(101, 100), F(1, 10), F(1, 20)
stiffness_volume = 1 / stretch**2
scalar_diagonal = 1 + slope * (stretch - 1)
mixing = slope * gradient
shear_residual = stiffness_volume * (scalar_diagonal - 1) - mixing**2
assert stiffness_volume > 0 and shear_residual > 0
assert scalar_diagonal - (1 + stiffness_volume) < 0 and mixing != 0

# For F = diag(s,1,1) the |D²J| bound follows from the six paired
# second-order determinant monomials. Apply 2|xy| <= x²+y² twice,
# first there and then to the shift in the coupled elastic/scalar Hessian.
assert 1 + 2 * stretch**2 < 4
nominal = -1 / stretch + slope * gradient**2 / 2
elastic_bound = 1 - 2 * stretch * (nominal + 1)
energy_bound = min(elastic_bound, scalar_diagonal) - 2 * slope * gradient
assert energy_bound > F(24, 25)

# In the oblique mixed-time test both time and spatial derivative
# couplings must be included. A sign flip of omega alone changes the
# squared off-diagonal contribution if both components are nonzero.
time_cross, spatial_cross = F(2, 5), F(1, 7)
sheet_difference = (time_cross + spatial_cross)**2 - (-time_cross + spatial_cross)**2
assert sheet_difference == 4 * time_cross * spatial_cross != 0

print(json.dumps({
    "determinant_at_shear_squared_speed_on_both_sheets": str(shear_residual),
    "scalar_squared_speed_shift_at_zero_gradient": str(scalar_diagonal - 1),
    "nominal_stress_diagonal": [str(stretch + nominal), str(1 + stretch * nominal),
                                 str(1 + stretch * nominal)],
    "scalar_flux_on_e1": str(scalar_diagonal * gradient),
    "elastic_and_scalar_gradient_energy_lower_bound": str(energy_bound),
    "mixed_time_and_space_cross_term_square_difference": str(sheet_difference),
}, indent=2))
