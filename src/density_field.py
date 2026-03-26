import numpy as np
from params import NODES, ALPHA

# Define the shared spatial grid for the density field
X_MIN, X_MAX = -1.0, 3.0
Y_MIN, Y_MAX = -2.0, 2.0
NX, NY = 100, 100

def get_spatial_grid():
    """Generates the 2D grid for computing spatial density."""
    x = np.linspace(X_MIN, X_MAX, NX)
    y = np.linspace(Y_MIN, Y_MAX, NY)
    X, Y = np.meshgrid(x, y)
    return x, y, X, Y

def compute_density_snapshot(X, Y, L_t):
    """
    Computes rho(x, y, t) at a specific time snapshot.
    L_t is the list/array [L_A(t), L_B(t), L_C(t)].
    """
    rho = np.zeros_like(X)
    for i, node in enumerate(['A', 'B', 'C']):
        xi, yi = NODES[node]
        # rho = sum L_i(t) * exp(-alpha * ((x - xi)^2 + (y - yi)^2))
        rho += L_t[i] * np.exp(-ALPHA * ((X - xi)**2 + (Y - yi)**2))
    return rho

def compute_total_integral_D(t_array, sol_array):
    """
    Approximates the double integral D = int int rho(x,y,t) dA dt.
    Using Riemann sum over the spatial grid and uniform time steps.
    """
    x, y, X, Y = get_spatial_grid()
    dx = x[1] - x[0]
    dy = y[1] - y[0]
    dA = dx * dy
    
    dt = t_array[1] - t_array[0] if len(t_array) > 1 else 0.0
    
    total_D = 0.0
    for idx_t in range(len(t_array)):
        L_t = sol_array[:, idx_t]
        rho = compute_density_snapshot(X, Y, L_t)
        
        # Spatial integral at this time step
        integral_space = np.sum(rho) * dA
        
        # Time integral accumulation
        total_D += integral_space * dt
        
    return total_D
