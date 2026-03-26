import numpy as np
import os
import sys

# Change working directory so that we can easily access figures relative directory 
# and the inner imports can be picked up.
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from ode_model import solve_network_traffic
from density_field import compute_total_integral_D, get_spatial_grid, compute_density_snapshot
from vector_calculus import compute_gradient, compute_flow_field, compute_divergence, compute_flux
from plots import plot_time_series, plot_density_heatmap, plot_vector_field

def main():
    print("========================================")
    print("Starting Network Traffic Simulation...")
    print("========================================\n")
    
    # 1. Solve ODE
    print("[1/3] Solving ODE system over 24-hour horizon...")
    t_array, sol_y = solve_network_traffic()
    
    # Check bounds
    print(f"      Node A Max Load: {np.max(sol_y[0]):.2f} pkts/s")
    print(f"      Node B Max Load: {np.max(sol_y[1]):.2f} pkts/s")
    print(f"      Node C Max Load: {np.max(sol_y[2]):.2f} pkts/s\n")
    
    print("      Generating time-series plot -> figures/loads_time_series.png")
    plot_time_series(t_array, sol_y)

    # 2. Compute Density Integral D
    print("\n[2/3] Computing total double integral D over space and time...")
    total_D = compute_total_integral_D(t_array, sol_y)
    print(f"      Total Network 'Volume' Integral (D) = {total_D:.2f}\n")

    # 3. Spatial/Vector Calculus Snapshots
    print("[3/3] Generating spatial vector calculus snapshots...")
    x, y, X, Y = get_spatial_grid()
    dx, dy = x[1] - x[0], y[1] - y[0]
    
    snapshots = {'Off-Peak (4:00 AM)': 4.0, 'Morning Peak (10:00 AM)': 10.0}
    
    for label, target_t in snapshots.items():
        print(f"\n      => Processing: {label} (t={target_t}h)")
        idx = np.argmin(np.abs(t_array - target_t))
        L_snapshot = sol_y[:, idx]
        
        # Density Field
        rho = compute_density_snapshot(X, Y, L_snapshot)
        rho_file = f'density_{label.replace(" ", "_").replace(":", "").replace("(", "").replace(")", "")}.png'
        print(f"         Saving density heatmap -> {rho_file}")
        plot_density_heatmap(x, y, rho, label, rho_file)
        
        # Vector operations
        grad_x, grad_y = compute_gradient(rho, dx, dy)
        Fx, Fy = compute_flow_field(grad_x, grad_y)
        divergence = compute_divergence(Fx, Fy, dx, dy)
        vec_file = f'flow_{label.replace(" ", "_").replace(":", "").replace("(", "").replace(")", "")}.png'
        print(f"         Saving flow vector field -> {vec_file}")
        plot_vector_field(x, y, Fx, Fy, divergence, label, vec_file)
        
        # Flux along boundary x=1
        flux_val = compute_flux(Fx, x, y, x_bound=1.0, y_min=-1.0, y_max=1.0)
        print(f"         Flux across segment at x=1, y in [-1, 1] = {flux_val:.4f}")

    print("\n========================================")
    print("Simulation complete! Check the 'figures' folder.")
    print("========================================")

if __name__ == '__main__':
    main()
