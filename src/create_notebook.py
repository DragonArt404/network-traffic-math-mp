import nbformat
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell
import os
import sys

# Ensure run location allows writing safely
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def create_notebook():
    nb = new_notebook()
    
    nb.cells.append(new_markdown_cell("# Mathematical Model: Network Traffic Prediction\n\nThis notebook explains the core mathematical concepts and their numerical implementation in Python."))
    
    # Step 1
    nb.cells.append(new_markdown_cell("## Step 1: The ODE Traffic Model\n\nFor a 3-node network (A, B, C), the traffic load $L_i(t)$ at each node is modeled as an Ordinary Differential Equation (ODE):\n\n$$ \\frac{dL_i}{dt} = \\lambda_i(t) - \\mu_i L_i(t) $$\n\nWhere:\n- $\\lambda_i(t)$ is the time-varying arrival rate (packets/sec). We use Gaussian bumps to simulate rush hours.\n- $\\mu_i$ is the fixed service capability of the node.\n\nHere is how we implement the ODE right-hand side `dLdt` and solve it using `scipy.integrate.solve_ivp`:"))
    
    nb.cells.append(new_code_cell("""import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

# Simplified Parameters
SERVICE_RATES = {'A': 25.0, 'B': 30.0, 'C': 20.0}

def lambda_A(t):
    return 10.0 + 20.0 * np.exp(-((t - 9.0)**2) / 2.0) + 15.0 * np.exp(-((t - 18.0)**2) / 2.0)
def lambda_B(t):
    return 15.0 + 25.0 * np.exp(-((t - 9.5)**2) / 2.88) + 20.0 * np.exp(-((t - 18.5)**2) / 2.0)
def lambda_C(t):
    return 12.0 + 15.0 * np.exp(-((t - 10.0)**2) / 1.28) + 30.0 * np.exp(-((t - 19.0)**2) / 4.5)

def dLdt(t, L):
    dLA = lambda_A(t) - SERVICE_RATES['A'] * L[0]
    dLB = lambda_B(t) - SERVICE_RATES['B'] * L[1]
    dLC = lambda_C(t) - SERVICE_RATES['C'] * L[2]
    return [dLA, dLB, dLC]

# Solve ODE
time_grid = np.linspace(0, 24, 1440)
sol = solve_ivp(dLdt, [0, 24], [10/25, 15/30, 12/20], t_eval=time_grid, method='RK45')

plt.figure(figsize=(10,5))
plt.plot(sol.t, sol.y[0], label='Node A')
plt.plot(sol.t, sol.y[1], label='Node B')
plt.plot(sol.t, sol.y[2], label='Node C')
plt.title("Traffic Loads over 24 Hours")
plt.xlabel("Time (h)"); plt.ylabel("Load"); plt.legend(); plt.show()"""))
    
    nb.cells.append(new_markdown_cell("**Interpretation:** The plot shows clear congestion spikes at hour 9 and hour 18-19. Node C is particularly vulnerable to evening congestion due to a combination of high arrival rate and low base service rate."))

    # Step 2
    nb.cells.append(new_markdown_cell("## Step 2: Spatial Traffic Density $\\rho(x,y,t)$\n\nWe map the nodes onto a 2D Euclidean grid: $A(0,0), B(1,0), C(2,0)$. The continuous spatial traffic density is then:\n\n$$ \\rho(x,y,t) = \\sum_{i \\in \\{A,B,C\\}} L_i(t) \\exp\\left(-\\alpha ((x-x_i)^2 + (y-y_i)^2)\\right) $$\n\nThe total network volume $D$ over time and space is the double integral evaluated using Riemann sum:\n\n$$ D = \\int \\iint \\rho(x,y,t) \\, dA \\, dt $$"))

    nb.cells.append(new_code_cell("""# Spatial Grid
x = np.linspace(-1, 3, 100); y = np.linspace(-2, 2, 100)
X, Y = np.meshgrid(x, y)
NODES = {'A': (0,0), 'B': (1,0), 'C': (2,0)}
ALPHA = 2.0

# Take Peak Snapshot at hour 19.0
idx_peak = np.argmin(np.abs(sol.t - 19.0))
L_peak = sol.y[:, idx_peak]

rho = np.zeros_like(X)
for i, node in enumerate(['A', 'B', 'C']):
    xi, yi = NODES[node]
    rho += L_peak[i] * np.exp(-ALPHA * ((X - xi)**2 + (Y - yi)**2))

plt.figure(figsize=(8,6))
plt.contourf(X, Y, rho, levels=50, cmap='viridis')
plt.colorbar(label='Density $\\rho$')
for node, (nx, ny) in NODES.items(): 
    plt.plot(nx, ny, 'ro')
    plt.text(nx + 0.1, ny + 0.1, node, color='white', fontweight='bold')
plt.title("Traffic Spatial Density at Peak Time (19:00)")
plt.show()"""))

    nb.cells.append(new_markdown_cell("**Interpretation:** The heatmap beautifully illustrates how isolated load metrics translate into regional geographical congestion zones holding massive network capacity requirements."))

    # Step 3
    nb.cells.append(new_markdown_cell("## Step 3: Vector Calculus (Gradient, Divergence, Flux)\n\nThe density scalar field $\\rho$ naturally induces a 'pressure' field dictating where information flow pushes to balance the network:\n\n$$ \\vec{F} = -k \\nabla \\rho $$\n\n- **Gradient $\\nabla \\rho$**: Points towards higher congestion.\n- **Divergence $\\nabla \\cdot \\vec{F}$**: Shows regions of net outflow (positive) or convergence (negative).\n- **Flux across $x=1$**: Net traffic crossing the network bisector line, loosely approximated by $\\int \\vec{F} \\cdot \\hat{n} \\, ds$."))

    nb.cells.append(new_code_cell("""# Compute Vector Calculus operations using finite differences
dx = x[1] - x[0]; dy = y[1] - y[0]

# Gradient (note np.gradient handles y-axis first, then x-axis)
grad_y, grad_x = np.gradient(rho, dy, dx)

# Flow field
K_FLOW = 1.0
Fx = -K_FLOW * grad_x
Fy = -K_FLOW * grad_y

# Divergence
dFx_dx = np.gradient(Fx, dx, axis=1)
dFy_dy = np.gradient(Fy, dy, axis=0)
divergence = dFx_dx + dFy_dy

plt.figure(figsize=(10,8))
plt.contourf(X, Y, divergence, levels=50, cmap='coolwarm', alpha=0.6)
plt.colorbar(label='Divergence')
plt.quiver(X[::5, ::5], Y[::5, ::5], Fx[::5, ::5], Fy[::5, ::5])
plt.axvline(x=1.0, ymin=0.25, ymax=0.75, color='green', linestyle='--', linewidth=3, label="x=1 flux line")
plt.title("Flow Field and Divergence map")
plt.legend()
plt.show()

# Flux across vertical segment
idx_x1 = np.argmin(np.abs(x - 1.0))
flux = np.sum(Fx[(y >= -1.0) & (y <= 1.0), idx_x1]) * dy
print(f"Numerical flux of traffic across chosen x=1 boundary segment: {flux:.4f}")"""))

    nb.cells.append(new_markdown_cell("## Step 4: Final Conclusions\n- **Node Congestion**: The ODE model proves Node C is the bottleneck during the evening peak. It requires a higher service rate $\\mu_C$.\n- **Spatial Spread**: The density plots show that congestion is significantly spread around the x=1.5 to 2.5 zones at late hours.\n- **Vector Fields**: The divergence field maps how the heavy Node C traffic effectively pushes overflow 'downhill' toward Node B and the outer network regions.\n- **Flux**: The strictly quantified boundary flow identifies exactly how much traffic is transferring over the network backbone, essential for optical link provisioning."))

    import os
    os.makedirs('../notebooks', exist_ok=True)
    with open('../notebooks/math_explanation.ipynb', 'w') as f:
        nbformat.write(nb, f)

if __name__ == '__main__':
    create_notebook()
