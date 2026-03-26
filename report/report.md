# Network Traffic Simulation Project Report

## Introduction
Modern communication networks require sophisticated methods to predict traffic loads to prevent congestion and network degradation. This project simulates the traffic loads of a 3-node network (Nodes A, B, and C) continuously over a 24-hour period. It visualizes individual dynamic node loads and evaluates them over a continuous 2D spatial domain utilizing multivariable and vector calculus, helping to identify essential infrastructure congestion zones and traffic flow patterns.

## Mathematical Model
The traffic load $L_i(t)$ at each node $i \in \{A, B, C\}$ is modeled utilizing a system of ordinary differential equations (ODEs). The continuous rate of change of the given load relies entirely on the time-varying arrival rate $\lambda_i(t)$ (measured in packets/sec) and the individual node's service capacity $\mu_i$:

$$ \frac{dL_i}{dt} = \lambda_i(t) - \mu_i L_i(t) $$

The arrival rates implement continuous realistic baseline traffic coupled with analytical Gaussian bumps symbolizing rush hours (specifically morning hours 9:00 - 10:00 and evening hours 18:00 - 19:00). 

## Multivariable Calculus: Spatial Density
To examine traffic behavior geographically, the active nodes are physically situated in a 2D Euclidean coordinate plane: $A=(0,0), B=(1,0), \text{ and } C=(2,0)$. We define a continuous traffic density scalar function $\rho(x,y,t)$ across this topological space:

$$ \rho(x,y,t) = \sum_{i \in \{A,B,C\}} L_i(t) \exp\left(-\alpha ((x-x_i)^2 + (y-y_i)^2)\right) $$

where $\alpha = 2.0$ commands the spatial dispersion footprint of the physical traffic footprint. The cumulative network capacity commitment at any extended time gap is defined strictly as the double integral $D$ spanning across the entire spatial area $A$ and time $t$:

$$ D = \int_{t_1}^{t_2} \iint_A \rho(x,y,t) \, dA \, dt $$

This multivariable integral is solved explicitly via the application of standard spatial 2D grid approximations scaling using Riemannian finite summations.

## Vector Calculus
We treat the density field $\rho$ as a scalar energetic potential dictating a downstream data flow.
- **Gradient ($\nabla \rho$)**: Mathematically points in the direction emphasizing the steepest rise in traffic density potential.
- **Flow Field ($\vec{F}$)**: We formally define $\vec{F}(x,y,t) = -k \nabla \rho(x,y,t)$ (implementing $k=1.0$). This models the natural spatial diffusion limit of network traffic flowing strictly from highly congested regions aiming towards lower congested perimeter zones.
- **Divergence ($\nabla \cdot \vec{F}$)**: Analytically measures the strict outward mass flow limit. Rapid positive divergence values pinpoint a localized traffic origin (representing surging congestion breaking beyond theoretical limits), whereas negative divergence boundaries (convergence mapping) describe a strict data sink resolving internal backpressure traffic routes.
- **Flux**: The physical accumulation flow directed completely across a chosen discrete linear cross-sectional boundary (for example, the mid-network vertical split intersecting line $x=1$). Assessed numerically utilizing the vector line integral boundary segment method $\int \vec{F} \cdot \vec{n} \, ds$. It absolutely quantifies the macro-scale data transferring horizontally connecting the internal grid infrastructure sections.

## Results
*(Plots and visual outputs are successfully generated locally in the `figures/` directory)*

1. **Time-Series Loads (`loads_time_series.png`)**: Uniquely presents the sharp localized data traffic explosions triggered natively by the ODE model. Empirical results identify Node C crashing into massive data queue retention during the post evening peak, heavily driven by limited capacity $\mu_C=20.0$.
2. **Density Heatmaps (`density_...png`)**: Visually unmask how otherwise completely isolated linear data bottlenecks expand naturally into regional contiguous topological failure scenarios during unmitigated rush hour operations.
3. **Vector Fields (`flow_...png`)**: Algorithmic vector field quivers accurately chart the detailed spatial distribution trajectory pathways depicting the data overflow escaping the centralized network spinal cluster aiming towards edge spaces, utilizing visually shaded divergence zones clearly emphasizing network pushback.

## Conclusion
- The localized Ordinary Differential Equation parameters robustly mirror time-aware localized node limitations vs active traffic injection requirements.
- Top-level rush hour demands natively bleed beyond single point node architectures constructing expansive multidimensional load $\rho(x,y,t)$ volumes that require regional macro-analysis.
- Continuous Vector Calculus evaluation techniques ($\nabla, div, F$) fundamentally convert isolated network traffic point-data streams into a cohesive, structurally logical pressure system illustrating actual network physical stress boundaries.
- Future network hardware deployment maps can effectively deploy subsequent node upgrades natively inside the hottest identified high-divergence mapped perimeters.
