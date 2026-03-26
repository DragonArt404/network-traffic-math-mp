import numpy as np
from scipy.integrate import solve_ivp
from params import SERVICE_RATES, T_START, T_END, NUM_STEPS
from arrival_rates import lambda_A, lambda_B, lambda_C

def dLdt(t, L):
    """
    RHS of the ODE model for loads [L_A, L_B, L_C].
    dL_i/dt = lambda_i(t) - mu_i * L_i(t)
    """
    LA, LB, LC = L
    
    dLA = lambda_A(t) - SERVICE_RATES['A'] * LA
    dLB = lambda_B(t) - SERVICE_RATES['B'] * LB
    dLC = lambda_C(t) - SERVICE_RATES['C'] * LC
    
    return [dLA, dLB, dLC]

def solve_network_traffic():
    """
    Solves the ODE system over [T_START, T_END].
    Returns the time array and the solution array (y).
    """
    # Start evaluating at slightly non-zero state based on off-peak equilibrium
    L0 = [
        lambda_A(0) / SERVICE_RATES['A'],
        lambda_B(0) / SERVICE_RATES['B'],
        lambda_C(0) / SERVICE_RATES['C']
    ]
    
    time_grid = np.linspace(T_START, T_END, NUM_STEPS)
    
    # Solve system with SciPy
    sol = solve_ivp(dLdt, [T_START, T_END], L0, t_eval=time_grid, method='RK45')
    
    return sol.t, sol.y
