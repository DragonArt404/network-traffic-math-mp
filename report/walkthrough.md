# Network Traffic Simulation Walkthrough

## Introduction
Modern networks need to anticipate where and when congestion will strike to avoid outages. This project simulates traffic load on a 3-node network (Nodes A, B, and C) over a 24-hour cycle. We model the incoming traffic and how quickly nodes can process it using Ordinary Differential Equations (ODEs). Then, we map these isolated loads onto a continuous 2D plane using multivariable and vector calculus, converting basic node queues into visual fields of geographical traffic pressure and flow.

## Step 1 – ODE Model
At each network node $i$, the basic traffic equation is:
$$ \frac{dL_i}{dt} = \lambda_i(t) - \mu_i L_i(t) $$

This physically means the rate at which congestion $L_i(t)$ grows equals the *arrival rate* of new packets $\lambda_i(t)$ minus the *service rate* $\mu_i$ (how fast the node can process those packets and clear the queue). We solve this mathematical system to track the exact packet load at any given minute of the 24-hour cycle. 

When you look at the time-series figure (`loads_time_series.png`), you are seeing the result of this equation plotted over time. Large visible humps simply mean the arrival rate $\lambda_i(t)$ vastly exceeded the processing capability $\mu_i$, causing a massive temporary congestion spike (especially visible during evening hours for Node C).

## Step 2 – Density and Double Integral
To understand how localized node congestion expands and affects a broader region, we define a continuous geographical spatial density function:
$$ \rho(x,y,t) $$

This mathematically "smears" the individual node loads across a 2D map using exponential decay variables. Think of it exactly like a visual heatmap of local cellular network usage. By evaluating this grid at specific time snapshots, we generate clear visual density heatmaps:
- At **4:00 AM (Off-Peak)**, the heatmap shows very low, visually uniform colors globally because there is almost zero traffic anywhere.
- At **10:00 AM (Peak)**, massive bright glowing warning zones emerge closely hugging the nodes, illustrating that local processing limits are exceeded and traffic is physically accumulating across the network radius.

## Step 3 – Gradient, Divergence, Flux
Using advanced vector calculus, we treat that spatial traffic density $\rho$ like a physical pressure or temperature system driving a flow field $\vec{F}$:
$$ \vec{F} = -k \nabla \rho $$

- **Gradient $\nabla \rho$**: Represents the "steepness" or magnitude of the congestion slope. Because data flows naturally from highly congested peaks "downhill" into low congestion empty regions, the flow field vectors $\vec{F}$ physically point outward expanding away from the heaviest density spots.
- **Divergence**: Shown via background colored gradients on the flow vector diagrams. Strong positive divergence (red map regions) means traffic is fiercely backing up and accumulating structurally faster than it can escape. Negative divergence (blue map regions) means traffic is depleting, settling, and successfully clearing out.
- **Flux (across $x=1$)**: Imagine a vertical dashed line chopping the network map perfectly in half vertically at $x=1$. Flux is simply the mathematical line integral summing up exactly how many packets cross this boundary. During off-peak hours the flux is nearly zero. During 10:00 AM peak rush hours, the flux magnitude jumps substantially, indicating a massive structural exchange of traffic attempting to load-balance across the network backbone connecting the two halves.

## Conclusion
- **Math Predicts Bottlenecks**: Solving ODE continuously quickly identifies which specific nodes (e.g., Node C) will collapse during rush hours.
- **Congestion is Regional**: Traffic isn't isolated to single dots. High node density bleeds outward mathematically and places load stress physically on the surrounding routing space.
- **Vector Fields Blueprint Upgrades**: The divergence heatmaps and flow arrow visualizations vividly direct network engineers, showing exactly *where* to place auxiliary nodes or failover channels to successfully bleed off localized network pressure zones.
