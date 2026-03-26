import numpy as np
from params import K_FLOW

def compute_gradient(rho, dx, dy):
    """
    Computes the gradient of the scalar density field rho.
    Returns (grad_x, grad_y).
    """
    # np.gradient expects spacing of axis 0 (y) then axis 1 (x)
    grad_y, grad_x = np.gradient(rho, dy, dx)
    return grad_x, grad_y

def compute_flow_field(grad_x, grad_y):
    """
    Calculates the flow field vector F = -k * grad(rho).
    """
    Fx = -K_FLOW * grad_x
    Fy = -K_FLOW * grad_y
    return Fx, Fy

def compute_divergence(Fx, Fy, dx, dy):
    """
    Computes the divergence of F.
    div(F) = dFx/dx + dFy/dy
    """
    # Divergence calculation using finite central differences.
    dFx_dx = np.gradient(Fx, dx, axis=1)
    dFy_dy = np.gradient(Fy, dy, axis=0)
    divergence = dFx_dx + dFy_dy
    return divergence

def compute_flux(Fx, x, y, x_bound=1.0, y_min=-1.0, y_max=1.0):
    """
    Approximates the flux across a vertical line segment at x=x_bound.
    Normal vector n is chosen as +x direction [1, 0].
    Flux = sum(F dot n * ds) = sum(Fx * dy)
    """
    # Find closest x index to x_bound
    idx_x = np.argmin(np.abs(x - x_bound))
    
    # Filter y values within the segment [y_min, y_max]
    mask_y = (y >= y_min) & (y <= y_max)
    
    # Extract Fx component over the boundary segment
    Fx_boundary = Fx[mask_y, idx_x]
    
    dy = y[1] - y[0]
    flux = np.sum(Fx_boundary) * dy
    return flux
