// Shared scientific statement for the declared reading paths.
#let curvature-sign(equation-id) = [$ [ nabla_(mu) , nabla_(nu) ] V^(rho) = R^(rho)_(sigma mu nu) V^(sigma) , quad quad R_(mu nu) = R^(rho)_(mu rho nu) . $ #label(equation-id)]

#let observer-normalization(equation-id) = [$ u^(mu) = frac(upright(d) x^(mu), upright(d) tau) , quad quad g_(mu nu) u^(mu) u^(nu) = - c^(2) . $ #label(equation-id)]

#let rest-projector(equation-id) = [$ h_(mu nu) = g_(mu nu) + frac(u_(mu) u_(nu), c^(2)) , quad quad h^(mu)_(nu) = delta^(mu)_(nu) + frac(u^(mu) u_(nu), c^(2)) . $ #label(equation-id)]

#let rest-projector-identities(equation-id) = [$ h_(mu nu) u^(nu) = 0 , quad quad h^(mu)_(alpha) h^(alpha)_(nu) = h^(mu)_(nu) , quad quad h^(mu)_(mu) = 3 . $ #label(equation-id)]

#let projected-covector-derivative(equation-id) = [$ D_(mu) X_(nu) = h_(mu)^(alpha) h_(nu)^(beta) nabla_(alpha) X_(beta) . $ #label(equation-id)]

#let orthogonality-and-trace(equation-id) = [$ a_(mu) u^(mu) = 0 , quad sigma_(mu nu) u^(nu) = omega_(mu nu) u^(nu) = 0 , quad sigma^(mu)_(mu) = 0 . $ #label(equation-id)]

#let acceleration-product-rule(equation-id) = [$ nabla_(mu) a^(mu) = ( nabla_(mu) u^(nu) ) ( nabla_(nu) u^(mu) ) + u^(nu) nabla_(mu) nabla_(nu) u^(mu) $ #label(equation-id)]

#let contracted-gradient-square(equation-id) = [$ ( nabla_(mu) u^(nu) ) ( nabla_(nu) u^(mu) ) = frac(1, 3) theta^(2) + sigma_(mu nu) sigma^(mu nu) - omega_(mu nu) omega^(mu nu) . $ #label(equation-id)]

#let raychaudhuri-identity(equation-id, boxed) = [$ boxed(u^(mu) nabla_(mu) theta = - frac(1, 3) theta^(2) - sigma_(mu nu) sigma^(mu nu) + omega_(mu nu) omega^(mu nu) + nabla_(mu) a^(mu) - R_(mu nu) u^(mu) u^(nu) .) $ #label(equation-id)]

#let projected-acceleration-divergence(equation-id) = [$ nabla_(mu) a^(mu) = D_(mu) a^(mu) + frac(a_(mu) a^(mu), c^(2)) . $ #label(equation-id)]

#let rest-space-scope = [Thus $h$ selects the three-dimensional positive-definite subspace orthogonal to $u$ at each event. It is not, without further conditions, the metric of a global family of spatial slices.]

#let project-every-free-index = [The same rule applies to higher-rank tensors. Projecting only the derivative index need not leave the other indices spatial.]

#let first-raychaudhuri-step = [The evolution of $theta$ follows from differentiating the acceleration and using the Ricci identity:]

#let vanishing-acceleration-cross-terms = [The acceleration cross terms vanish by orthogonality. Solving for the derivative of $theta$ yields]

#let full-divergence = [The acceleration term is a #emph[full spacetime divergence]. An alternative form uses]

#let alternate-divergence-scope = [Using this projected divergence introduces the positive acceleration-square term. Adding it while retaining the full divergence would double count the contribution.]

