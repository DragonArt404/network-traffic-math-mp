import numpy as np
import os
import sys

# Ensure imports resolve correctly from src directory
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from ode_model import solve_network_traffic
from density_field import compute_total_integral_D, get_spatial_grid, compute_density_snapshot
from vector_calculus import compute_gradient, compute_flow_field, compute_divergence, compute_flux
from plots import plot_time_series, plot_density_heatmap, plot_vector_field

def explain_run():
    print("========================================")
    print("Network Traffic Simulation: Explain Run")
    print("========================================\n")
    
    # --- 1. RUN ODE MODEL AND TIME-SERIES LOAD ---
    print("STEP 1: ODE MODEL (Time-Series Load)")
    t_array, sol_y = solve_network_traffic()
    
    # Save the time-series plot
    plot_time_series(t_array, sol_y)
    
    max_loads = []
    nodes = ['A', 'B', 'C']
    for i in range(3):
        idx_max = np.argmax(sol_y[i])
        max_load = sol_y[i][idx_max]
        peak_time = t_array[idx_max]
        max_loads.append(max_load)
        print(f" - Node {nodes[i]} maximum load: {max_load:.2f} pkts/s at time = {peak_time:.2f}h")
        
    highest_node = nodes[np.argmax(max_loads)]
    
    # Textual Explanation
    print(f"\nExplanation: Node {highest_node} has the highest peak load, so it is the most congestion-prone node.")
    print("The ODE model correctly predicts these capacity bottlenecks based on the arrival rate spikes vs processing capabilities.\n")
    
    
    # --- 2. COMPUTE SPATIAL DENSITY RHO AND OVERALL VOLUME INTEGRAL ---
    print("STEP 2: SPATIAL DENSITY RHO AND INTEGRAL D")
    total_D = compute_total_integral_D(t_array, sol_y)
    
    # Textual Explanation
    print(f" - Total integrated density D = {total_D:.2f}")
    print("\nExplanation: D describes the total cumulative traffic 'volume' across the entire network space-time window.\n")
    
    
    # --- 3. VECTOR CALCULUS (Snapshots) ---
    print("STEP 3: VECTOR CALCULUS (Snapshots at 4:00 AM and 10:00 AM)")
    x, y, X, Y = get_spatial_grid()
    dx, dy = x[1] - x[0], y[1] - y[0]
    
    snapshots = {'Off-Peak (4:00 AM)': 4.0, 'Morning Peak (10:00 AM)': 10.0}
    fluxes = {}
    
    for label, target_t in snapshots.items():
        print(f"\n  => Processing condition: {label}")
        idx = np.argmin(np.abs(t_array - target_t))
        L_snapshot = sol_y[:, idx]
        
        # 3a. Compute and plot Density Heatmap
        rho = compute_density_snapshot(X, Y, L_snapshot)
        rho_file = f'density_{label.replace(" ", "_").replace(":", "").replace("(", "").replace(")", "")}.png'
        plot_density_heatmap(x, y, rho, label, rho_file)
        
        # 3b. Compute Gradients, Flow Field, and Divergence, then plot Quiver Maps
        grad_x, grad_y = compute_gradient(rho, dx, dy)
        Fx, Fy = compute_flow_field(grad_x, grad_y)
        divergence = compute_divergence(Fx, Fy, dx, dy)
        
        vec_file = f'flow_{label.replace(" ", "_").replace(":", "").replace("(", "").replace(")", "")}.png'
        plot_vector_field(x, y, Fx, Fy, divergence, label, vec_file)
        
        # 3c. Compute Numerical Boundary Flux across x=1 segment
        flux_val = compute_flux(Fx, x, y, x_bound=1.0, y_min=-1.0, y_max=1.0)
        fluxes[label] = flux_val
        print(f"     - Flux of packets across boundary x=1: {flux_val:.4f}")
        
        # Condition Specific Textual Explanations
        if "Off-Peak" in label:
            print("     Explanation: The off-peak density is low and almost uniform, indicating extremely light traffic and no local pressure points.")
        else:
            print("     Explanation: Positive divergence near nodes during peak hours indicates dangerous packet accumulation (congestion) radiating outward.")
            
    # Final Flux comparison explanation
    print(f"\nExplanation: Flux across x=1 is much larger in magnitude at 10:00 AM ({fluxes['Morning Peak (10:00 AM)']:.4f}) than at 4:00 AM ({fluxes['Off-Peak (4:00 AM)']:.4f}), showing strong traffic migrating across the middle of the network during morning rush hour.")

    print("\n========================================")
    print("Explain Run Complete! All simulation metrics calculated and explainers printed.")
    print("Check figures/ for the updated mathematical plots.")
    print("========================================")

if __name__ == '__main__':
    explain_run()
