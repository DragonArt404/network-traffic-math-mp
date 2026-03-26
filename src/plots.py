import numpy as np
import matplotlib.pyplot as plt
import os

FIG_DIR = '../figures'

def plot_time_series(t, sol_y, filename='loads_time_series.png'):
    os.makedirs(FIG_DIR, exist_ok=True)
    plt.figure(figsize=(10, 6))
    labels = ['Node A', 'Node B', 'Node C']
    colors = ['blue', 'orange', 'green']
    
    for i in range(3):
        plt.plot(t, sol_y[i], label=labels[i], color=colors[i], linewidth=2)
        
    plt.title('Network Traffic Loads $L_i(t)$ Over 24 Hours')
    plt.xlabel('Time (hours)')
    plt.ylabel('Load (packets/sec)')
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, filename))
    plt.close()

def plot_density_heatmap(x, y, rho, time_label, filename):
    os.makedirs(FIG_DIR, exist_ok=True)
    plt.figure(figsize=(8, 6))
    
    X, Y = np.meshgrid(x, y)
    cp = plt.contourf(X, Y, rho, levels=50, cmap='viridis')
    plt.colorbar(cp, label='Density $\\rho(x, y, t)$')
    
    from params import NODES
    for node, (nx, ny) in NODES.items():
        plt.plot(nx, ny, 'ro')
        plt.text(nx + 0.1, ny + 0.1, node, color='white', fontsize=12, fontweight='bold')
        
    plt.title(f'Spatial Density Heatmap at {time_label}')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, filename))
    plt.close()

def plot_vector_field(x, y, Fx, Fy, divergence, time_label, filename):
    os.makedirs(FIG_DIR, exist_ok=True)
    plt.figure(figsize=(10, 8))
    X, Y = np.meshgrid(x, y)
    
    cp = plt.contourf(X, Y, divergence, levels=50, cmap='coolwarm', alpha=0.6)
    plt.colorbar(cp, label='Divergence $\\nabla \\cdot \\vec{F}$')
    
    step = 5
    plt.quiver(X[::step, ::step], Y[::step, ::step], 
               Fx[::step, ::step], Fy[::step, ::step], 
               color='black', scale=None)  # Let matplotlib auto-scale quiver
               
    from params import NODES
    for node, (nx, ny) in NODES.items():
        plt.plot(nx, ny, 'ko')
        plt.text(nx + 0.1, ny + 0.1, node, color='black', fontsize=12, fontweight='bold')

    # Draw the boundary line x=1 for flux segment [y_min, y_max] -> y approx [-1, 1]
    # On the plot, y ranges from -2 to 2 typically, so we draw from 0.25 to 0.75 in axes coords.
    plt.axvline(x=1.0, ymin=0.25, ymax=0.75, color='green', linewidth=3, linestyle='--', label='Flux Boundary ($x=1$)')
        
    plt.title(f'Flow Field $\\vec{{F}}$ and Divergence at {time_label}')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, filename))
    plt.close()
